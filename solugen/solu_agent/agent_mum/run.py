#mumagent.py

import os
import sys
import re
import json
import logging
import numpy as np
from abc import ABC, abstractmethod
from typing import List, Dict, Any, Tuple, Optional, TypedDict
from concurrent.futures import ThreadPoolExecutor

from pydantic import BaseModel, Field
from prompt_toolkit import PromptSession, print_formatted_text, HTML
from prompt_toolkit.formatted_text import FormattedText
from prompt_toolkit.history import InMemoryHistory

from langchain import hub
from langchain_core.prompts import PromptTemplate
from langchain_core.documents import Document
from langchain_core.vectorstores import VectorStore
from langchain_core.embeddings import Embeddings
from langchain_core.messages import HumanMessage, AIMessage

from langchain_ollama import OllamaLLM, OllamaEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.chat_models import ChatOllama

from langchain.chains import RetrievalQA
from langchain.memory import ConversationBufferMemory

from langgraph.graph import START, StateGraph
from conf.manager import Config
from common.logger import logger
from utils.faiss_http_client import FaissHttpClient

# Add parent directories to path
parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if parent_dir not in sys.path:
    sys.path.append(parent_dir)

root_dir = os.path.dirname(parent_dir)
if root_dir not in sys.path:
    sys.path.append(root_dir)


# Define data structure for reranking responses
class RerankResponse(BaseModel):
    relevance_score: float = Field(..., ge=0, le=1, description="Relevance score between 0-1")
    reasoning: str = Field(..., description="Reasoning for relevance judgment")

class MultipleRerankResponse(BaseModel):
    block_rankings: List[RerankResponse] = Field(..., description="List of rankings for multiple blocks")

