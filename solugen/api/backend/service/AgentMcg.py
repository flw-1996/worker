import os
import asyncio
import json as _json
import datetime as _dt
import httpx
from backend.entity.base.Log import log
from backend.service.BaseService import BaseService
from backend.vo.search import ReqVo
from backend.settings import solu_gen_controller_settings
from backend.common.response_formatter import process_kirocli_stream
from backend.service.SearchService import (
    _add_session,
    _save_chat_history,
    _update_session_title,
    _update_chat_history_status,
    _get_recent_chat_history,
    _build_formatted_history,
    _filter_empty_responses
)

_current_file = os.path.abspath(__file__)
_project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(_current_file))))
CONTEXT_DIR = os.path.join(_project_root, 'solu_agent', 'agent_mcg', 'context', 'kiro_cli_format_md')
KNOWLEDGE_JSON_DIR = os.path.join(_project_root, 'solu_agent', 'agent_mcg', 'knowledge', 'kiro_cli_format_json')
KNOWLEDGE_VECTOR_DIR = os.path.join(_project_root, 'solu_agent', 'agent_mcg', 'knowledge', 'kiro_cli_format_json', 'vectors')

# Token optimization threshold (percentage of MAX_TOKENS)
# When prompt exceeds this ratio, RAG results are progressively trimmed
TOKEN_THRESHOLD_PCT = 0.60
BUILD_PROMPT_THRESHOLD_PCT = 0.20
MAX_TOKENS = 200000


