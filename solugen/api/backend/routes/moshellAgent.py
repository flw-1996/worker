import os
import asyncio
from fastapi import APIRouter
from pydantic import BaseModel
from backend.entity.base.Result import Result
from backend.entity.base.Log import log
from backend.common.handle_exceptions_decorator import handle_exceptions
from backend.bm25.bm25_retriever_api import BM25Retriever, retriever_cache

router = APIRouter(prefix="/moshell/rag", tags=["Moshell"])

_project_root = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
KNOWLEDGE_JSON_DIR = os.path.join(_project_root, 'solu_agent', 'agent_mcg', 'knowledge', 'kiro_cli_format_json')
KNOWLEDGE_VECTOR_DIR = os.path.join(KNOWLEDGE_JSON_DIR, 'vectors')


class RetrieveReq(BaseModel):
    question: str
    top_k: int = 5
    chunk_top_k: int = 5
    special_top_k: int = 3
    max_chunks: int = 10
    similarity_threshold: float = 0.15


def _bm25_search(question: str, top_k: int):
    if KNOWLEDGE_JSON_DIR not in retriever_cache:
        retriever_cache[KNOWLEDGE_JSON_DIR] = BM25Retriever(json_dir=KNOWLEDGE_JSON_DIR)
    results = retriever_cache[KNOWLEDGE_JSON_DIR].search(question, top_k=top_k)
    return [{
        'source_file': r.get('source_file', 'N/A'),
        'key': r.get('template_key', 'N/A'),
        'similarity': r.get('score', 'N/A'),
        'content': r.get('template_content', '')
    } for r in results]


async def _semantic_search(question: str, top_k: int, chunk_top_k: int, special_top_k: int,
                           max_chunks: int, similarity_threshold: float):
    try:
        from backend.miniLlm.allminilml6v2_retriever_api import (
            load_knowledge_base, chunk_long_query, search_in_common_pool, search_in_special_pool, embedding_model
        )
        import numpy as np

        all_docs = load_knowledge_base(KNOWLEDGE_VECTOR_DIR)
        if not all_docs:
            return [], {}

        special_files = {"templates_license_capacity_split.json", "templates_license_features_split.json"}
        special_docs = [d for d in all_docs if d['source_file'] in special_files]
        knowledge_base = [d for d in all_docs if d['source_file'] not in special_files]

        loop = asyncio.get_event_loop()
        query_chunks = await loop.run_in_executor(None, chunk_long_query, question, 10, max_chunks, True)
        # chunk_long_query returns [] for short English queries - fall back to whole question
        if not query_chunks:
            query_chunks = [question]
        # chunk_long_query returns plain strings, normalize to text list
        chunk_texts = [c['text'] if isinstance(c, dict) else c for c in query_chunks]
        query_vectors = await loop.run_in_executor(
            None, lambda: embedding_model.encode(chunk_texts, normalize_embeddings=True)
        )

        results, _ = search_in_common_pool(knowledge_base, query_vectors, query_chunks, similarity_threshold, True)
        results = sorted(results, key=lambda x: x.get('similarity', 0), reverse=True)[:top_k]

        return results, {}
    except Exception as e:
        log.warning(f"Semantic search failed: {e}")
        return [], {}


@router.post("/retrieve", response_model=Result)
@handle_exceptions
async def retrieve(req: RetrieveReq):
    bm25_results, (semantic_results, categorized) = await asyncio.gather(
        asyncio.get_event_loop().run_in_executor(None, _bm25_search, req.question, req.top_k),
        _semantic_search(req.question, req.top_k, req.chunk_top_k, req.special_top_k, req.max_chunks, req.similarity_threshold)
    )

    seen, combined = set(), []
    for item in bm25_results + semantic_results:
        k = (item.get('source_file', ''), item.get('key', ''))
        if k not in seen:
            seen.add(k)
            combined.append(item)

    log.info(f"[moshell/rag] {len(combined)} results (BM25={len(bm25_results)}, semantic={len(semantic_results)}) for: {req.question[:60]}")
    return Result.ok({"results": combined, "categorized": categorized})
