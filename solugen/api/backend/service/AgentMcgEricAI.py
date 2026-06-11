import os
import asyncio
import json
import httpx
from backend.entity.base.Log import log
from backend.service.BaseService import BaseService
from backend.settings import solu_gen_controller_settings
from backend.vo.search import ReqVo
from backend.service.SearchService import (
    _add_session,
    _save_chat_history,
    _update_session_title,
    _update_chat_history_status,
    _get_recent_chat_history,
    _build_formatted_history,
    _filter_empty_responses,
)

_current_file = os.path.abspath(__file__)
_project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(_current_file))))
CONTEXT_DIR = os.path.join(_project_root, 'solu_agent', 'agent_mcg', 'context', 'kiro_cli_format_md')
KNOWLEDGE_JSON_DIR = os.path.join(_project_root, 'solu_agent', 'agent_mcg', 'knowledge', 'kiro_cli_format_json')
KNOWLEDGE_VECTOR_DIR = os.path.join(_project_root, 'solu_agent', 'agent_mcg', 'knowledge', 'kiro_cli_format_json', 'vectors')


from solu_agent.agent_mcg.prompt.template_prompt import combined_prompt, generate_code_prompt
from solu_agent.agent_mcg.tools.prompt_formatter import format_history_text
from solu_agent.agent_mcg.tools.token_calculator import calculate_token_percentage, format_token_info, estimate_tokens


def _read_md(filename):
    fp = os.path.join(CONTEXT_DIR, filename)
    return open(fp, 'r', encoding='utf-8').read() if os.path.exists(fp) else ''


_SYSTEM_PROMPT = combined_prompt.format(
    moshell_grammar_basic=_read_md('moshell_grammar_basic.md'),
    moshell_grammar_rule=_read_md('moshell_grammar_rule.md'),
    moshell_grammar_pm=_read_md('moshell_grammar_pm.md'),
    context='', chat_history='', question='', token_percentage='',
)