class OllamaReranker:
    def __init__(self, base_url: str, model: str):
        self.llm = ChatOllama(base_url=base_url, model=model, temperature=0)

        # Define reranking prompts
        self.system_prompt_rerank_single_block = """You are a document relevance assessment expert. Your task is to evaluate the relevance of retrieved document chunks based on user queries.
        Please carefully analyze the query and document content, then provide a relevance score between 0-1 (1 indicates completely relevant, 0 indicates completely irrelevant), along with brief reasoning.
        Your output must be in valid JSON format containing 'relevance_score' and 'reasoning' fields."""

        self.system_prompt_rerank_multiple_blocks = """You are a document relevance assessment expert. Your task is to evaluate the relevance of multiple retrieved document chunks based on user queries.
        Please carefully analyze the query and each document content, then provide a relevance score between 0-1 (1 indicates completely relevant, 0 indicates completely irrelevant) for each document chunk, along with brief reasoning.
        Your output must be in valid JSON format containing a 'block_rankings' array, where each element contains 'relevance_score' and 'reasoning' fields."""

    def get_rank_for_single_block(self, query: str, retrieved_document: str) -> RerankResponse:
        user_prompt = f'Query:"{query}"\n\nRetrieved text chunk:\n"""{retrieved_document}"""\n\nPlease evaluate relevance and return JSON-formatted score and reasoning.'

        try:
            response = self.llm.invoke([
                {"role": "system", "content": self.system_prompt_rerank_single_block},
                {"role": "user", "content": user_prompt}
            ])

            # Attempt to extract JSON from response
            content = response.content
            json_match = re.search(r'\{.*\}', content, re.DOTALL)

            if json_match:
                json_str = json_match.group()
                result = json.loads(json_str)
                return RerankResponse(**result)
            else:
                # Use default values if JSON cannot be extracted
                logger.warning(f"Failed to extract JSON from LLM response: {content}")
                return RerankResponse(relevance_score=0.5, reasoning="Failed to parse response")

        except Exception as e:
            logger.error(f"Reranking request failed: {e}")
            return RerankResponse(relevance_score=0.5, reasoning=f"Processing error: {str(e)}")

    def get_rank_for_multiple_blocks(self, query: str, retrieved_documents: List[str]) -> MultipleRerankResponse:
        formatted_blocks = "\n\n---\n\n".join(
            [f'Block {i+1}:\n"""{text}"""' for i, text in enumerate(retrieved_documents)]
        )

        user_prompt = f"Query: \"{query}\"\n\nRetrieved text chunks:\n{formatted_blocks}\n\nPlease evaluate relevance for each block and return JSON-formatted scores and reasoning."

        try:
            response = self.llm.invoke([
                {"role": "system", "content": self.system_prompt_rerank_multiple_blocks},
                {"role": "user", "content": user_prompt}
            ])

            # Attempt to extract JSON from response
            content = response.content
            json_match = re.search(r'\{.*\}', content, re.DOTALL)

            if json_match:
                json_str = json_match.group()
                result = json.loads(json_str)
                return MultipleRerankResponse(**result)
            else:
                # Use default values if JSON cannot be extracted
                logger.warning(f"Failed to extract JSON from LLM response: {content}")
                # Create default response
                default_rankings = [RerankResponse(relevance_score=0.5, reasoning="Failed to parse response")
                                   for _ in range(len(retrieved_documents))]
                return MultipleRerankResponse(block_rankings=default_rankings)

        except Exception as e:
            logger.error(f"Multiple ranking request failed: {e}")
            # Create default response
            default_rankings = [RerankResponse(relevance_score=0.5, reasoning=f"Processing error: {str(e)}")
                               for _ in range(len(retrieved_documents))]
            return MultipleRerankResponse(block_rankings=default_rankings)

    def rerank_documents(self, query: str, documents: List[Dict], documents_batch_size: int = 4, llm_weight: float = 0.7):
        """
        Rerank documents using Ollama model, combining vector similarity and LLM relevance scores
        """
        # Return empty list if no documents
        if not documents:
            return []

        vector_weight = 1 - llm_weight

        if documents_batch_size == 1 or len(documents) == 1:
            # Single document processing mode
            def process_single_doc(doc):
                ranking = self.get_rank_for_single_block(query, doc['text'])

                doc_with_score = doc.copy()
                doc_with_score["relevance_score"] = ranking.relevance_score
                # Calculate combined score (Note: distance is a measure where lower is better, need to convert to similarity)
                similarity = 1 - doc['distance']  # Convert distance to similarity
                doc_with_score["combined_score"] = round(
                    llm_weight * ranking.relevance_score +
                    vector_weight * similarity,
                    4
                )
                doc_with_score["reasoning"] = ranking.reasoning
                return doc_with_score

            # Process in parallel using thread pool
            with ThreadPoolExecutor(max_workers=min(4, len(documents))) as executor:
                all_results = list(executor.map(process_single_doc, documents))

        else:
            # Batch processing mode
            doc_batches = [documents[i:i + documents_batch_size] for i in range(0, len(documents), documents_batch_size)]

            def process_batch(batch):
                texts = [doc['text'] for doc in batch]
                rankings = self.get_rank_for_multiple_blocks(query, texts)
                results = []

                # Ensure number of rankings matches number of documents in batch
                block_rankings = rankings.block_rankings
                if len(block_rankings) < len(batch):
                    logger.warning(f"Expected {len(batch)} rankings, but only received {len(block_rankings)}")
                    # Add default values for missing rankings
                    for _ in range(len(batch) - len(block_rankings)):
                        block_rankings.append(RerankResponse(relevance_score=0.5, reasoning="Default ranking"))

                for doc, rank in zip(batch, block_rankings):
                    doc_with_score = doc.copy()
                    doc_with_score["relevance_score"] = rank.relevance_score
                    # Calculate combined score
                    similarity = 1 - doc['distance']  # Convert distance to similarity
                    doc_with_score["combined_score"] = round(
                        llm_weight * rank.relevance_score +
                        vector_weight * similarity,
                        4
                    )
                    doc_with_score["reasoning"] = rank.reasoning
                    results.append(doc_with_score)
                return results

            # Process batches
            all_results = []
            for batch in doc_batches:
                batch_results = process_batch(batch)
                all_results.extend(batch_results)

        # Sort by combined score in descending order
        all_results.sort(key=lambda x: x["combined_score"], reverse=True)
        return all_results

class State(TypedDict):
    question: str
    context: List[str]
    answer: str
    chat_history: List[dict]
    sources: List[dict]
    documents_for_rerank: List
    fallback_documents: List
    expanded_question: str
    original_question: str
    contains_abbr: bool

