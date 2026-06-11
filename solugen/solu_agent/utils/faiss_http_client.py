#!/usr/bin/env python3
"""
FAISS HTTP Client
"""

import requests,urllib3
from typing import List, Dict, Any, Optional, Tuple
from langchain_core.documents import Document
from urllib.parse import urljoin

class FaissHttpClient:
    """FAISS HTTP client"""
    
    def __init__(self, host: str = "http://localhost", port: int = 8009, protocol: str = "http"):
        #protocol = "https" if ssl else "http"
        if protocol == "https":
            self.base_url = host
        else:
            self.base_url = f"{host}:{port}"
        urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
        self.session = requests.Session()
    
    def heartbeat(self) -> bool:
        """Health check"""
        try:
            url = urljoin(self.base_url, f"health")
            response = self.session.get(url, timeout=5, verify=False)
            return response.status_code == 200
        except:
            return False
    
    def list_collections(self) -> List[str]:
        """List all available collections (agent types)"""
        try:
            url = urljoin(self.base_url, f"agents")
            response = self.session.get(url, timeout=5, verify=False)
            response.raise_for_status()
            return response.json().get("agents", [])
        except Exception as e:
            raise Exception(f"Failed to list collections: {str(e)}")
    
    def warmup(self) -> Dict[str, Any]:
        """Warmup service - load all vector stores"""
        try:
            url = urljoin(self.base_url, f"warmup")
            response = self.session.post(url, timeout=60, verify=False)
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
            url = urljoin(self.base_url, f"search/multi")
            response = self.session.post(url, json=payload, timeout=30, verify=False)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            raise Exception(f"Multi-KB search failed: {str(e)}")
class FaissDocStore:
    """模拟 FAISS DocStore 类"""
    
    def __init__(self, collection):
        self.collection = collection
        self._dict_cache = None
    
    @property
    def _dict(self):
        """模拟 docstore._dict 属性"""
        if self._dict_cache is None:
            self._dict_cache = self._get_all_docs_dict()
        return self._dict_cache
    
    def _get_all_docs_dict(self):
        """获取所有文档的字典"""
        try:
            #print(f"DEBUG: Attempting to get all docs from collection {self.collection.name}")
            # 使用空查询获取大量文档
            docs = self.collection.similarity_search("", k=32000)
            print(f"DEBUG: Retrieved {len(docs)} documents from HTTP client")
            
            if len(docs) == 0:
                print("DEBUG: No documents returned, trying different search strategies")
                # 尝试不同的搜索策略
                for query in ["system_constant", "parameter_name", "RP", "PP", "RC", "MOM"]:
                    try:
                        docs = self.collection.similarity_search(query, k=32000)
                        print(f"DEBUG: Query '{query}' returned {len(docs)} documents")
                        if len(docs) > 0:
                            break
                    except Exception as e:
                        print(f"DEBUG: Query '{query}' failed: {e}")
            
            result = {i: doc for i, doc in enumerate(docs)}
            print(f"DEBUG: Created docstore dict with {len(result)} entries")
                
            return result
        except Exception as e:
            print(f"DEBUG: Error getting all docs: {e}")
            import traceback
            print(f"DEBUG: Full traceback: {traceback.format_exc()}")
            return {}
    
class FaissCollection:
    """FAISS collection class"""
    
    def __init__(self, client: FaissHttpClient, name: str):
        self.client = client
        self.name = name
        self._all_docs_cache = None
    
    @property 
    def docstore(self):
        """模拟 FAISS docstore"""
        if not hasattr(self, '_docstore_obj'):
            self._docstore_obj = FaissDocStore(self)
        return self._docstore_obj

    def _get_all_docs_dict(self):
        """获取所有文档的字典"""
        try:
            #print(f"DEBUG: Attempting to get all docs from collection {self.collection.name}")
            # 使用空查询获取大量文档
            #docs = self.collection.similarity_search("", k=100000)
            print(f"DEBUG: Attempting to get all docs from collection {self.name}")
            # 使用空查询获取大量文档 - 增加到100000
            docs = self.similarity_search("", k=32000)
            print(f"DEBUG: Retrieved {len(docs)} documents from HTTP client")
            result = {i: doc for i, doc in enumerate(docs)}
            print(f"DEBUG: Created docstore dict with {len(result)} entries")
            return result
        except Exception as e:
            print(f"DEBUG: Error getting all docs: {e}")
            return {}
    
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
            url = urljoin(self.client.base_url, f"search")
            response = self.client.session.post(
                url,
                json=payload,
                timeout=30, verify=False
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
            url1 = urljoin(self.client.base_url, f"agent/{self.name}/search")
            response = self.client.session.post(
                url=url1,
                json=payload, 
                timeout=300, 
                verify=False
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
            url = urljoin(self.client.base_url, f"search/filtered")
            response = self.client.session.post(url, json=payload, timeout=30, verify=False)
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

    def metadata_search(self, filters: Dict[str, Any], match_mode: str = "contains", k: int = 20) -> List[Document]:
        """Pure metadata search - no vector similarity, server-side docstore traversal"""
        try:
            payload = {
                "kb_type": self.name,
                "filters": filters,
                "match_mode": match_mode,
                "k": k
            }
            url = urljoin(self.client.base_url, f"search/metadata")
            response = self.client.session.post(url, json=payload, timeout=30, verify=False)
            response.raise_for_status()
            data = response.json()
            if not data.get("success", False):
                raise Exception(f"Metadata search failed: {data.get('message', 'Unknown error')}")

            documents = []
            for doc_data in data.get("documents", []):
                doc = Document(
                    page_content=doc_data["content"],
                    metadata=doc_data["metadata"]
                )
                documents.append(doc)

            return documents
        except Exception as e:
            raise Exception(f"Metadata search failed: {str(e)}")