class AgentMcgEricAI(BaseService):

    def __init__(self, db_managers, backend_agent_name, kiro_agent_name, frontend_agent_name):
        super().__init__(db_managers)
        self.primary_db_manager = self.db_managers[0]
        self.backend_agent_name = backend_agent_name

        import sys
        if _project_root not in sys.path:
            sys.path.insert(0, _project_root)

    async def _retrieve(self, question: str):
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
                            "query": question, "top_k": 15, "chunk_top_k": 10,
                            "special_top_k": 5, "vector_dir": KNOWLEDGE_VECTOR_DIR,
                            "similarity_threshold": 0.15, "special_threshold": 0.15,
                            "exact_match_boost": 0.1, "return_scores": True,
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
        return combined_results, categorized

    async def chat(self, req: ReqVo.SearchChatVo):
        db_manager = self.primary_db_manager

        try:
            eid = req.eid
            chat_history = req.chatHistory
            session_id = req.sessionId
            model = req.llm
        except Exception as e:
            yield f"Error: Invalid parameters - {str(e)}"
            return

        latest_chat = chat_history[-1]
        question_context = latest_chat.get('question')
        current_question = question_context
        if question_context and "\n" in question_context:
            first_line = question_context.split("\n", 1)[0]
            if "Ask" in first_line:
                current_question = question_context.split("\n", 1)[1]

        if not session_id:
            session_id = _add_session(db_manager, eid, question_context)
        else:
            _update_session_title(db_manager, session_id, question_context)
            to_delete = [i["id"] for i in chat_history if i.get("id") is not None and i.get("status") == 0]
            if to_delete:
                _update_chat_history_status(db_manager, to_delete)

        chat_history = [i for i in chat_history if i.get("status") == 1]
        recent_history = _get_recent_chat_history(chat_history, 10)
        chat_history_text = format_history_text(
            _filter_empty_responses(_build_formatted_history(recent_history))[-10:]
        )

        try:
            combined_results, categorized = await self._retrieve(current_question)

            system_prompt = _SYSTEM_PROMPT
            context_tokens = estimate_tokens(system_prompt)

            def _build_user_msg(results):
                ctx = ('\n\n--- Retrieved Templates ---\n'
                       + json.dumps(results, indent=2, ensure_ascii=False)) if results else ''
                return generate_code_prompt.format(
                    moshell_grammar_basic='', moshell_grammar_rule='', moshell_grammar_pm='',
                    context=ctx,
                    chat_history=chat_history_text,
                    question=current_question,
                    token_percentage='{token_percentage}',
                )

            user_msg = _build_user_msg(combined_results)
            token_info = calculate_token_percentage(user_msg)
            total_tokens = estimate_tokens(user_msg) + context_tokens
            token_info['token_count'] = total_tokens
            token_info['percentage'] = round(total_tokens / token_info['max_tokens'] * 100, 2)
            token_info['remaining'] = token_info['max_tokens'] - total_tokens

            if token_info['percentage'] > 68 and categorized:
                keyword_results = categorized.get('keyword', [])
                whole_common = categorized.get('whole_common_worker_0', [])
                common_chunks = {k: v for k, v in categorized.items() if k.startswith('common_worker_0_chunk')}
                special_whole = {k: v for k, v in categorized.items() if k.startswith('whole_special_worker_')}
                special_chunks = {k: v for k, v in categorized.items() if k.startswith('special_worker_') and '_chunk' in k}

                def rebuild(kw, wc, ws, sc, cc):
                    seen, out = set(), []
                    for item in keyword_results[:kw] + whole_common[:wc]:
                        k = (item.get('source_file', ''), item.get('key', ''))
                        if k not in seen: seen.add(k); out.append(item)
                    for name, items in {**special_whole, **special_chunks, **common_chunks}.items():
                        lim = ws.get(name, sc.get(name, cc.get(name, len(items))))
                        for item in items[:lim]:
                            k = (item.get('source_file', ''), item.get('key', ''))
                            if k not in seen: seen.add(k); out.append(item)
                    return out

                def calc(results):
                    return estimate_tokens(_build_user_msg(results)) + context_tokens

                kw_lim, wc_lim = len(keyword_results), len(whole_common)
                ws_lims = {k: len(v) for k, v in special_whole.items()}
                sc_lims = {k: len(v) for k, v in special_chunks.items()}
                cc_lims = {k: len(v) for k, v in common_chunks.items()}

                def over(): return calc(rebuild(kw_lim, wc_lim, ws_lims, sc_lims, cc_lims)) / token_info['max_tokens'] > 0.68

                if over(): kw_lim = max(1, int(len(keyword_results) * 0.2))
                if over():
                    wc_target = max(1, int(len(whole_common) * 0.3))
                    while over() and wc_lim > wc_target: wc_lim -= 1
                for name in special_whole:
                    t = max(1, int(len(special_whole[name]) * 0.3))
                    while over() and ws_lims[name] > t: ws_lims[name] -= 1
                for name in sorted(special_chunks):
                    t = max(1, int(len(special_chunks[name]) * 0.3))
                    while over() and sc_lims[name] > t: sc_lims[name] -= 1
                for name in sorted(common_chunks):
                    t = max(1, int(len(common_chunks[name]) * 0.3))
                    while over() and cc_lims[name] > t: cc_lims[name] -= 1

                combined_results = rebuild(kw_lim, wc_lim, ws_lims, sc_lims, cc_lims)
                user_msg = _build_user_msg(combined_results)
                total_tokens = calc(combined_results)
                token_info['token_count'] = total_tokens
                token_info['percentage'] = round(total_tokens / token_info['max_tokens'] * 100, 2)
                token_info['remaining'] = token_info['max_tokens'] - total_tokens

            user_msg = user_msg.replace('{token_percentage}', format_token_info(token_info))

            messages = [
                {"role": "system", "content": system_prompt},
                {"role": "user",   "content": user_msg},
            ]

            full_answer = ""
            has_error = False
            try:
                async with httpx.AsyncClient(timeout=120) as client:
                    async with client.stream(
                        "POST",
                        f"http://localhost:{solu_gen_controller_settings.server_port}/solu/ericai/chat",
                        json={"model": model, "messages": messages, "stream": True},
                    ) as response:
                        if response.status_code != 200:
                            error_msg = await response.aread()
                            has_error = True
                            log.error(f"EricAI error: {error_msg.decode()}")
                            yield f"Error: {error_msg.decode()}"
                            return
                        async for chunk in response.aiter_text():
                            full_answer += chunk
                            yield chunk
            except Exception as e:
                log.error(f"EricAI stream error: {e}", exc_info=True)
                yield f"Error: {str(e)}"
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
                    step_responses=[],
                )

        except Exception as e:
            log.error(f"AgentMcgEricAI error: {e}", exc_info=True)
            yield f"Error: {str(e)}"
