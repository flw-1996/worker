"""
AgentGtms — synchronous run() interface compatible with cli_entry / lang_entry.
Session state is stored server-side in _SESSION_STORE keyed by session_key,
derived from the first human message in chat_history. No state is embedded
in the answer text shown to the user.
"""

import json
import re
from typing import List, Dict, Optional

from agent_gtms.gtms_client import GTMSClient

# Server-side session store: session_key -> state dict
_SESSION_STORE: Dict[str, Dict] = {}


def _session_key(chat_history: List[Dict], question: str) -> str:
    """Derive a stable session key from the first human message."""
    for item in chat_history:
        # native format: {"type": "human", "human": "..."}
        first_q = item.get("human") or item.get("question") or ""
        # PromptFlow format: {"inputs": {"question": "..."}, "outputs": {...}}
        if not first_q and isinstance(item.get("inputs"), dict):
            first_q = item["inputs"].get("question", "")
        if first_q:
            first_q = first_q.strip()
            if "\n" in first_q:
                first_q = first_q.split("\n", 1)[-1].strip()
            return first_q[:120]
    q = question.strip()
    if "\n" in q:
        q = q.split("\n", 1)[-1].strip()
    return q[:120]


def _get_state(key: str) -> Dict:
    return _SESSION_STORE.get(key, {"step": "INIT"})


def _set_state(key: str, state: Dict):
    _SESSION_STORE[key] = state


def _clear_state(key: str):
    _SESSION_STORE.pop(key, None)


def _sp_list_text(content: List[Dict]) -> str:
    lines = []
    for idx, sp in enumerate(content, 1):
        sp_id = sp.get("id", "N/A")
        sp_name = sp.get("name") or sp.get("attributes", {}).get("itemName", "N/A")
        lines.append(f"  {idx}. {sp_name}  ({sp_id})")
    return "\n".join(lines)


def _tc_list_text(tc_list: List[Dict]) -> str:
    lines = []
    for idx, tc in enumerate(tc_list, 1):
        attrs = tc.get("attributes", {})
        name = attrs.get("testCaseName") or tc.get("name", "N/A")
        lines.append(f"  {idx}. {name}")
    return "\n".join(lines)


def _format_tc_details(tc_details: List[Dict]) -> str:
    if not tc_details:
        return "No test case details retrieved."
    lines = []
    for tc in tc_details:
        name = tc.get("name", "N/A")
        fields = tc.get("fields", [])
        instruction = GTMSClient.get_field(fields, "Test Instruction")
        lines.append(f"### {name}")
        if instruction:
            lines.append(GTMSClient.clean_html(instruction))
        lines.append("")
    return "\n".join(lines)


def _make_client(state: Dict) -> GTMSClient:
    client = GTMSClient(verify_ssl=False)
    client.auth_token = state.get("auth_token")
    return client


