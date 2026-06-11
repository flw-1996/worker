from typing import Dict, List, TypedDict


class State(TypedDict):
    question: str
    mkr_mode: str
    context: List[str]
    answer: str
    gtms_state_raw: str
    chat_history: List[dict]
    sources: List[dict]
    description: str
    intent: str
    context_docs: List
    metadata: Dict
    sub_queries: List[str]       # rewritten sub-queries from QueryRewriter
    retrieval_groups: List[Dict] # [{query: str, docs: List}] per sub-query