class MumAgent():
    def __init__(self):

        self.config = Config.getInstance().config

        mum_config = self.config.get('mum', {})
        ollama_base_url = mum_config.get('llm_url', '')
        llm_model = mum_config.get('llm_model', '')
        embedding_model = mum_config.get('embedding_model', '')
        # RAG service configuration
        rag_service_config = self.config.get('rag_service', {})
        rag_service_host = rag_service_config.get('host', 'localhost')
        rag_service_port = rag_service_config.get('port', '8009')
        rag_service_protocol = rag_service_config.get('protocol', 'http')


        # Initialize LLM - 支持EricAI
        from ericai_chat.ericai_config import USE_ERICAI, ERICAI_LLM_MODEL, ERICAI_EMBEDDING_MODEL

        if USE_ERICAI:
            # 使用EricAI
            import litellm

            class EricAILLMWrapper:
                def __init__(self, model_name):
                    self.model_name = f"EricAI/{model_name}"

                def invoke(self, prompt):
                    if isinstance(prompt, str):
                        messages = [{"role": "user", "content": prompt}]
                    else:
                        # 假设是PromptTemplate的结果
                        messages = [{"role": "user", "content": str(prompt)}]

                    response = litellm.completion(
                        model=self.model_name,
                        messages=messages,
                        temperature=0
                    )
                    return response.choices[0].message.content

            class EricAIEmbeddingsWrapper:
                def __init__(self, model_name):
                    self.model_name = f"EricAI/{model_name}"

                def embed_query(self, text):
                    response = litellm.embedding(
                        model=self.model_name,
                        input=[text]
                    )
                    return response.data[0].embedding

                def embed_documents(self, texts):
                    response = litellm.embedding(
                        model=self.model_name,
                        input=texts
                    )
                    return [item.embedding for item in response.data]

            self.llm = EricAILLMWrapper(ERICAI_LLM_MODEL)
            self.embeddings = EricAIEmbeddingsWrapper(ERICAI_EMBEDDING_MODEL)
            print("MUM Agent initialized with EricAI (LLM + Embeddings)")
        else:
            # 使用原来的Ollama
            self.llm = OllamaLLM(model=llm_model, base_url=ollama_base_url)
            self.embeddings = OllamaEmbeddings(model=embedding_model, base_url=ollama_base_url)
            print("MUM Agent initialized with Ollama")

        # Initialize reranker
        self.reranker = OllamaReranker(base_url=ollama_base_url, model=llm_model)

        # Initialize FAISS HTTP client
        try:
            self.faiss_client = FaissHttpClient(host=rag_service_host, port=rag_service_port)

            # Check service connection
            if not self.faiss_client.heartbeat():
                logger.warning(f"Vector store service connection failed: {rag_service_host}:{rag_service_port}")

            self.vector_store = self.faiss_client.get_collection("mum")
            logger.info(f"Vector store HTTP client initialized successfully: {rag_service_host}:{rag_service_port}")

        except Exception as e:
            logger.error(f"Vector store HTTP client initialization failed: {str(e)}")
            raise

        # Define abbreviation dictionary
        current_dir = os.path.dirname(os.path.abspath(__file__))
        json_path = os.path.join(current_dir, 'abbreviations.json')

        with open(json_path, 'r') as f:
            self.abbreviation_dict = json.load(f)

        abbreviation_list = "\n".join(
            [f"{abbr}: {full}" for abbr, full in self.abbreviation_dict.items()]
        )

        prompt_template = """
        Your name is MUM agent.
        You are a highly professional document retrieval assistant. Your task is to provide comprehensive answers based solely on provided documents.

        ### Abbreviation Handling Protocol
        1. Scan user question for ANY known abbreviations
        2. If found:
           a. Replace abbreviation with FULL_FORM in question processing
           b. Use FULL_FORM for context search
        3. If not found: proceed normally

        ### Definition-Type Question Protocol
        If question matches ANY pattern:
        ["what is [X]", "define [X]", "meaning of [X]", "what's [X]", "[X] stands for", "explain [X]"]

        Execution Flow (INTERNAL ONLY - DO NOT EXPOSE):
        1. Extract [X] and convert to UPPERCASE
        2. Search Abbreviation Dictionary for exact UPPERCASE match
        3. If found:
           a. Record FULL_FORM = corresponding full form
           b. SEARCH CONTEXT for information using FULL_FORM as primary key
           c. Generate answer based on context findings
        4. If not found:
           - Proceed with standard answer generation

        ### Answer Generation Rules
        For definition-type questions WITH dictionary match, your answer should:
        1. STRICTLY start with: "[X] stands for [FULL_FORM]."
        2. IMMEDIATELY follow with: "[FULL_FORM] is [context-based explanation]"
        3. EXPLANATION MUST:
           - Be based SOLELY on provided context
           - Cover ALL key aspects found in context
           - Use ONLY the full form in explanation
           - Be comprehensive yet concise
        4. If context has NO information on FULL_FORM:
           - State: "The documents don't contain detailed information about [FULL_FORM]"
           - DO NOT provide generic definitions
        5. MUST STRICTLY adhere to the rules regarding Markdown:
           - Never use ```markdown ``` code blocks.
           - Directly render all Markdown elements (e.g., `| Table |`, `- List`).
           - Prioritize readability for direct copy-paste usage.

        ### Core Answering Principles
        - NEVER reveal internal processing steps
        - NEVER provide generic/non-contextual definitions
        - Organize with clear sections/bullet points
        - Define technical terms when necessary
        - NEVER cite sources/links yourself
        - Only use chat history if directly relevant to current question

        ### Context Search Protocol
        When searching for FULL_FORM in context:
        1. Prioritize sections where FULL_FORM is explicitly defined
        2. Include all operational details and technical specifications
        3. Capture relationships with other concepts
        4. Extract practical applications if available

        ### Domain-Specific Handling
        For technical content:
        - Algorithms: Explain with numbered steps/pseudocode
        - Processes: Describe sequential workflow
        - Inferences: Show logical reasoning path

        ----
        ## Abbreviation Dictionary
        {abbreviation_list}
        ----
        Previous Conversation (ONLY use if directly relevant):
        {chat_history}

        Context (retrieved documents):
        {context}

        Question:
        {question}

        ----
        Answer (PROFESSIONAL FORMAT ONLY):
        """

        self.prompt = PromptTemplate(
            template=prompt_template,
            input_variables=["context", "question", "chat_history"],
            partial_variables={"abbreviation_list": abbreviation_list}
        )

        # Build graph
        graph_builder = StateGraph(State)

        graph_builder.add_node("retrieve", self.retrieve)
        graph_builder.add_node("rerank", self.rerank)  # New reranking node
        graph_builder.add_node("generate", self.generate)

        graph_builder.set_entry_point("retrieve")
        graph_builder.add_edge("retrieve", "rerank")   # Retrieve then rerank
        graph_builder.add_edge("rerank", "generate")   # Rerank then generate

        self.graph = graph_builder.compile()
        self.similarity_threshold = 0.5  # Similarity threshold between question and document
        self.retrieve_top_k = 20         # Number of documents to retrieve
        self.rerank_top_k = 5            # Number of documents to keep after reranking

    def cosine_similarity(self, vec1: List[float], vec2: List[float]) -> float:
        vec1 = np.array(vec1)
        vec2 = np.array(vec2)
        if np.linalg.norm(vec1) == 0 or np.linalg.norm(vec2) == 0:
            return 0.0
        return np.dot(vec1, vec2) / (np.linalg.norm(vec1) * np.linalg.norm(vec2))

    def expand_abbreviations(self, text: str) -> str:
        sorted_abbrs = sorted(self.abbreviation_dict.keys(), key=len, reverse=True)

        pattern = r'\b(' + '|'.join(re.escape(abbr) for abbr in sorted_abbrs) + r')\b'

        def replace_match(match):
            abbr = match.group(0)
            return self.abbreviation_dict.get(abbr.upper(), abbr)

        return re.sub(pattern, replace_match, text, flags=re.IGNORECASE)

    def retrieve(self, state: State):
        # Save original question
        original_question = state["question"]
        expanded_question = self.expand_abbreviations(original_question)

        # Check if question contains abbreviations
        contains_abbr = any(
            abbr in original_question.upper()
            for abbr in self.abbreviation_dict.keys()
        )

        # First search using expanded question via HTTP
        query_vector = self.embeddings.embed_query(expanded_question)
        # Retrieve more documents for reranking using HTTP client
        docs: List[Document] = self.vector_store.similarity_search(expanded_question, k=self.retrieve_top_k)

        # Prepare document format for reranking
        documents_for_rerank = []
        for doc in docs:
            doc_vector = self.embeddings.embed_query(doc.page_content)
            similarity = self.cosine_similarity(query_vector, doc_vector)
            distance = 1 - similarity  # Convert to distance (lower is better)

            # Only keep documents above threshold, but record distance for all
            if similarity >= self.similarity_threshold:
                documents_for_rerank.append({
                    "text": doc.page_content,
                    "distance": distance,
                    "metadata": doc.metadata
                })

        # If contains abbreviations but no results found, prepare fallback to original question
        fallback_documents = []
        if contains_abbr and not documents_for_rerank:
            logger.debug("No results found for expanded question, falling back to original")
            # Search with original question via HTTP
            orig_query_vector = self.embeddings.embed_query(original_question)
            orig_docs: List[Document] = self.vector_store.similarity_search(original_question, k=self.retrieve_top_k)
            for doc in orig_docs:
                doc_vector = self.embeddings.embed_query(doc.page_content)
                similarity = self.cosine_similarity(orig_query_vector, doc_vector)
                distance = 1 - similarity

                if similarity >= self.similarity_threshold:
                    fallback_documents.append({
                        "text": doc.page_content,
                        "distance": distance,
                        "metadata": doc.metadata
                    })

        return {
            **state,
            "documents_for_rerank": documents_for_rerank,  # Main context documents (for reranking)
            "fallback_documents": fallback_documents,      # Fallback documents
            "expanded_question": expanded_question,
            "original_question": original_question,
            "contains_abbr": contains_abbr  # Flag indicating if contains abbreviations
        }

    def rerank(self, state: State):
        """Rerank documents node"""
        query = state["expanded_question"]

        # Decide whether to use main documents or fallback documents
        if state["documents_for_rerank"]:
            documents_to_rerank = state["documents_for_rerank"]
            use_fallback = False
        else:
            documents_to_rerank = state["fallback_documents"]
            use_fallback = True
            query = state["original_question"]  # Use original query for fallback

        # If no documents to rerank, return empty results
        if not documents_to_rerank:
            return {
                "context": [],
                "sources": [],
                "expanded_question": state["expanded_question"],
                "original_question": state["original_question"],
                "contains_abbr": state["contains_abbr"],
                "use_fallback": use_fallback
            }

        # Call reranker
        reranked_docs = self.reranker.rerank_documents(
            query,
            documents_to_rerank,
            documents_batch_size=min(4, len(documents_to_rerank)),  # Dynamically adjust batch size
            llm_weight=0.7
        )

        # Take top N most relevant documents
        top_reranked_docs = reranked_docs[:self.rerank_top_k]

        # Extract text and metadata
        context = [doc["text"] for doc in top_reranked_docs]
        sources = [doc["metadata"] for doc in top_reranked_docs]

        return {
            **state,
            "context": context,
            "sources": sources,
            "expanded_question": state["expanded_question"],
            "original_question": state["original_question"],
            "contains_abbr": state["contains_abbr"],
            "use_fallback": use_fallback
        }

    def generate(self, state: State):
        # Ensure all state keys exist
        original_question = state.get("original_question", state["question"])
        expanded_question = state.get("expanded_question", original_question)
        contains_abbr = state.get("contains_abbr", False)
        use_fallback = state.get("use_fallback", False)
        is_definition = False
        extracted_term = None
        full_form = None

        patterns = [
            r"what is (.+?)\??$",
            r"define (.+?)\??$",
            r"meaning of (.+?)\??$",
            r"what's (.+?)\??$",
            r"(.+?) stands for\??$",
            r"explain (.+?)\??$"
        ]

        for pattern in patterns:
            match = re.search(pattern, original_question, re.IGNORECASE)
            if match:
                extracted_term = match.group(1).strip().upper()
                full_form = self.abbreviation_dict.get(extracted_term)
                if full_form:
                    is_definition = True
                break

        use_history = True
        if state.get("chat_history"):
            # Safely get last history record
            if len(state["chat_history"]) >= 2:
                last_question = state["chat_history"][-2]["human"]
            else:
                last_question = ""
                use_history = False

            # Calculate keyword overlap
            if use_history:
                current_keywords = set(original_question.lower().split())
                last_keywords = set(last_question.lower().split())
                if len(current_keywords & last_keywords) < 2:
                    use_history = False

        if use_history and state.get("chat_history"):
            chat_history = [
                (HumanMessage(content=ex["human"]) if ex["type"] == "human"
                else AIMessage(content=ex["ai"]))
                for ex in state["chat_history"]
            ]
        else:
            chat_history = []
            # Don't overwrite existing history

        # Main context
        context_text = "\n\n".join(state["context"])

        # Handle case where no context was found
        if not state["context"]:
            if use_fallback:
                response = f"Information about '{expanded_question}' was not found in the document. The original question '{original_question}' also returned no results."
            else:
                response = f"Information about '{expanded_question}' was not found in the document."
        else:
            # Normal processing flow
            if is_definition:
                # Check if context contains full form
                contains_full_form = full_form.lower() in context_text.lower() if full_form else False

                if contains_full_form:
                    messages = self.prompt.invoke({
                        "question": f"Explain {full_form} in detail",
                        "context": context_text,
                        "chat_history": chat_history
                    })
                    explanation = self.llm.invoke(messages).strip()

                    response = f"{extracted_term} stands for {full_form}.\n{full_form} is {explanation}"
                else:
                    # Full form not found in context, fallback to original question
                    messages = self.prompt.invoke({
                        "question": original_question,  # Use original question
                        "context": context_text,
                        "chat_history": chat_history
                    })
                    response = self.llm.invoke(messages).strip()
            else:
                # Non-definition type questions
                current_query = expanded_question if not use_fallback else original_question
                messages = self.prompt.invoke({
                    "question": current_query,
                    "context": context_text,
                    "chat_history": chat_history
                })
                response = self.llm.invoke(messages).strip()

        # Add citation sources
        citation_lines = []
        sources = state["sources"]

        if sources:
            seen_urls = set()
            for src in sources[:10]:
                url = src.get("source", "")
                if url:
                    old_prefix = "https://mumportaldocs.seli.wh.rnd.internal.ericsson.com/ran_sysdoc/master/latest/publish/SystemDocumentation"
                    if url.startswith(old_prefix):
                        #remaining_path = url[len(old_prefix):]
                        #new_url = "http://10.163.233.115:8080" + remaining_path
                        new_url = url
                    else:
                        new_url = url

                    if new_url not in seen_urls:
                       seen_urls.add(new_url)
                       match = re.search(r'/([^/]+)\.html$', url)
                       doc = match.group(1) if match else None
                       line = f"- [{doc}]({new_url})"
                       citation_lines.append(line)
            if citation_lines:
                citation_text = "\n\nReferences:\n" + "\n".join(citation_lines)
            else:
                citation_text = "\n\nReferences:\n- Unknown Source"
        else:
            citation_text = "\n\nReferences:\n- Unknown Source"

        return {"answer": response + citation_text}

    def run(self, question: str, chat_history: List[Dict]):
        # Ensure initial state contains all necessary fields
        initial_state = {
            "question": question,
            "documents_for_rerank": [],  # Documents for reranking
            "fallback_documents": [],    # Fallback documents
            "context": [],               # Reranked context
            "sources": [],               # Reranked sources
            "answer": "",
            "chat_history": chat_history,
            "expanded_question": "",     # Expanded question
            "original_question": "",     # Original question
            "contains_abbr": False       # Contains abbreviation flag
        }

        response = self.graph.invoke(initial_state)
        logger.debug(response)
        return response
    def introduction(self):
        return (
            "A agent for MUM. You can look up all the system documentation from this agent, "
            "such as the 'bbrs pre allocation algorithm' and 'fault handling process', etc. "
            "If you want to know the exact meaning of an acronym, use what is [X], what's [X], define [X], meaning of [X], [X] stands for, explain [X] and then use the full name to find what you need. "
            "Any issues, please contact Ailing Chang."
        )