def _handle_step(key: str, step: str, state: Dict, user_input: str) -> str:

    # ── WAIT_USER ─────────────────────────────────────────────────────────
    if step == "WAIT_USER":
        new_state = {"step": "WAIT_PASS", "username": user_input,
                     "pending_search": state.get("pending_search", "")}
        _set_state(key, new_state)
        return "Please enter your **GTMS password**:"

    # ── WAIT_PASS: login ──────────────────────────────────────────────────
    if step == "WAIT_PASS":
        username = state.get("username", "")
        client = GTMSClient(verify_ssl=False)
        ok = client.login(username, user_input)
        if not ok:
            new_state = {"step": "WAIT_USER", "pending_search": state.get("pending_search", "")}
            _set_state(key, new_state)
            return (
                "❌ Login failed. Please check your credentials.\n\n"
                "Please enter your **GTMS username**:"
            )
        new_state = {
            "step": "WAIT_SP",
            "username": username,
            "auth_token": client.auth_token,
            "pending_search": state.get("pending_search", "")
        }
        _set_state(key, new_state)
        pending = new_state["pending_search"]
        if pending:
            return _handle_step(key, "WAIT_SP", new_state, pending)
        return (
            "✅ Login successful!\n\n"
            "Please enter a **Solution Package search term** "
            "(e.g. `MR217`, `5825`) or leave blank to list all:"
        )

    # ── WAIT_SP: search SP list ───────────────────────────────────────────
    if step == "WAIT_SP":
        client = _make_client(state)
        data = client.search_solution_packages(user_input)
        if not data or not data.get("content"):
            _set_state(key, {**state, "step": "WAIT_SP"})
            return (
                f"⚠️ No solution packages found for `{user_input}`.\n\n"
                "Please try a different search term:"
            )
        content = data["content"]
        total = data.get("totalElements", len(content))
        new_state = {
            **state,
            "step": "WAIT_SP_SEL",
            "sp_list": json.dumps(content, ensure_ascii=False),
        }
        _set_state(key, new_state)
        return (
            f"Found **{total}** solution package(s):\n\n"
            + _sp_list_text(content)
            + "\n\nPlease enter the **number** of the SP you want:"
        )

    # ── WAIT_SP_SEL: user picks SP → fetch TC list ────────────────────────
    if step == "WAIT_SP_SEL":
        sp_list = json.loads(state.get("sp_list", "[]"))
        try:
            idx = int(user_input.strip()) - 1
            if not (0 <= idx < len(sp_list)):
                raise ValueError
        except ValueError:
            _set_state(key, state)
            return f"⚠️ Invalid selection. Please enter a number between 1 and {len(sp_list)}:"

        sp = sp_list[idx]
        sp_id = sp.get("id")
        sp_name = sp.get("name") or sp.get("attributes", {}).get("itemName", sp_id)

        client = _make_client(state)
        tc_list = client.fetch_sp_test_case_list(sp_id)
        if not tc_list:
            _set_state(key, {**state, "step": "WAIT_SP_SEL"})
            return (
                f"⚠️ Could not retrieve test cases for **{sp_name}**. "
                "Please try again or pick another SP:"
            )
        new_state = {
            **state,
            "step": "WAIT_TC_SEL",
            "sp_id": sp_id,
            "sp_name": sp_name,
            "tc_list": json.dumps(tc_list, ensure_ascii=False),
        }
        _set_state(key, new_state)
        return (
            f"✅ Selected: **{sp_name}**\n\n"
            f"Found **{len(tc_list)}** test case(s):\n\n"
            + _tc_list_text(tc_list)
            + "\n\nEnter test case numbers (e.g. `1,3,5`), `all`, or `skip`:"
        )

    # ── WAIT_TC_SEL: fetch selected test case details ─────────────────────
    if step == "WAIT_TC_SEL":
        tc_list = json.loads(state.get("tc_list", "[]"))
        choice = user_input.strip().lower()

        if choice == "skip":
            _clear_state(key)
            return "Skipped. Type anything to start a new GTMS query."

        if choice == "all":
            selected = list(range(len(tc_list)))
        else:
            try:
                selected = [int(p.strip()) - 1 for p in choice.split(",")]
                if any(not (0 <= i < len(tc_list)) for i in selected):
                    raise ValueError
            except ValueError:
                _set_state(key, state)
                return "⚠️ Invalid input. Enter numbers like `1,3,5`, `all`, or `skip`:"

        client = _make_client(state)
        details, failed = [], []
        for i in selected:
            tc = tc_list[i]
            detail = client.fetch_test_case_detail(tc.get("id"))
            if detail:
                details.append(detail)
            else:
                failed.append(i + 1)

        sp_name = state.get("sp_name", "")
        warning = f"\n\n⚠️ Failed to fetch test cases: {failed}" if failed else ""
        _clear_state(key)
        return (
            f"## Test Case Details — {sp_name}\n\n"
            + _format_tc_details(details)
            + warning
            + "\n\n---\nType anything to start a new GTMS query."
        )

    # ── Fallback ──────────────────────────────────────────────────────────
    _set_state(key, {"step": "WAIT_USER"})
    return (
        "👋 Welcome to the **GTMS Test Results Agent**!\n\n"
        "Please enter your **GTMS username**:"
    )


class AgentGtms:
    """Synchronous GTMS agent — state stored server-side, no markers in answer text."""

    def run(self, question: str, llm: str = None,
            chat_history: List[Dict] = None, mkr_mode: str = None) -> Dict:

        history = chat_history or []
        key = _session_key(history, question)
        # New conversation (empty history) always starts fresh
        if not history:
            _clear_state(key)
        state = _get_state(key)
        step = state.get("step", "INIT")
        # Strip frontend-injected prefix like "✨ Ask @mkr · HH:MM:SS\n"
        user_input = question.strip()
        if "\n" in user_input:
            user_input = user_input.split("\n", 1)[-1].strip()

        if step == "INIT":
            m = re.search(
                r'(?:find|search|get|fetch)\s+(?:solution\s+package\s+)?([A-Za-z0-9_\-]+)',
                user_input, re.IGNORECASE
            )
            pending = m.group(1) if m else ""
            _set_state(key, {"step": "WAIT_USER", "pending_search": pending})
            answer = (
                "👋 Welcome to the **GTMS Test Results Agent**!\n\n"
                "Please enter your **GTMS username**:"
            )
        else:
            answer = _handle_step(key, step, state, user_input)

        return {"answer": answer}