class AgentMcg(BaseService):

    def __init__(self, db_managers, backend_agent_name, kiro_agent_name, frontend_agent_name, use_acp=False):
        super().__init__(db_managers)
        self.primary_db_manager = self.db_managers[0]
        self.backend_agent_name = backend_agent_name
        self.kiro_agent_name = kiro_agent_name
        self.frontend_agent_name = frontend_agent_name
        self.use_acp = use_acp
        
        import sys
        import os
        current_dir = os.path.dirname(os.path.abspath(__file__))
        api_dir = os.path.dirname(os.path.dirname(current_dir))
        root_dir = os.path.dirname(api_dir)
        if root_dir not in sys.path:
            sys.path.insert(0, root_dir)

    async def _call_acp(self, prompt, model, agent_name):
        from backend.service.KiroAgent import call_acp_stream
        async for chunk in call_acp_stream(prompt, model, agent_name, cwd="/tmp", tag="MCG"):
            yield chunk

    async def _retrieve(self, question: str, top_k: int = 5, chunk_top_k: int = 5, special_top_k: int = 3, max_chunks: int = 10):
        async def _bm25():
            try:
                async with httpx.AsyncClient(timeout=30) as client:
                    r = await client.post(
                        f"http://localhost:{solu_gen_controller_settings.server_port}/solu/bm25_search",
                        json={"query": question, "top_k": 15, "json_dir": KNOWLEDGE_JSON_DIR}
                    )
                    if r.status_code == 200:
                        return [{
                            'source_file': item.get('source_file', 'N/A'),
                            'key': item.get('template_key', 'N/A'),
                            'similarity': item.get('score', 'N/A'),
                            'content': item.get('template_content', '')
                        } for item in r.json().get('results', [])]
            except Exception as e:
                log.warning(f"BM25 search failed: {e}")
            return []

        async def _semantic():
            try:
                async with httpx.AsyncClient(timeout=30) as client:
                    r = await client.post(
                        f"http://localhost:{solu_gen_controller_settings.server_port}/solu/semantic_search_allminilml6v2",
                        json={
                            "query": question, "top_k": top_k, "chunk_top_k": chunk_top_k,
                            "special_top_k": special_top_k, "vector_dir": KNOWLEDGE_VECTOR_DIR,
                            "similarity_threshold": 0.15, "special_threshold": 0.15,
                            "exact_match_boost": 0.1, "return_scores": True,
                            "max_chunks": max_chunks,
                            "special_files": (
                                ["templates_license_capacity_split.json", "templates_license_features_split.json"],
                                ["templates_pdf_cpi"],
                            )
                        }
                    )
                    if r.status_code == 200:
                        data = r.json()
                        return data.get('results', []), data.get('categorized', {})
            except Exception as e:
                log.warning(f"Semantic search failed: {e}")
            return [], {}

        (bm25_results, (semantic_results, categorized)) = await asyncio.gather(_bm25(), _semantic())


        seen, combined_results = set(), []
        for item in bm25_results + semantic_results:
            k = (item.get('source_file', ''), item.get('key', ''))
            if k not in seen:
                seen.add(k)
                combined_results.append(item)
        log.info(f"[_retrieve] {len(combined_results)} results (BM25={len(bm25_results)}, semantic={len(semantic_results)}) for: {question[:60]}")
        return combined_results, categorized

    async def build_prompt(self, question: str, chat_history_text: str = "", max_tokens: int = None) -> str:
        import json
        from solu_agent.agent_mcg.tools.token_calculator import estimate_tokens, calculate_token_percentage

        combined_results, categorized = await self._retrieve(question, top_k=5, chunk_top_k=5, special_top_k=5, max_chunks=15)
        knowledge_instruction = f'IMPORTANT: ONLY answer this specific current question: "{question}"'

        def _build(results):
            ctx = (
                "\n\n--- Knowledge Base Context ---\n" + json.dumps(results, indent=2, ensure_ascii=False)
                if results else ""
            )
            return (
                f'The following is your Knowledge Base Context for this question.\n'
                f'Treat it as the verified knowledge source (equivalent to {{context}} in your system prompt).\n'
                + ctx
                + f'\n\n{chat_history_text}\n\n'
                + knowledge_instruction
            )

        # Count system context tokens (kiro-cli loads these as system prompt)
        context_tokens = 0
        try:
            if os.path.exists(CONTEXT_DIR):
                for fn in os.listdir(CONTEXT_DIR):
                    if fn.endswith('.md'):
                        with open(os.path.join(CONTEXT_DIR, fn), 'r', encoding='utf-8') as f:
                            context_tokens += estimate_tokens(f.read())
        except Exception as e:
            log.warning(f"[build_prompt] context_tokens error: {e}")

        def _total_tokens(results):
            return estimate_tokens(_build(results)) + context_tokens

        _max_tokens = max_tokens or MAX_TOKENS

        initial_pct = _total_tokens(combined_results) / _max_tokens * 100
        if not categorized or initial_pct / 100 <= BUILD_PROMPT_THRESHOLD_PCT:
            return _build(combined_results)

        # Token optimization: progressively reduce RAG results (mirrors chat() logic)
        keyword_results = categorized.get('keyword', [])
        whole_common = categorized.get('whole_common_worker_0', [])
        common_chunks = {k: v for k, v in categorized.items() if k.startswith('common_worker_0_chunk')}
        special_whole = {k: v for k, v in categorized.items() if k.startswith('whole_special_worker_')}
        special_chunks = {k: v for k, v in categorized.items() if k.startswith('special_worker_') and '_chunk' in k}

        # Identify BM25-only results not present in any categorized bucket
        categorized_keys = set()
        for items in categorized.values():
            for item in items:
                categorized_keys.add((item.get('source_file', ''), item.get('key', '')))
        bm25_only = [item for item in combined_results if (item.get('source_file', ''), item.get('key', '')) not in categorized_keys]

        kw_lim = len(keyword_results)
        wc_lim = len(whole_common)
        ws_lims = {k: len(v) for k, v in special_whole.items()}
        sc_lims = {k: len(v) for k, v in special_chunks.items()}
        cc_lims = {k: len(v) for k, v in common_chunks.items()}
        # Pre-compute per-item token cost once (avoid repeated json.dumps in loops)
        _item_tok = {}
        for item in combined_results:
            k = (item.get('source_file', ''), item.get('key', ''))
            if k not in _item_tok:
                _item_tok[k] = estimate_tokens(json.dumps(item, ensure_ascii=False))

        def _rebuild(kw, wc, ws, sc, cc):
            seen, out = set(), []
            for item in bm25_only:
                k = (item.get('source_file', ''), item.get('key', ''))
                if k not in seen: seen.add(k); out.append(item)
            for item in keyword_results[:kw] + whole_common[:wc]:
                k = (item.get('source_file', ''), item.get('key', ''))
                if k not in seen: seen.add(k); out.append(item)
            for name, items in special_whole.items():
                for item in items[:ws.get(name, len(items))]:
                    k = (item.get('source_file', ''), item.get('key', ''))
                    if k not in seen: seen.add(k); out.append(item)
            for name, items in special_chunks.items():
                for item in items[:sc.get(name, len(items))]:
                    k = (item.get('source_file', ''), item.get('key', ''))
                    if k not in seen: seen.add(k); out.append(item)
            for name, items in common_chunks.items():
                for item in items[:cc.get(name, len(items))]:
                    k = (item.get('source_file', ''), item.get('key', ''))
                    if k not in seen: seen.add(k); out.append(item)
            return out

        # Fast _over(): sum cached per-item tokens, no json.dumps/tiktoken per call
        _overhead_tok = estimate_tokens(_build([])) + context_tokens
        _target_tok = int(_max_tokens * BUILD_PROMPT_THRESHOLD_PCT)

        def _over():
            tok = sum(_item_tok.get((r.get('source_file', ''), r.get('key', '')), 0)
                      for r in _rebuild(kw_lim, wc_lim, ws_lims, sc_lims, cc_lims)) + _overhead_tok
            return tok > _target_tok

        if _over(): kw_lim = max(1, int(len(keyword_results) * 0.2))
        if _over():
            wc_target = max(1, int(len(whole_common) * 0.3))
            while _over() and wc_lim > wc_target: wc_lim -= 1
        if _over():
            for name in special_whole:
                target = max(1, int(len(special_whole[name]) * 0.3))
                while _over() and ws_lims[name] > target: ws_lims[name] -= 1
        if _over():
            sc_keys = sorted(special_chunks)
            sc_targets = {k: max(1, int(len(special_chunks[k]) * 0.3)) for k in sc_keys}
            while _over() and any(sc_lims[k] > sc_targets[k] for k in sc_keys):
                for k in sc_keys:
                    if sc_lims[k] > sc_targets[k]: sc_lims[k] -= 1
                    if not _over(): break
        if _over():
            cc_keys = sorted(common_chunks)
            cc_targets = {k: max(1, int(len(common_chunks[k]) * 0.3)) for k in cc_keys}
            while _over() and any(cc_lims[k] > cc_targets[k] for k in cc_keys):
                for k in cc_keys:
                    if cc_lims[k] > cc_targets[k]: cc_lims[k] -= 1
                    if not _over(): break

        final_results = _rebuild(kw_lim, wc_lim, ws_lims, sc_lims, cc_lims)
        final_tokens = _total_tokens(final_results)

        if solu_gen_controller_settings.debug_print:
            log.info(f"[build_prompt] Token trimming results:")
            log.info(f"  bm25_only: {len(bm25_only)} items (not trimmed)")
            log.info(f"  keyword: {kw_lim}/{len(keyword_results)} items")
            log.info(f"  whole_common: {wc_lim}/{len(whole_common)} items")
            for name in sorted(ws_lims): log.info(f"  {name}: {ws_lims[name]}/{len(special_whole.get(name, []))} items")
            for name in sorted(sc_lims): log.info(f"  {name}: {sc_lims[name]}/{len(special_chunks.get(name, []))} items")
            for name in sorted(cc_lims): log.info(f"  {name}: {cc_lims[name]}/{len(common_chunks.get(name, []))} items")
            log.info(f"  final: {len(final_results)} items, {final_tokens} tokens ({final_tokens/_max_tokens*100:.1f}% of {_max_tokens})")
            for r in final_results: log.info(f"    - [{r.get('source_file','?')}] {r.get('key','?')[:80]}")
        return _build(final_results)

    async def chat(self, req: ReqVo.SearchChatVo):
        db_manager = self.primary_db_manager
        
        try:
            eid = req.eid
            chat_history = req.chatHistory
            session_id = req.sessionId
        except Exception as e:
            log.error(f"Parameter error: {e}")
            yield f"Error: Invalid parameters - {str(e)}"
            return
        
        import uuid
        request_id = str(uuid.uuid4())[:8]
        log.info(f"[{request_id}] Starting {self.backend_agent_name} request for session: {session_id}")
        
        latest_chat = chat_history[-1]
        question_context = latest_chat.get('question')
        

        if not session_id:
            session_id = _add_session(db_manager, eid, question_context)
        else:
            _update_session_title(db_manager, session_id, question_context)
            to_delete_chat_history_ids = [item["id"] for item in chat_history if
                                          item.get("id") is not None and item.get("status") == 0]
            if to_delete_chat_history_ids:
                _update_chat_history_status(db_manager, to_delete_chat_history_ids)

        chat_history = [item for item in chat_history if item.get("status") == 1]
        recent_history = _get_recent_chat_history(chat_history, 10)
        formatted_history = _build_formatted_history(recent_history)
        filtered_history = _filter_empty_responses(formatted_history)

        try:
            from solu_agent.agent_mcg.tools.prompt_formatter import format_history_text
            from solu_agent.agent_mcg.tools.token_calculator import calculate_token_percentage, format_token_info, estimate_tokens
            import json
            
            current_question = question_context
            if question_context and "\n" in question_context:
                first_line = question_context.split("\n", 1)[0]
                if "Ask" in first_line:
                    current_question = question_context.split("\n", 1)[1]

            combined_results, categorized = await self._retrieve(current_question)
            
            if solu_gen_controller_settings.debug_print:
                print(f"[{eid}] [{session_id}] \n[FINAL TEMPLATES TO LLM]")
                print(f"[{eid}] [{session_id}]   Total: {len(combined_results)} templates")
                if combined_results:
                    first = combined_results[0]
                    print(f"[{eid}] [{session_id}]   1. [File: {first.get('source_file', 'N/A')}] [Template: {first.get('key', 'N/A')}] (sim: {first.get('similarity', 'N/A')})")
                    for idx, item in enumerate(combined_results[1:], 2):
                        source = item.get('source_file', 'N/A')
                        key = item.get('key', 'N/A')
                        sim = item.get('similarity', 'N/A')
                        print(f"[{eid}] [{session_id}]   {idx}. [{source}] {key} (sim: {sim})")
                print(f"[{eid}] [{session_id}] ")
            
            combined_context = "\n\n--- Retrieved Templates (Combined & Deduplicated) ---\n" + json.dumps(combined_results, indent=2, ensure_ascii=False) if combined_results else ""
            
            recent_hist = filtered_history[-10:] if len(filtered_history) > 10 else filtered_history
            chat_history_text = format_history_text(recent_hist)
            
            knowledge_instruction = f"""
            IMPORTANT: ONLY answer this specific current question: "{current_question}"
            """
            prompt = knowledge_instruction + "\n\n" + chat_history_text + combined_context + "\n\n" + knowledge_instruction

            context_tokens = 0
            if os.path.exists(CONTEXT_DIR):
                for filename in os.listdir(CONTEXT_DIR):
                    if filename.endswith('.md'):
                        filepath = os.path.join(CONTEXT_DIR, filename)
                        with open(filepath, 'r', encoding='utf-8') as f:
                            file_tokens = estimate_tokens(f.read())
                            context_tokens += file_tokens
                            log.info(f"Context file {filename}: {file_tokens} tokens")
            else:
                log.warning(f"Context directory not found: {CONTEXT_DIR}")
            
            prompt_tokens = estimate_tokens(prompt)
            total_tokens = prompt_tokens + context_tokens
            _max_tokens = getattr(req, 'maxTokens', None) or MAX_TOKENS
            token_info = calculate_token_percentage(prompt, _max_tokens)
            token_info['token_count'] = total_tokens
            token_info['percentage'] = round((total_tokens / token_info['max_tokens']) * 100, 2)
            token_info['remaining'] = token_info['max_tokens'] - total_tokens
            
            if token_info['percentage'] > TOKEN_THRESHOLD_PCT * 100 and categorized:
                # print(f"[{eid}] [{session_id}] \n[TOKEN OPTIMIZATION] Initial: {token_info['percentage']}%")
                
                keyword_results = categorized.get('keyword', [])
                whole_common = categorized.get('whole_common_worker_0', [])
                common_chunks = {k: v for k, v in categorized.items() if k.startswith('common_worker_0_chunk')}
                special_whole_workers = {k: v for k, v in categorized.items() if k.startswith('whole_special_worker_')}
                special_chunk_workers = {k: v for k, v in categorized.items() if k.startswith('special_worker_') and '_chunk' in k}
                
                # Identify BM25-only results not present in any categorized bucket
                categorized_keys = set()
                for items in categorized.values():
                    for item in items:
                        categorized_keys.add((item.get('source_file', ''), item.get('key', '')))
                bm25_only = [item for item in combined_results if (item.get('source_file', ''), item.get('key', '')) not in categorized_keys]
                
                def rebuild_results(kw_limit, wc_limit, ws_limits, sc_limits, cc_limits):
                    seen_keys = set()
                    results = []
                    # Always include BM25-only results (not in any categorized bucket)
                    for item in bm25_only:
                        key = (item.get('source_file', ''), item.get('key', ''))
                        if key not in seen_keys:
                            seen_keys.add(key)
                            results.append(item)
                    for item in keyword_results[:kw_limit]:
                        key = (item.get('source_file', ''), item.get('key', ''))
                        if key not in seen_keys:
                            seen_keys.add(key)
                            results.append(item)
                    for item in whole_common[:wc_limit]:
                        key = (item.get('source_file', ''), item.get('key', ''))
                        if key not in seen_keys:
                            seen_keys.add(key)
                            results.append(item)
                    for worker_name, worker_results in special_whole_workers.items():
                        limit = ws_limits.get(worker_name, len(worker_results))
                        for item in worker_results[:limit]:
                            key = (item.get('source_file', ''), item.get('key', ''))
                            if key not in seen_keys:
                                seen_keys.add(key)
                                results.append(item)
                    for chunk_name, chunk_results_list in special_chunk_workers.items():
                        limit = sc_limits.get(chunk_name, len(chunk_results_list))
                        for item in chunk_results_list[:limit]:
                            key = (item.get('source_file', ''), item.get('key', ''))
                            if key not in seen_keys:
                                seen_keys.add(key)
                                results.append(item)
                    for chunk_name, chunk_results_list in common_chunks.items():
                        limit = cc_limits.get(chunk_name, len(chunk_results_list))
                        for item in chunk_results_list[:limit]:
                            key = (item.get('source_file', ''), item.get('key', ''))
                            if key not in seen_keys:
                                seen_keys.add(key)
                                results.append(item)
                    return results
                
                def calc_token(results):
                    ctx = "\n\n--- Retrieved Templates (Combined & Deduplicated) ---\n" + json.dumps(results, indent=2, ensure_ascii=False) if results else ""
                    p = knowledge_instruction + "\n\n" + chat_history_text + ctx + "\n\n" + knowledge_instruction
                    return estimate_tokens(p) + context_tokens

                # Pre-compute per-item token cost once for fast loop checks
                _item_tok = {}
                for item in combined_results:
                    k = (item.get('source_file', ''), item.get('key', ''))
                    if k not in _item_tok:
                        _item_tok[k] = estimate_tokens(json.dumps(item, ensure_ascii=False))
                _overhead_tok = calc_token([])  # fixed overhead without any results

                def _fast_calc_token(results):
                    """Sum cached per-item tokens + overhead, no json.dumps/tiktoken."""
                    return sum(_item_tok.get((r.get('source_file', ''), r.get('key', '')), 0) for r in results) + _overhead_tok
                
                # Initial limits
                kw_limit = len(keyword_results)
                wc_limit = len(whole_common)
                ws_limits = {k: len(v) for k, v in special_whole_workers.items()}
                sc_limits = {k: len(v) for k, v in special_chunk_workers.items()}
                cc_limits = {k: len(v) for k, v in common_chunks.items()}
                
                # Step 1: Reduce keyword to 20%
                if token_info['percentage'] > TOKEN_THRESHOLD_PCT * 100:
                    kw_target = max(1, int(len(keyword_results) * 0.2))
                    kw_limit = kw_target
                    combined_results = rebuild_results(kw_limit, wc_limit, ws_limits, sc_limits, cc_limits)
                    total_tokens = _fast_calc_token(combined_results)
                    token_info['percentage'] = round((total_tokens / token_info['max_tokens']) * 100, 2)
                    token_info['token_count'] = total_tokens
                    token_info['remaining'] = token_info['max_tokens'] - total_tokens
                    # print(f"[{eid}] [{session_id}]   Reduced keyword to {kw_limit} (20%): {token_info['percentage']}%")
                
                # Step 2: Reduce whole_common to 30% (step=1)
                if token_info['percentage'] > TOKEN_THRESHOLD_PCT * 100:
                    wc_target = max(1, int(len(whole_common) * 0.3))
                    while token_info['percentage'] > TOKEN_THRESHOLD_PCT * 100 and wc_limit > wc_target:
                        wc_limit -= 1
                        wc_limit = max(wc_target, wc_limit)
                        combined_results = rebuild_results(kw_limit, wc_limit, ws_limits, sc_limits, cc_limits)
                        total_tokens = _fast_calc_token(combined_results)
                        token_info['percentage'] = round((total_tokens / token_info['max_tokens']) * 100, 2)
                        token_info['token_count'] = total_tokens
                        token_info['remaining'] = token_info['max_tokens'] - total_tokens
                        # print(f"[{eid}] [{session_id}]     whole_common_worker_0: {wc_limit} → {token_info['percentage']}%")
                    # print(f"[{eid}] [{session_id}]   Reduced whole_common to {wc_limit} (30%): {token_info['percentage']}%")
                
                # Step 3: Reduce whole_special to 30% (step=1)
                if token_info['percentage'] > TOKEN_THRESHOLD_PCT * 100:
                    for worker_name in special_whole_workers:
                        ws_target = max(1, int(len(special_whole_workers[worker_name]) * 0.3))
                        while token_info['percentage'] > TOKEN_THRESHOLD_PCT * 100 and ws_limits[worker_name] > ws_target:
                            ws_limits[worker_name] -= 1
                            ws_limits[worker_name] = max(ws_target, ws_limits[worker_name])
                            combined_results = rebuild_results(kw_limit, wc_limit, ws_limits, sc_limits, cc_limits)
                            total_tokens = _fast_calc_token(combined_results)
                            token_info['percentage'] = round((total_tokens / token_info['max_tokens']) * 100, 2)
                            token_info['token_count'] = total_tokens
                            token_info['remaining'] = token_info['max_tokens'] - total_tokens
                            # print(f"[{eid}] [{session_id}]     {worker_name}: {ws_limits[worker_name]} → {token_info['percentage']}%")
                            if token_info['percentage'] <= TOKEN_THRESHOLD_PCT * 100:
                                break
                    # print(f"[{eid}] [{session_id}]   Reduced whole_special: {token_info['percentage']}%")
                
                # Step 4: Reduce chunk_special to 30% (round-robin across chunks)
                if token_info['percentage'] > TOKEN_THRESHOLD_PCT * 100:
                    sorted_chunks = sorted(special_chunk_workers.keys())
                    sc_targets = {k: max(1, int(len(special_chunk_workers[k]) * 0.3)) for k in sorted_chunks}
                    while token_info['percentage'] > TOKEN_THRESHOLD_PCT * 100 and any(sc_limits[k] > sc_targets[k] for k in sorted_chunks):
                        for chunk_name in sorted_chunks:
                            if sc_limits[chunk_name] > sc_targets[chunk_name]:
                                sc_limits[chunk_name] -= 1
                                combined_results = rebuild_results(kw_limit, wc_limit, ws_limits, sc_limits, cc_limits)
                                total_tokens = _fast_calc_token(combined_results)
                                token_info['percentage'] = round((total_tokens / token_info['max_tokens']) * 100, 2)
                                token_info['token_count'] = total_tokens
                                token_info['remaining'] = token_info['max_tokens'] - total_tokens
                                # print(f"[{eid}] [{session_id}]     {chunk_name}: {sc_limits[chunk_name]} → {token_info['percentage']}%")
                                if token_info['percentage'] <= TOKEN_THRESHOLD_PCT * 100:
                                    break
                        if token_info['percentage'] <= TOKEN_THRESHOLD_PCT * 100:
                            break
                    # print(f"[{eid}] [{session_id}]   Reduced chunk_special: {token_info['percentage']}%")
                
                # Step 5: Reduce common_chunks to 30% (round-robin across chunks)
                if token_info['percentage'] > TOKEN_THRESHOLD_PCT * 100:
                    sorted_common_chunks = sorted(common_chunks.keys())
                    cc_targets = {k: max(1, int(len(common_chunks[k]) * 0.3)) for k in sorted_common_chunks}
                    while token_info['percentage'] > TOKEN_THRESHOLD_PCT * 100 and any(cc_limits[k] > cc_targets[k] for k in sorted_common_chunks):
                        for chunk_name in sorted_common_chunks:
                            if cc_limits[chunk_name] > cc_targets[chunk_name]:
                                cc_limits[chunk_name] -= 1
                                combined_results = rebuild_results(kw_limit, wc_limit, ws_limits, sc_limits, cc_limits)
                                total_tokens = _fast_calc_token(combined_results)
                                token_info['percentage'] = round((total_tokens / token_info['max_tokens']) * 100, 2)
                                token_info['token_count'] = total_tokens
                                token_info['remaining'] = token_info['max_tokens'] - total_tokens
                                # print(f"[{eid}] [{session_id}]     {chunk_name}: {cc_limits[chunk_name]} → {token_info['percentage']}%")
                                if token_info['percentage'] <= TOKEN_THRESHOLD_PCT * 100:
                                    break
                        if token_info['percentage'] <= TOKEN_THRESHOLD_PCT * 100:
                            break
                    # print(f"[{eid}] [{session_id}]   Reduced common_chunks: {token_info['percentage']}%")
                
                # print(f"[{eid}] [{session_id}]   Final: token={token_info['percentage']}%\n")
                combined_context = "\n\n--- Retrieved Templates (Combined & Deduplicated) ---\n" + json.dumps(combined_results, indent=2, ensure_ascii=False) if combined_results else ""
                prompt = knowledge_instruction + "\n\n" + chat_history_text + combined_context + "\n\n" + knowledge_instruction
            
            show_token_info = True
            token_text = format_token_info(token_info) if show_token_info else "- Don't show here"
            
            model = req.llm

            # Inject actual token value into prompt so LLM uses it instead of guessing
            if self.use_acp and token_text:
                prompt = prompt + f"\n\n{{token_percentage}} = {token_text}"

            # Debug: check if BoCS1.1 content made it into the prompt

            if solu_gen_controller_settings.debug_print:
                print(f"\n[{eid}] [{session_id}] {'='*60}")
                print(f"[{eid}] [{session_id}] [TOKEN USAGE]")
                print(f"[{eid}] [{session_id}] {token_text}")
                print(f"[{eid}] [{session_id}] [MODEL] {model}")
                print(f"[{eid}] [{session_id}] {'='*60}\n")

            full_answer = ""
            has_error = False
            
            try:
                if self.use_acp:
                    # ACP JSON-RPC path (persistent process pool, no HTTP overhead)
                    async for chunk in self._call_acp(prompt, model, self.kiro_agent_name):
                        if token_text and '{token_percentage}' in chunk:
                            chunk = chunk.replace('{token_percentage}', token_text)
                        full_answer += chunk
                        yield chunk
                else:
                    # Subprocess fallback via HTTP
                    async with httpx.AsyncClient(timeout=120) as client:
                        async with client.stream(
                            "POST",
                            f"http://localhost:{solu_gen_controller_settings.server_port}/solu/kirocli/chat",
                            json={
                                "message": prompt,
                                "model": model,
                                "agent": self.kiro_agent_name, 
                                "stream": True
                            }
                        ) as response:
                            if response.status_code != 200:
                                error_msg = await response.aread()
                                has_error = True
                                log.error(f"API error: {error_msg.decode()}")
                                yield f"Error: {error_msg.decode()}"
                                return

                            async for chunk in process_kirocli_stream(response.aiter_text(), token_text=token_text):
                                full_answer += chunk
                                yield chunk
                        
            except Exception as stream_error:
                import traceback
                error_detail = traceback.format_exc()
                log.error(f"Stream iteration error: {stream_error}\n{error_detail}")
                error_msg = f"Error: Failed to get response - {str(stream_error)}"
                yield error_msg
                return

            if full_answer and not has_error:
                _save_chat_history(
                    db_manager=db_manager,
                    eid=eid,
                    session_id=session_id,
                    question_context=question_context,
                    question_prompt=question_context,
                    answer=full_answer,
                    agent=self.backend_agent_name,
                    step_responses=[]
                )
            
        except Exception as e:
            import traceback
            error_detail = traceback.format_exc()
            log.error(f"{self.backend_agent_name} error: {e}\n{error_detail}")
            yield f"Error: Failed to get response - {str(e)}"