"""
AgentGtms — GTMS data collection agent with stateful multi-turn conversation.

State machine steps (stored in chat history context):
  INIT        → ask for username
  WAIT_USER   → ask for password
  WAIT_PASS   → login → ask for SP search term
  WAIT_SP     → search SP → show list → ask user to pick
  WAIT_SP_SEL → fetch test case list → show list → ask user to pick
  WAIT_TC_SEL → fetch selected test case details → return result
"""

import json
import re
from typing import List, Dict, Optional

from backend.entity.base.Log import log
from backend.service.BaseService import BaseService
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

# State keys embedded in agent replies as hidden JSON markers
_STATE_MARKER = "<!--GTMS_STATE:"
_STATE_END = "-->"


def _encode_state(state: Dict) -> str:
    return f"{_STATE_MARKER}{json.dumps(state, ensure_ascii=False)}{_STATE_END}"


def _decode_state(text: str) -> Optional[Dict]:
    """Extract the LAST state marker from an AI message."""
    matches = list(re.finditer(
        re.escape(_STATE_MARKER) + r"(.*?)" + re.escape(_STATE_END),
        text, re.DOTALL
    ))
    if not matches:
        return None
    try:
        return json.loads(matches[-1].group(1))
    except Exception:
        return None


def _extract_state_from_history(chat_history: List[Dict]) -> Dict:
    """Walk history newest-first to find the latest persisted state."""
    for item in reversed(chat_history):
        answer = item.get("answer", "") or ""
        state = _decode_state(answer)
        if state:
            return state
    return {"step": "INIT"}


def _sp_list_text(content: List[Dict]) -> str:
    lines = []
    for idx, sp in enumerate(content, 1):
        sp_id = sp.get("id", "N/A")
        sp_name = sp.get("name") or sp.get("attributes", {}).get("itemName", "N/A")
        lines.append(f"  {idx}. {sp_name}  `{sp_id}`")
    return "\n".join(lines)


def _tc_list_text(tc_list: List[Dict]) -> str:
    lines = []
    for idx, tc in enumerate(tc_list, 1):
        attrs = tc.get("attributes", {})
        name = attrs.get("testCaseName") or tc.get("name", "N/A")
        lines.append(f"  {idx}. {name}")
    return "\n".join(lines)


def _format_tc_details(tc_details: List[Dict], client) -> str:
    if not tc_details:
        return "No test case details retrieved."
    lines = []
    for tc in tc_details:
        name = tc.get("name", "N/A")
        fields = tc.get("fields", [])
        instruction = client.get_field(fields, "Test Instruction")
        lines.append(f"### {name}")
        if instruction:
            lines.append(client.clean_html(instruction))
        lines.append("")
    return "\n".join(lines)


