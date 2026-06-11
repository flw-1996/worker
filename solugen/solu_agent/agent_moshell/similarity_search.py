import re
from common.logger import logger

def similarity_search(vector, question: str, intent: str, k: int = 10, metadata: dict = None):
        
        """Similarity-based retrieval
        
        For questions without metadata, use original question.
        For questions with metadata, this method should not be called as search_with_metadata handles it.
        """
        try:
            # Use original question for pure similarity search (no metadata case)
            search_query = question
            
            if metadata and any(key in metadata for key in ['syscons_id', 'requested_{field}', 'sc_query']):
                search_query = clean_question_for_similarity(question)
                logger.debug(f"Using cleaned question for similarity search: '{question}' -> '{search_query}'")
            else:
            # 对于系统常量查询，使用更具体的搜索
                if any(term in question.upper() for term in ['RC', 'RP']):
                    search_query = f"system_constant {question} parameter_name"
            print(f"DEBUG: Final similarity search query: '{search_query}'")  # 添加这行

            all_filtered_docs = vector.similarity_search(search_query, k=k*3)

            return all_filtered_docs[:k]
        
        except Exception as e:
            logger.error(f"Error in similarity search: {str(e)}")
            return []
        
def remove_metadata_terms(question: str) -> str:
        """Remove metadata terms from question
        
        Args:
            question: Input question
            mode: 'basic' for simple cleaning, 'similarity' for similarity search optimization
        """
        clean_question = question
        clean_question = re.sub(r'@moshell\s*', '', clean_question, flags=re.IGNORECASE)
        clean_question = re.sub(r'\s+', ' ', clean_question).strip()
        
        return clean_question
    
def clean_question_for_similarity(question: str) -> str:
    """Clean question by removing metadata terms for better similarity search"""
    return remove_metadata_terms(question)