"""Metadata-based search for agent_moshell.

Metadata fields (unified array format from intent_detector):
  sc_ids        - List of System Constant IDs → exact filter (system_constant)
  cxcs          - List of CXC numbers → exact filter (FeatureKey)
  feature_names - List of feature names → similarity search (too fuzzy for filter)
  mo_terms      - List of MOM identifiers → filter (MoClassName / AttributeName)
"""
import logging
from . import similarity_search as ss


def search_with_metadata(vector_store, question: str, metadata: dict, intent: str, k: int = 10):
    """OR search across all metadata values. Falls back to similarity search when no metadata or no results."""
    if not metadata or not any(v for v in metadata.values() if v):
        return ss.similarity_search(vector_store, question, intent, k=k, metadata=metadata)

    matched_docs, seen_ids = [], set()

    def _add(docs):
        for doc in docs:
            key = doc.page_content[:80]
            if key not in seen_ids:
                seen_ids.add(key)
                matched_docs.append(doc)

    # sc_ids → exact filter on system_constant
    for sc_id in metadata.get("sc_ids", []):
        _add(_filter(vector_store, {"system_constant": sc_id}, k))

    # cxcs → exact filter on CXC (stored as "CXC" in vector store)
    for cxc in metadata.get("cxcs", []):
        _add(_filter(vector_store, {"CXC": cxc}, k))

    # mo_terms → filter on MoClassName OR AttributeName
    for term in metadata.get("mo_terms", []):
        for filter_key in ("MoClassName", "AttributeName"):
            _add(_filter(vector_store, {filter_key: term}, k))

    # feature_names: FAJ numbers → contains filter; others → similarity search
    import re as _re
    has_feature_names = bool(metadata.get("feature_names"))
    for name in metadata.get("feature_names", []):
        faj_match = _re.search(r'FAJ[\s]*(\d[\d\s]*)', name, _re.IGNORECASE)
        if faj_match:
            digits = _re.sub(r'\s+', '', faj_match.group(1))
            _add(_filter(vector_store, {"FAJ": digits}, k))
            _add(_filter(vector_store, {"FAJ": digits[-4:]}, k))
        else:
            _add(ss.similarity_search(vector_store, name, intent, k=k, metadata={}))

    # Always supplement with original question similarity search to preserve full semantic context
    _add(ss.similarity_search(vector_store, question, intent, k=k, metadata={}))

    if matched_docs:
        print(f"[Metadata] Found {len(matched_docs)} documents")
        return matched_docs

    # For precise sc/cxc queries, don't fall back — empty is a valid answer
    if metadata.get("sc_ids") or metadata.get("cxcs"):
        print(f"[Metadata] No exact match, returning empty")
        return []

    return ss.similarity_search(vector_store, question, intent, k=k, metadata=metadata)


def _filter(vector_store, filters: dict, k: int):
    """Single metadata filter call with error handling."""
    try:
        return vector_store.metadata_search(filters=filters, match_mode="contains", k=k)
    except Exception as e:
        logging.error(f"[Metadata] filter {filters} failed: {e}")
        return []
