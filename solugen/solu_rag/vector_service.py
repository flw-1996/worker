#!/usr/bin/env python3
"""
Vector Store HTTP Service
Provides HTTP API interface for FAISS vector stores
"""

import os
import sys
import json
from typing import List, Dict, Any, Optional
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn
from langchain_community.vectorstores import FAISS
from langchain_ollama import OllamaEmbeddings

# Add paths
parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if parent_dir not in sys.path:
    sys.path.append(parent_dir)

# Add solu_agent path for ericai_chat import
solu_agent_dir = os.path.join(parent_dir, 'solu_agent')
if solu_agent_dir not in sys.path:
    sys.path.append(solu_agent_dir)

from config.manager import Config
from common.logger import logger
from extensions.agent_queries import AgentQueryHandler
from extensions.custom_search import CustomSearchHandler

app = FastAPI(title="Vector Store Service", version="1.0.0")

class SearchRequest(BaseModel):
    query: str
    k: int = 10
    agent_type: str = "mum"
    threshold: Optional[float] = None
    with_score: bool = False

class SearchResponse(BaseModel):
    documents: List[Dict[str, Any]]
    success: bool
    message: str = ""

class VectorStoreManager:
    def __init__(self, preload_all: bool = True):
        self.config = Config.getInstance().config
        self.vector_stores = {}
        self.embeddings_cache = {}

        if preload_all:
            self._preload_all_vector_stores()

    def get_embeddings(self, agent_type: str):
        """Get or create embedding instance - support EricAI"""
        if agent_type not in self.embeddings_cache:
            try:
                from ericai_chat.ericai_config import USE_ERICAI, ERICAI_EMBEDDING_MODEL

                if USE_ERICAI:
                    import litellm
                    from langchain_core.embeddings import Embeddings

                    class EricAIEmbeddingsWrapper(Embeddings):
                        def __init__(self, model_name):
                            self.model_name = f"EricAI/{model_name}"

                        def embed_query(self, text: str) -> list[float]:
                            response = litellm.embedding(
                                model=self.model_name,
                                input=[text]
                            )
                            return response.data[0].embedding

                        def embed_documents(self, texts: list[str]) -> list[list[float]]:
                            response = litellm.embedding(
                                model=self.model_name,
                                input=texts
                            )
                            return [item.embedding for item in response.data]

                    self.embeddings_cache[agent_type] = EricAIEmbeddingsWrapper(ERICAI_EMBEDDING_MODEL)
                    logger.info(f"Using EricAI embedding for {agent_type}: {ERICAI_EMBEDDING_MODEL}")
                else:
                    # Use Ollama
                    agent_config = self.config.get(agent_type, {})
                    embedding_url = agent_config.get('embedding_url', '')
                    embedding_model = agent_config.get('embedding_model', '')

                    if not embedding_url or not embedding_model:
                        raise ValueError(f"Missing embedding config for {agent_type}")

                    self.embeddings_cache[agent_type] = OllamaEmbeddings(
                        model=embedding_model,
                        base_url=f"http://{embedding_url}"
                    )
                    logger.info(f"Using Ollama embedding for {agent_type}: {embedding_model}")
            except ImportError:
                # Fallback to Ollama
                agent_config = self.config.get(agent_type, {})
                embedding_url = agent_config.get('embedding_url', '')
                embedding_model = agent_config.get('embedding_model', '')

                if not embedding_url or not embedding_model:
                    raise ValueError(f"Missing embedding config for {agent_type}")

                self.embeddings_cache[agent_type] = OllamaEmbeddings(
                    model=embedding_model,
                    base_url=f"http://{embedding_url}"
                )
                logger.info(f"Using Ollama embedding (fallback) for {agent_type}: {embedding_model}")
        return self.embeddings_cache[agent_type]

    def get_vector_store(self, agent_type: str):
        """Get or load vector store"""
        if agent_type not in self.vector_stores:
            agent_config = self.config.get(agent_type, {})
            vector_path = agent_config.get('local_embedding_vector_path', '')

            if not vector_path or not os.path.exists(vector_path):
                raise ValueError(f"Vector store path not found for {agent_type}: {vector_path}")

            embeddings = self.get_embeddings(agent_type)
            self.vector_stores[agent_type] = FAISS.load_local(
                vector_path,
                embeddings,
                allow_dangerous_deserialization=True
            )
            logger.info(f"Loaded vector store for {agent_type}")

        return self.vector_stores[agent_type]

    def _preload_all_vector_stores(self):
        """Preload all configured vector stores"""
        print("Starting vector store preloading...")

        # Get agent list from vector service config
        vector_service_config = self.config.get('vector_service', {})
        agent_list = vector_service_config.get('agents', [])

        if not agent_list:
            print("No vector_service.agents config found, using all config items")
            agent_list = [key for key in self.config.keys() if key != 'vector_service']

        total_agents = len(agent_list)
        loaded_count = 0

        for i, agent_type in enumerate(agent_list, 1):
            try:
                agent_config = self.config.get(agent_type, {})
                vector_path = agent_config.get('local_embedding_vector_path', '')

                if vector_path and os.path.exists(vector_path):
                    print(f"[{i}/{total_agents}] Loading {agent_type} vector store...")
                    self.get_vector_store(agent_type)
                    loaded_count += 1
                    print(f"[{i}/{total_agents}] ✓ {agent_type} vector store loaded")
                else:
                    print(f"[{i}/{total_agents}] Skipping {agent_type}: vector path not found {vector_path}")

            except Exception as e:
                print(f"[{i}/{total_agents}] Failed to load {agent_type} vector store: {str(e)}")

        print(f"Vector store preloading completed: {loaded_count}/{total_agents} vector stores loaded successfully")