class AgentGtms(BaseService):

    def __init__(self, db_managers, backend_agent_name: str, frontend_agent_name: str):
        super().__init__(db_managers)
        self.primary_db_manager = self.db_managers[0]
        self.backend_agent_name = backend_agent_name
        self.frontend_agent_name = frontend_agent_name

    async def chat(self, req: ReqVo.SearchChatVo):
        db_manager = self.primary_db_manager

        try:
            eid = req.eid
            chat_history = req.chatHistory
            session_id = req.sessionId
        except Exception as e:
            yield f"Error: Invalid parameters - {str(e)}"
            return

        latest_chat = chat_history[-1]
        user_input = (latest_chat.get("question") or "").strip()

        # Session management
        if not session_id:
            session_id = _add_session(db_manager, eid, user_input)
        else:
            _update_session_title(db_manager, session_id, user_input)
            to_delete = [item["id"] for item in chat_history
                         if item.get("id") is not None and item.get("status") == 0]
            if to_delete:
                _update_chat_history_status(db_manager, to_delete)

        active_history = [item for item in chat_history if item.get("status") == 1]
        state = _extract_state_from_history(active_history)
        step = state.get("step", "INIT")

        log.info(f"[AgentGtms] session={session_id} step={step} input={user_input[:40]!r}")

        answer = await self._handle_step(step, state, user_input)

        _save_chat_history(
            db_manager=db_manager,
            eid=eid,
            session_id=session_id,
            question_context=user_input,
            question_prompt=user_input,
            answer=answer,
            agent=self.backend_agent_name,
            step_responses=[]
        )

        yield answer

    async def _handle_step(self, step: str, state: Dict, user_input: str) -> str:
        from solu_agent.agent_gtms.gtms_client import GTMSClient

        # ── INIT / WAIT_USER ──────────────────────────────────────────────
        if step in ("INIT", "WAIT_USER"):
            new_state = {"step": "WAIT_PASS", "username": user_input}
            return (
                f"Got it. Now please enter your **GTMS password**:\n"
                + _encode_state(new_state)
            )

        # ── WAIT_PASS: login ──────────────────────────────────────────────
        if step == "WAIT_PASS":
            username = state.get("username", "")
            password = user_input
            client = GTMSClient(verify_ssl=False)
            ok = client.login(username, password)
            if not ok:
                new_state = {"step": "WAIT_USER"}
                return (
                    "❌ Login failed. Please check your credentials and try again.\n\n"
                    "Please enter your **GTMS username**:\n"
                    + _encode_state(new_state)
                )
            # Store token in state (hidden from user)
            new_state = {
                "step": "WAIT_SP",
                "username": username,
                "auth_token": client.auth_token
            }
            return (
                "✅ Login successful!\n\n"
                "Please enter a **Solution Package search term** "
                "(e.g. `MR217`, `SP5`) or leave blank to list all:\n"
                + _encode_state(new_state)
            )

        # ── WAIT_SP: search SP list ───────────────────────────────────────
        if step == "WAIT_SP":
            client = self._make_client(state)
            search_term = user_input
            data = client.search_solution_packages(search_term)
            if not data or not data.get("content"):
                new_state = {**state, "step": "WAIT_SP"}
                return (
                    f"⚠️ No solution packages found for `{search_term}`.\n\n"
                    "Please try a different search term:\n"
                    + _encode_state(new_state)
                )
            content = data["content"]
            total = data.get("totalElements", len(content))
            sp_list_json = json.dumps(content, ensure_ascii=False)
            new_state = {
                **state,
                "step": "WAIT_SP_SEL",
                "sp_list": sp_list_json,
                "search_term": search_term
            }
            return (
                f"Found **{total}** solution package(s):\n\n"
                + _sp_list_text(content)
                + "\n\nPlease enter the **number** of the SP you want:\n"
                + _encode_state(new_state)
            )

        # ── WAIT_SP_SEL: user picks SP → fetch TC list ────────────────────
        if step == "WAIT_SP_SEL":
            sp_list = json.loads(state.get("sp_list", "[]"))
            try:
                idx = int(user_input.strip()) - 1
                if not (0 <= idx < len(sp_list)):
                    raise ValueError
            except ValueError:
                new_state = {**state}
                return (
                    f"⚠️ Invalid selection. Please enter a number between 1 and {len(sp_list)}:\n"
                    + _encode_state(new_state)
                )
            sp = sp_list[idx]
            sp_id = sp.get("id")
            sp_name = sp.get("name") or sp.get("attributes", {}).get("itemName", sp_id)

            client = self._make_client(state)
            tc_list = client.fetch_sp_test_case_list(sp_id)
            if not tc_list:
                new_state = {**state, "step": "WAIT_SP_SEL"}
                return (
                    f"⚠️ Could not retrieve test cases for **{sp_name}**. Please try again or pick another SP:\n"
                    + _encode_state(new_state)
                )
            tc_list_json = json.dumps(tc_list, ensure_ascii=False)
            new_state = {
                **state,
                "step": "WAIT_TC_SEL",
                "sp_id": sp_id,
                "sp_name": sp_name,
                "tc_list": tc_list_json
            }
            return (
                f"✅ Selected: **{sp_name}**\n\n"
                f"Found **{len(tc_list)}** test case(s):\n\n"
                + _tc_list_text(tc_list)
                + "\n\nEnter test case numbers to fetch (e.g. `1,3,5`), or `all` to fetch all, or `skip` to finish:\n"
                + _encode_state(new_state)
            )

        # ── WAIT_TC_SEL: fetch selected test case details ─────────────────
        if step == "WAIT_TC_SEL":
            tc_list = json.loads(state.get("tc_list", "[]"))
            choice = user_input.strip().lower()

            if choice == "skip":
                new_state = {"step": "INIT"}
                return "Skipped. Type anything to start a new GTMS query.\n" + _encode_state(new_state)

            if choice == "all":
                selected = list(range(len(tc_list)))
            else:
                try:
                    selected = [int(p.strip()) - 1 for p in choice.split(",")]
                    if any(not (0 <= i < len(tc_list)) for i in selected):
                        raise ValueError
                except ValueError:
                    new_state = {**state}
                    return (
                        f"⚠️ Invalid input. Enter numbers like `1,3,5`, `all`, or `skip`:\n"
                        + _encode_state(new_state)
                    )

            client = self._make_client(state)
            details = []
            failed = []
            for i in selected:
                tc = tc_list[i]
                tc_id = tc.get("id")
                detail = client.fetch_test_case_detail(tc_id)
                if detail:
                    details.append(detail)
                else:
                    failed.append(i + 1)

            sp_name = state.get("sp_name", "")
            result_text = _format_tc_details(details, client)
            warning = f"\n\n⚠️ Failed to fetch test cases: {failed}" if failed else ""

            new_state = {"step": "INIT"}
            return (
                f"## Test Case Details — {sp_name}\n\n"
                + result_text
                + warning
                + "\n\n---\nType anything to start a new GTMS query.\n"
                + _encode_state(new_state)
            )

        # ── Fallback: restart ─────────────────────────────────────────────
        new_state = {"step": "WAIT_USER"}
        return (
            "👋 Welcome to the **GTMS Test Results Agent**!\n\n"
            "I'll guide you through fetching test data step by step.\n\n"
            "Please enter your **GTMS username**:\n"
            + _encode_state(new_state)
        )

    @staticmethod
    def _make_client(state: Dict):
        from solu_agent.agent_gtms.gtms_client import GTMSClient
        client = GTMSClient(verify_ssl=False)
        client.auth_token = state.get("auth_token")
        return client
