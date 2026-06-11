"""Custom search functionality"""

from typing import List, Dict, Any, Optional
from langchain_core.documents import Document

class CustomSearchHandler:
    """Custom search handler"""
    
    def __init__(self, vector_manager):
        self.vector_manager = vector_manager
    
    def multi_kb_search(self, query: str, kb_types: List[str], k: int = 5) -> Dict[str, List[Document]]:
        """Multi knowledge base search"""
        results = {}
        for kb_type in kb_types:
            try:
                vector_store = self.vector_manager.get_vector_store(kb_type)
                docs = vector_store.similarity_search(query, k=k)
                results[kb_type] = docs
            except Exception as e:
                results[kb_type] = []
        return results
    
    def kb_filtered_search(self, query: str, kb_type: str, filters: Dict[str, Any], k: int = 10) -> List[Document]:
        """Knowledge base filtered search"""
        vector_store = self.vector_manager.get_vector_store(kb_type)
        docs = vector_store.similarity_search(query, k=k*2)  # Get more candidates
        
        # Apply filters
        filtered_docs = []
        for doc in docs:
            match = True
            for key, value in filters.items():
                if key not in doc.metadata:
                    match = False
                    break
                if isinstance(value, list):
                    if doc.metadata[key] not in value:
                        match = False
                        break
                else:
                    if doc.metadata[key] != value:
                        match = False
                        break
            if match:
                filtered_docs.append(doc)
                if len(filtered_docs) >= k:
                    break
        
        return filtered_docs
    
    def kb_similarity_search_with_threshold(self, query: str, kb_type: str, threshold: float = 0.7, k: int = 10) -> List[Dict[str, Any]]:
        """Knowledge base similarity search with threshold"""
        vector_store = self.vector_manager.get_vector_store(kb_type)
        docs_with_scores = vector_store.similarity_search_with_score(query, k=k)
        
        results = []
        for doc, score in docs_with_scores:
            if score <= threshold:  # FAISS distance: smaller is more similar
                results.append({
                    "content": doc.page_content,
                    "metadata": doc.metadata,
                    "score": float(score)
                })
        
        return results