# Global vector store manager - preload all vector stores on startup
vector_manager = VectorStoreManager(preload_all=True)

# Initialize extension handlers
agent_query_handler = AgentQueryHandler(vector_manager)
custom_search_handler = CustomSearchHandler(vector_manager)

@app.post("/search", response_model=SearchResponse)
async def search_vectors(request: SearchRequest):
    """Vector similarity search with optional threshold and scoring"""
    try:
        vector_store = vector_manager.get_vector_store(request.agent_type)

        if request.with_score or request.threshold is not None:
            # Search with scores
            docs_with_scores = vector_store.similarity_search_with_score(request.query, k=request.k)
            documents = []

            for doc, score in docs_with_scores:
                # Apply threshold filtering
                if request.threshold is not None and score > request.threshold:
                    continue

                doc_dict = {
                    "content": doc.page_content,
                    "metadata": doc.metadata
                }

                if request.with_score:
                    doc_dict["score"] = float(score)

                documents.append(doc_dict)
        else:
            # Basic search
            docs = vector_store.similarity_search(request.query, k=request.k)
            documents = []
            for doc in docs:
                documents.append({
                    "content": doc.page_content,
                    "metadata": doc.metadata
                })

        return SearchResponse(
            documents=documents,
            success=True,
            message=f"Found {len(documents)} documents"
        )

    except Exception as e:
        logger.error(f"Search error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    """Health check"""
    return {"status": "healthy", "service": "vector-store"}

@app.get("/agents")
async def list_agents():
    """List available agent types"""
    config = Config.getInstance().config
    agents = list(config.keys())
    loaded_agents = list(vector_manager.vector_stores.keys())
    return {
        "agents": agents,
        "loaded_agents": loaded_agents,
        "total_loaded": len(loaded_agents)
    }

@app.post("/warmup")
async def warmup_service():
    """Warmup service - manually trigger vector store loading"""
    try:
        vector_manager._preload_all_vector_stores()
        return {
            "success": True,
            "message": f"Warmed up {len(vector_manager.vector_stores)} vector stores",
            "loaded_agents": list(vector_manager.vector_stores.keys())
        }
    except Exception as e:
        logger.error(f"Warmup failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Agent-specific search endpoint
@app.post("/agent/{agent_type}/search", response_model=SearchResponse)
async def agent_specific_search(agent_type: str, request: dict):
    """Agent-specific search interface"""
    query = request.get("query", "")
    k = request.get("k", 10)

    try:
        if agent_type == "3gpp":
            docs = agent_query_handler.gpp_search(query, request.get("intent"), k, request.get("metadata"))
        else:
            raise HTTPException(status_code=404, detail=f"Agent type {agent_type} not supported")

        documents = [{"content": doc.page_content, "metadata": doc.metadata} for doc in docs]
        return SearchResponse(
            documents=documents,
            success=True,
            message=f"Found {len(documents)} documents"
        )

    except Exception as e:
        logger.error(f"Agent search error for {agent_type}: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Multi-KB search endpoint
@app.post("/search/multi", response_model=SearchResponse)
async def multi_kb_search(request: dict):
    """Multi knowledge base search"""
    query = request.get("query", "")
    kb_types = request.get("kb_types", [])
    k = request.get("k", 5)

    try:
        results = custom_search_handler.multi_kb_search(query, kb_types, k)

        # Convert format - merge multi-KB results into single document list
        all_documents = []
        for kb_type, docs in results.items():
            for doc in docs:
                doc_dict = {
                    "content": doc.page_content,
                    "metadata": {**doc.metadata, "kb_type": kb_type}  # Add KB type to metadata
                }
                all_documents.append(doc_dict)

        return SearchResponse(
            documents=all_documents,
            success=True,
            message=f"Searched across {len(kb_types)} knowledgebases, found {len(all_documents)} documents"
        )

    except Exception as e:
        logger.error(f"Multi-kb search error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# KB filtered search endpoint
@app.post("/search/filtered", response_model=SearchResponse)
async def kb_filtered_search(request: dict):
    """Knowledge base filtered search"""
    query = request.get("query", "")
    kb_type = request.get("kb_type", "mum")
    filters = request.get("filters", {})
    k = request.get("k", 10)

    try:
        docs = custom_search_handler.kb_filtered_search(query, kb_type, filters, k)
        documents = [{"content": doc.page_content, "metadata": doc.metadata} for doc in docs]

        return SearchResponse(
            documents=documents,
            success=True,
            message=f"Found {len(documents)} filtered documents"
        )

    except Exception as e:
        logger.error(f"KB filtered search error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


# Pure metadata filter endpoint (docstore traversal, no vector similarity)
@app.post("/search/metadata", response_model=SearchResponse)
async def metadata_search(request: dict):
    """Pure metadata filtering - traverses docstore without vector similarity"""
    kb_type = request.get("kb_type", "moshell")
    filters = request.get("filters", {})
    match_mode = request.get("match_mode", "contains")  # "exact" or "contains"
    k = request.get("k", 20)

    if not filters:
        raise HTTPException(status_code=400, detail="filters is required")

    try:
        vector_store = vector_manager.get_vector_store(kb_type)
        all_docs = list(vector_store.docstore._dict.values())
        matched = []

        for doc in all_docs:
            content = doc.page_content
            if len(content) < 20:
                continue

            hit = True
            for key, value in filters.items():
                if match_mode == "exact":
                    meta_val = doc.metadata.get(key, "")
                    if meta_val:
                        if str(meta_val).upper() != str(value).upper():
                            hit = False
                            break
                    elif str(value) not in content:
                        hit = False
                        break
                else:  # contains
                    if str(value).lower() not in content.lower():
                        hit = False
                        break

            if hit:
                matched.append(doc)
                if len(matched) >= k:
                    break

        documents = [{"content": doc.page_content, "metadata": doc.metadata} for doc in matched]
        return SearchResponse(
            documents=documents,
            success=True,
            message=f"Metadata search found {len(documents)} documents from {len(all_docs)} total"
        )

    except Exception as e:
        logger.error(f"Metadata search error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


def setup_ericai():
    """Setup EricAI if enabled"""
    try:
        from ericai_chat.ericai_config import USE_ERICAI
        if USE_ERICAI:
            from ericai_chat.ericai_setup import setup_ericai as setup
            setup()
    except ImportError:
        pass

@app.on_event("startup")
async def startup_event():
    """Service startup event"""
    # Setup EricAI if enabled
    setup_ericai()

    logger.info("Vector store service started")
    logger.info(f"Preloaded {len(vector_manager.vector_stores)} vector stores")
    print(f"✓ Loaded {len(vector_manager.vector_stores)} vector stores")
    print("✓ Extended query interfaces available:")
    print("  - /agent/{agent_type}/search - Agent-specific search")
    print("  - /search/multi - Multi-KB search")
    print("  - /search/filtered - KB filtered search")


if __name__ == "__main__":
    # Setup EricAI before starting service
    setup_ericai()
    logger.info("Starting vector store HTTP service...")
    uvicorn.run(app, host="0.0.0.0", port=8001)