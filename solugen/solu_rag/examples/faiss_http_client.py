#!/usr/bin/env python3
"""
FAISS HTTP Client
"""

import requests
from typing import List, Dict, Any, Optional, Tuple
from langchain_core.documents import Document

class FaissHttpClient:
    """FAISS HTTP client"""
    
    def __init__(self, host: str = "localhost", port: int = 8009, ssl: bool = False):
        protocol = "https" if ssl else "http"
        self.base_url = f"{protocol}://{host}:{port}"
        self.session = requests.Session()
    
    def heartbeat(self) -> bool:
        """Health check"""
        try:
            response = self.session.get(f"{self.base_url}/health", timeout=5)
            return response.status_code == 200
        except:
            return False
    
    def list_collections(self) -> List[str]:
        """List all available collections (agent types)"""
        try:
            response = self.session.get(f"{self.base_url}/agents", timeout=5)
            response.raise_for_status()
            return response.json().get("agents", [])
        except Exception as e:
            raise Exception(f"Failed to list collections: {str(e)}")
    
    def warmup(self) -> Dict[str, Any]:
        """Warmup service - load all vector stores"""
        try:
            response = self.session.post(f"{self.base_url}/warmup", timeout=60)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            raise Exception(f"Failed to warmup service: {str(e)}")
    
    def get_status(self) -> Dict[str, Any]:
        """Get service status"""
        try:
            response = self.session.get(f"{self.base_url}/agents", timeout=5)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            raise Exception(f"Failed to get status: {str(e)}")
    
    def get_collection(self, name: str) -> 'FaissCollection':
        """Get collection object"""
        return FaissCollection(self, name)
    
    def get_or_create_collection(self, name: str) -> 'FaissCollection':
        """Get or create collection - similar to ChromaDB's get_or_create_collection"""
        return self.get_collection(name)  # FAISS doesn't support dynamic creation, return collection directly
    
    def multi_kb_search(self, query: str, kb_types: List[str], k: int = 5) -> Dict[str, Any]:
        """Multi-KB search - cross collection operation"""
        try:
            payload = {
                "query": query,
                "kb_types": kb_types,
                "k": k
            }
            response = self.session.post(f"{self.base_url}/search/multi", json=payload, timeout=30)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            raise Exception(f"Multi-KB search failed: {str(e)}")

class FaissCollection:
    """FAISS collection class"""
    
    def __init__(self, client: FaissHttpClient, name: str):
        self.client = client
        self.name = name
    
    def similarity_search(self, query: str, k: int = 10, with_score: bool = False, threshold: Optional[float] = None) -> List[Document]:
        """Basic similarity search"""
        try:
            payload = {
                "query": query,
                "k": k,
                "agent_type": self.name
            }
            
            if with_score:
                payload["with_score"] = True
            if threshold is not None:
                payload["threshold"] = threshold
            
            response = self.client.session.post(
                f"{self.client.base_url}/search",
                json=payload,
                timeout=30
            )
            response.raise_for_status()
            
            data = response.json()
            if not data.get("success", False):
                raise Exception(f"Search failed: {data.get('message', 'Unknown error')}")
            
            documents = []
            for doc_data in data.get("documents", []):
                doc = Document(
                    page_content=doc_data["content"],
                    metadata=doc_data["metadata"]
                )
                if "score" in doc_data:
                    doc.metadata["score"] = doc_data["score"]
                documents.append(doc)
                
            return documents
            
        except Exception as e:
            raise Exception(f"Similarity search failed: {str(e)}")
    
    def agent_search(self, query: str, k: int = 10, **kwargs) -> List[Document]:
        """Agent-specific search"""
        try:
            payload = {
                "query": query,
                "k": k,
                **kwargs
            }
            response = self.client.session.post(f"{self.client.base_url}/agent/{self.name}/search", json=payload, timeout=300)
            response.raise_for_status()
            data = response.json()
            if not data.get("success", False):
                raise Exception(f"Search failed: {data.get('message', 'Unknown error')}")
            
            documents = []
            for doc_data in data.get("documents", []):
                doc = Document(
                    page_content=doc_data["content"],
                    metadata=doc_data["metadata"]
                )
                if "score" in doc_data:
                    doc.metadata["score"] = doc_data["score"]
                documents.append(doc)
                
            return documents
        except Exception as e:
            raise Exception(f"Agent search failed: {str(e)}")
    
    def filtered_search(self, query: str, filters: Dict[str, Any], k: int = 10) -> List[Document]:
        """Filtered search with metadata filters"""
        try:
            payload = {
                "query": query,
                "kb_type": self.name,
                "filters": filters,
                "k": k
            }
            response = self.client.session.post(f"{self.client.base_url}/search/filtered", json=payload, timeout=30)
            response.raise_for_status()
            data =  response.json()
            if not data.get("success", False):
                raise Exception(f"Search failed: {data.get('message', 'Unknown error')}")
            
            documents = []
            for doc_data in data.get("documents", []):
                doc = Document(
                    page_content=doc_data["content"],
                    metadata=doc_data["metadata"]
                )
                if "score" in doc_data:
                    doc.metadata["score"] = doc_data["score"]
                documents.append(doc)
                
            return documents
        except Exception as e:
            raise Exception(f"Filtered search failed: {str(e)}")
    
