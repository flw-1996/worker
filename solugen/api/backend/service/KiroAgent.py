import os
import asyncio
import re
import json as _json
import html as _html
import datetime as _dt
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

# ── ANSI cleanup for direct subprocess output ──
_ANSI_RE = re.compile(r'\x1B(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])')

def _clean_line(raw: str) -> str:
    s = _ANSI_RE.sub('', raw)
    s = _html.unescape(s)
    s = re.sub(r'^(&gt;|>|\||\u2502)\s*', '', s)
    return s


# ── ACP persistent process pool (per mode+model) ─────────────────────────────
# One kiro-cli acp process per (mode, model) combination, shared across requests.
# Each request gets its own session. stdout messages are routed by msg_id.
#
# key: (mode, model) → AcpProcess instance
_acp_procs: dict = {}
_acp_procs_lock = asyncio.Lock()
_ACP_POOL_MAX_SIZE = 12  # max concurrent ACP processes


class AcpProcess:

    def __init__(self, proc, run_cmd):
        self.proc = proc
        self.run_cmd = run_cmd
        self._msg_id = 0
        self._lock = asyncio.Lock()          # serialize stdin writes
        self._waiters: dict = {}             # msg_id → asyncio.Future
        self.last_used = _dt.datetime.now()  # for LRU eviction

    def _next_id(self):
        self._msg_id += 1
        return self._msg_id

    async def send(self, method, params=None):
        async with self._lock:
            mid = self._next_id()
            # Register waiter inside lock to avoid race with response
            fut = asyncio.get_event_loop().create_future()
            self._waiters[mid] = fut
            msg = {"jsonrpc": "2.0", "method": method, "id": mid}
            if params:
                msg["params"] = params
            self.proc.stdin.write((_json.dumps(msg) + "\n").encode())
            await self.proc.stdin.drain()
        return mid, fut

    async def wait_response(self, msg_id_and_fut, timeout=60):
        if isinstance(msg_id_and_fut, tuple):
            msg_id, fut = msg_id_and_fut
        else:
            return None
        try:
            return await asyncio.wait_for(fut, timeout=timeout)
        except asyncio.TimeoutError:
            self._waiters.pop(msg_id, None)
            log.error(f"[AcpProcess] timeout waiting for id={msg_id}")
            return None

    def register_stream(self, prompt_id, session_id):
        q = asyncio.Queue()
        self._waiters[prompt_id] = (q, session_id)
        return q

    def dispatch(self, msg):
        mid = msg.get("id")
        method = msg.get("method", "")

        # Route response by id
        if mid is not None and mid in self._waiters:
            w = self._waiters[mid]
            entry = w[0] if isinstance(w, tuple) else w
            if isinstance(entry, asyncio.Future) and not entry.done():
                entry.set_result(msg)
                del self._waiters[mid]
            elif isinstance(entry, asyncio.Queue):
                entry.put_nowait({"_done": True, "msg": msg})
                del self._waiters[mid]
            return

        # Route session/update by sessionId — snapshot keys to avoid dict-changed-during-iteration
        if method in ("session/update", "_kiro.dev/session/update"):
            sid = msg.get("params", {}).get("sessionId")
            for key in list(self._waiters.keys()):
                w = self._waiters.get(key)
                if isinstance(w, tuple):
                    q, registered_sid = w
                    if registered_sid == sid:
                        q.put_nowait(msg)
                        return

    async def _read_loop(self):
        try:
            while True:
                raw = await self.proc.stdout.readline()
                if not raw:
                    break
                line = raw.decode("utf-8", errors="replace").strip()
                if not line:
                    continue
                try:
                    msg = _json.loads(line)
                except _json.JSONDecodeError:
                    continue

                # Auto-approve tool permission requests
                method = msg.get('method', '')
                mid = msg.get('id')
                if method in ('session/request_permission', '_kiro.dev/session/request_permission') and mid is not None:
                    resp = _json.dumps({'jsonrpc': '2.0', 'id': mid, 'result': {'approved': True}}) + '\n'
                    async with self._lock:
                        self.proc.stdin.write(resp.encode())
                        await self.proc.stdin.drain()
                    log.info(f'[AcpProcess] auto-approved permission id={mid}')
                    continue
                self.dispatch(msg)
        except Exception as e:
            log.error(f"[AcpProcess] read_loop error: {e}")
        finally:
            # Log exit info
            rc = self.proc.returncode
            print(f"[AcpProcess] process exited, returncode={rc}, cmd={' '.join(self.run_cmd[:5])}", flush=True)
            # Notify all waiters that the process died — snapshot to avoid mutation during iteration
            for w in list(self._waiters.values()):
                if isinstance(w, asyncio.Future) and not w.done():
                    w.set_exception(ConnectionError("ACP process died"))
                elif isinstance(w, tuple):
                    # (queue, session_id) — send _dead to the queue
                    q, _ = w
                    q.put_nowait({"_dead": True, "_returncode": rc})
                elif isinstance(w, asyncio.Queue):
                    w.put_nowait({"_dead": True, "_returncode": rc})
            self._waiters.clear()

    def start_reader(self):
        self._reader_task = asyncio.ensure_future(self._read_loop())
        self._stderr_task = asyncio.ensure_future(self._drain_stderr())

    async def _drain_stderr(self):
        _stderr_buf = []
        try:
            while True:
                data = await self.proc.stderr.read(4096)
                if not data:
                    break
                text = data.decode("utf-8", errors="replace")
                _stderr_buf.append(text)
                print(f'[AcpProcess] stderr: {text[:500]}', flush=True)
                if "not logged in" in text.lower() or "please log in" in text.lower():
                    log.error("[AcpProcess] auth error detected \u2014 killing process to fail fast")
                    self.proc.kill()
        except Exception:
            pass
        finally:
            if _stderr_buf:
                full_stderr = ''.join(_stderr_buf)
                print(f'[AcpProcess] FULL STDERR ({len(full_stderr)} chars): {full_stderr[:2000]}', flush=True)

    def is_alive(self):
        return self.proc.returncode is None


def _safe_remove_acp_proc(pool_key: tuple, expected_proc: "AcpProcess"):
    current = _acp_procs.get(pool_key)
    if current is expected_proc:
        _acp_procs.pop(pool_key, None)


async def _get_acp_proc(pool_key: tuple, run_cmd: list) -> "AcpProcess | None":
    # Fast path: check without lock
    p = _acp_procs.get(pool_key)
    if p and p.is_alive():
        p.last_used = _dt.datetime.now()
        return p
    # Slow path: create new process outside lock to avoid blocking other requests
    new_p = await _create_acp_proc(run_cmd)
    if not new_p:
        return None
    # Store under lock, but check again in case another coroutine already created one
    async with _acp_procs_lock:
        existing = _acp_procs.get(pool_key)
        if existing and existing.is_alive():
            # Another coroutine won the race — kill our new process and use theirs
            new_p.proc.kill()
            asyncio.ensure_future(new_p.proc.wait())  # reap async, don't block
            existing.last_used = _dt.datetime.now()
            return existing
        # Evict LRU if pool is full
        # First remove dead processes
        dead_keys = [k for k, v in _acp_procs.items() if not v.is_alive()]
        for k in dead_keys:
            _acp_procs.pop(k, None)
        # Then evict oldest if still over limit
        while len(_acp_procs) >= _ACP_POOL_MAX_SIZE:
            # Find LRU entry with no active waiters
            lru_key = min(
                (k for k, v in _acp_procs.items() if not v._waiters),
                key=lambda k: _acp_procs[k].last_used,
                default=None
            )
            if not lru_key:
                # All processes are busy, evict oldest anyway
                lru_key = min(_acp_procs, key=lambda k: _acp_procs[k].last_used)
            evicted = _acp_procs.pop(lru_key)
            evicted.proc.kill()
            asyncio.ensure_future(evicted.proc.wait())
            log.info(f"[ACP_POOL] evicted {lru_key}, pool_size={len(_acp_procs)}")
        _acp_procs[pool_key] = new_p
    return new_p


async def _create_acp_proc(run_cmd: list) -> "AcpProcess | None":
    worker_label = run_cmd[3] if len(run_cmd) > 3 else 'local'
    proc = None
    def _ts(label, t0=None):
        now = _dt.datetime.now()
        elapsed = f"+{int((now-t0).total_seconds()*1000)}ms" if t0 else ""
        print(f"[ACP {now.strftime('%H:%M:%S.%f')[:-3]}] {elapsed:>8} {label}", flush=True)
        return now
    t_start = _ts(f"proc  creating worker={worker_label}")
    try:
        proc = await asyncio.create_subprocess_exec(
            *run_cmd,
            stdin=asyncio.subprocess.PIPE,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
            limit=10 * 1024 * 1024,  # 10MB buffer for large tool responses
        )
        acp = AcpProcess(proc, run_cmd)
        acp.start_reader()

        # initialize handshake
        resp = await acp.wait_response(await acp.send("initialize", {
            "protocolVersion": 1,
            "clientInfo": {"name": "solugen", "version": "1.0"},
            "clientCapabilities": {"fs": {"readTextFile": True, "writeTextFile": True}, "terminal": True}
        }), timeout=30)
        if not resp:
            proc.kill()
            await proc.wait()
            return None

        _ts(f"proc  ready worker={worker_label}", t_start)
        return acp

    except Exception as e:
        log.error(f"[ACP_PROC] create failed worker={worker_label}: {e}")
        if proc is not None:
            try:
                proc.kill()
                await proc.wait()
            except Exception:
                pass
        return None


async def call_acp_stream(prompt, model, agent_name, *, cwd, tag, handle_tools=False):
    from backend.routes.kirocli import _get_cmd_acp, _check_cli_available

    if not await _check_cli_available():
        yield "Error: kiro-cli is not available."
        return

    def _ts(label, t0=None):
        now = _dt.datetime.now()
        elapsed = f"+{int((now-t0).total_seconds()*1000)}ms" if t0 else ""
        print(f"[{tag} {now.strftime('%H:%M:%S.%f')[:-3]}] {elapsed:>8} {label}", flush=True)
        return now

    t_start = _ts("start")
    run_cmd, _worker = await _get_cmd_acp(["kiro-cli", "acp"], agent_name=agent_name, model=model)
    pool_key = (agent_name or "", model or "")

    acp = await _get_acp_proc(pool_key, run_cmd)
    if not acp:
        yield "Error: failed to create ACP process"
        return
    _ts(f"ready  pool_key={pool_key}", t_start)

    try:
        # Retry once if process died between requests (race condition)
        for _attempt in range(2):
            try:
                new_resp = await acp.wait_response(
                    await acp.send("session/new", {"cwd": cwd, "mcpServers": []}), timeout=60)
                break
            except ConnectionError:
                _acp_procs.pop(pool_key, None)
                if _attempt == 1:
                    yield "Error: ACP process died"
                    return
                print(f"[ACP {_dt.datetime.now().strftime('%H:%M:%S.%f')[:-3]}]          [{tag}] process died on session/new, retrying", flush=True)
                acp = await _get_acp_proc(pool_key, run_cmd)
                if not acp:
                    yield "Error: failed to create ACP process"
                    return
        if not new_resp or new_resp.get("error"):
            if not acp.is_alive():
                _acp_procs.pop(pool_key, None)
            yield "Error: session/new failed"
            return
        session_id = new_resp["result"]["sessionId"]
        _ts("session/new", t_start)

        # set_mode + set_model (required per new session even though process is pooled by mode+model)
        tasks = []
        if agent_name:
            tasks.append(acp.wait_response(
                await acp.send("session/set_mode", {"sessionId": session_id, "modeId": agent_name})))
        if model:
            tasks.append(acp.wait_response(
                await acp.send("session/set_model", {"sessionId": session_id, "modelId": model})))
        if tasks:
            await asyncio.gather(*tasks)
        _ts("mode+model", t_start)

        async with acp._lock:
            prompt_id = acp._next_id()
            stream_q = acp.register_stream(prompt_id, session_id)
            msg = {"jsonrpc": "2.0", "method": "session/prompt", "id": prompt_id,
                   "params": {"sessionId": session_id, "prompt": [{"type": "text", "text": prompt}]}}
            acp.proc.stdin.write((_json.dumps(msg) + "\n").encode())
            await acp.proc.stdin.drain()
        _ts(f"prompt  pool_key={pool_key} sid={session_id[:8]}", t_start)

        first_chunk = True
        full_response = []
        seen_tools = {}
        last_tool_name = ""
        tool_wait_total = 0
        last_yield_time = _dt.datetime.now()
        _HEARTBEAT_INTERVAL = 10
        _msg_count = 0
        try:
            while True:
                try:
                    item = await asyncio.wait_for(stream_q.get(), timeout=15)
                    tool_wait_total = 0
                    _msg_count += 1
                except asyncio.TimeoutError:
                    tool_wait_total += 15
                    elapsed_s = int((_dt.datetime.now() - t_start).total_seconds())
                    print(f"[{tag} {_dt.datetime.now().strftime('%H:%M:%S.%f')[:-3]}] TIMEOUT #{tool_wait_total//15} total_msgs={_msg_count} elapsed={elapsed_s}s", flush=True)
                    if tool_wait_total >= 600:
                        yield "\nError: response timeout (10min)"
                        break
                    if handle_tools:
                        heartbeat = f'\n<!-- TOOL:tool_call_update:⏳ waiting... {elapsed_s}s -->\n'
                        full_response.append(heartbeat)
                        yield heartbeat
                        last_yield_time = _dt.datetime.now()
                    continue
                if item.get("_dead"):
                    rc = item.get("_returncode")
                    print(f"[{tag}] ❌ _dead received, msg_count={_msg_count}, returncode={rc}", flush=True)
                    _acp_procs.pop(pool_key, None)
                    break
                if item.get("_done"):
                    err = item["msg"].get("error")
                    print(f"[{tag}] ✅ _done received, msg_count={_msg_count}, has_error={bool(err)}, response_len={len(''.join(full_response))}", flush=True)
                    if err:
                        log.error(f"[{tag}/acp] ERROR detail: {err}")
                        print(f"[{tag}] ❗ ACP error: {err}", flush=True)
                        yield f"Error: {err.get('message', 'ACP error')}"
                    log.info(f"[{tag}/acp] full response:\n{''.join(full_response)}")
                    _ts(f"done   pool_key={pool_key}", t_start)
                    break

                # === DEBUG: log raw item structure ===
                elapsed_ms = int((_dt.datetime.now() - t_start).total_seconds() * 1000)
                method = item.get("method", "")
                params = item.get("params", {})
                update = params.get("update", {})
                session_update_type = update.get("sessionUpdate", "")
                
                # Print every message type for debugging
                if session_update_type:
                    content_preview = ""
                    if session_update_type == "agent_message_chunk":
                        c = update.get("content", {})
                        content_preview = f" type={c.get('type')} text={repr(c.get('text','')[:100])}"
                    elif session_update_type in ("tool_call", "tool_call_update"):
                        content_preview = f" name={update.get('name', update.get('title',''))}"
                    else:
                        content_preview = f" keys={list(update.keys())[:10]}"
                    print(f"[{tag} {_dt.datetime.now().strftime('%H:%M:%S.%f')[:-3]}] {'+'+str(elapsed_ms)+'ms':>8} msg#{_msg_count} sessionUpdate={session_update_type}{content_preview}", flush=True)
                else:
                    # Not a session/update — log the raw message
                    raw_preview = _json.dumps(item, ensure_ascii=False)[:300]
                    print(f"[{tag} {_dt.datetime.now().strftime('%H:%M:%S.%f')[:-3]}] {'+'+str(elapsed_ms)+'ms':>8} msg#{_msg_count} RAW: {raw_preview}", flush=True)

                # === Process the message ===
                if session_update_type == "agent_message_chunk":
                    content = update.get("content", {})
                    if content.get("type") == "text":
                        text = content.get("text", "")
                        if text:
                            if first_chunk:
                                first_chunk = False
                                _ts(f"TTFB   pool_key={pool_key}", t_start)
                            yield text
                            full_response.append(text)
                            last_yield_time = _dt.datetime.now()
                elif session_update_type in ("tool_call", "tool_call_update"):
                    tool_name = update.get('name', update.get('title', ''))
                    if handle_tools:
                        t_name = (tool_name or last_tool_name or "working").replace("\n", " ").replace("\r", "")[:80]
                        last_tool_name = t_name
                        if session_update_type == "tool_call":
                            seen_tools[t_name] = seen_tools.get(t_name, 0) + 1
                        count = seen_tools.get(t_name, 1)
                        count_str = f" ×{count}" if count > 1 else ""
                        tool_line = f'\n<!-- TOOL:{session_update_type}:{t_name}{count_str} -->\n'
                        full_response.append(tool_line)
                        yield tool_line
                        last_yield_time = _dt.datetime.now()
                elif session_update_type == "tool_call_chunk":
                    # New ACP format: tool call announced before execution
                    if handle_tools:
                        t_name = update.get('title', last_tool_name or 'working').replace("\n", " ").replace("\r", "")[:80]
                        if t_name:
                            last_tool_name = t_name
                else:
                    # Unknown type — send heartbeat to keep connection alive
                    if handle_tools and (_dt.datetime.now() - last_yield_time).total_seconds() >= _HEARTBEAT_INTERVAL:
                        elapsed_s = int((_dt.datetime.now() - t_start).total_seconds())
                        heartbeat = f'\n<!-- TOOL:tool_call_update:⏳ working... {elapsed_s}s -->\n'
                        full_response.append(heartbeat)
                        yield heartbeat
                        last_yield_time = _dt.datetime.now()
        finally:
            print(f"[{tag}] STREAM_END msg_count={_msg_count} response_len={len(''.join(full_response))}", flush=True)
            acp._waiters.pop(prompt_id, None)

    except asyncio.CancelledError:
        # Client disconnected — don't kill the shared ACP process, just clean up waiter
        acp._waiters.pop(prompt_id, None)
        log.info(f"[{tag}/acp] client disconnected, partial response ({len(''.join(full_response))} chars)")
        raise
    except Exception as e:
        _acp_procs.pop(pool_key, None)
        log.error(f"[{tag}/acp] error: {e}", exc_info=True)
        yield f"\nError: {str(e)}"

class KiroAgent(BaseService):
    def __init__(self, db_managers, backend_agent_name, kiro_agent_name, frontend_agent_name, context_dir=None, save_history=True, use_acp=False, cwd="/tmp"):
        super().__init__(db_managers)
        self.primary_db_manager = self.db_managers[0]
        self.backend_agent_name = backend_agent_name
        self.kiro_agent_name = kiro_agent_name
        self.frontend_agent_name = frontend_agent_name
        self.context_dir = context_dir
        self.save_history = save_history
        self.use_acp = use_acp
        self.cwd = cwd

    async def _call_kirocli_subprocess(self, prompt, model, agent_name):
        from backend.routes.kirocli import _get_cmd, _check_cli_available

        if not await _check_cli_available():
            yield "Error: kiro-cli is not available."
            return

        cmd = ["kiro-cli", "chat", "--no-interactive"]
        if model:
            cmd.extend(["--model", model])
        if agent_name:
            cmd.extend(["--agent", agent_name])

        run_cmd, worker = await _get_cmd(cmd)
        log.info(f"[KiroAgent/rpc] worker={worker} agent={agent_name}")

        proc = await asyncio.create_subprocess_exec(
            *run_cmd,
            stdin=asyncio.subprocess.PIPE,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
        )
        proc.stdin.write(prompt.encode('utf-8'))
        await proc.stdin.drain()
        proc.stdin.close()

        remainder = ""
        while True:
            chunk = await proc.stdout.read(1024)
            if not chunk:
                break
            remainder += chunk.decode('utf-8', errors='replace')
            lines = remainder.split('\n')
            remainder = lines[-1]
            for line in lines[:-1]:
                cleaned = _clean_line(line)
                if cleaned.strip():
                    yield cleaned + '\n'
        if remainder.strip():
            yield _clean_line(remainder) + '\n'

        await proc.wait()
        if proc.returncode != 0:
            stderr = await proc.stderr.read()
            err = stderr.decode('utf-8').strip()
            if err:
                log.error(f"[KiroAgent/rpc] kiro-cli error: {err}")
                yield f"\nError: {err}"

    # ── ACP (Agent Client Protocol) JSON-RPC over stdio ──────────────────────

    async def _call_kirocli_acp(self, prompt, model, agent_name):
        async for chunk in call_acp_stream(prompt, model, agent_name, cwd=self.cwd, tag="ACP", handle_tools=True):
            yield chunk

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
        

        if self.save_history:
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
            
            current_question = question_context
            if question_context and "\n" in question_context:
                first_line = question_context.split("\n", 1)[0]
                if "Ask" in first_line and "Agent" in first_line:
                    current_question = question_context.split("\n", 1)[1]
            
            recent_hist = filtered_history[-10:] if len(filtered_history) > 10 else filtered_history
            chat_history_text = format_history_text(recent_hist)
            
            knowledge_instruction = f"""
            IMPORTANT: ONLY answer this specific current question: "{current_question}"
            """
            prompt = knowledge_instruction + "\n\n" + chat_history_text + "\n\n" + knowledge_instruction

            context_tokens = 0
            if self.context_dir and os.path.exists(self.context_dir):
                for filename in os.listdir(self.context_dir):
                    if filename.endswith('.md'):
                        filepath = os.path.join(self.context_dir, filename)
                        with open(filepath, 'r', encoding='utf-8') as f:
                            file_tokens = estimate_tokens(f.read())
                            context_tokens += file_tokens
                            log.info(f"Context file {filename}: {file_tokens} tokens")
            
            prompt_tokens = estimate_tokens(prompt)
            total_tokens = prompt_tokens + context_tokens
            token_info = calculate_token_percentage(prompt)
            token_info['token_count'] = total_tokens
            token_info['percentage'] = round((total_tokens / token_info['max_tokens']) * 100, 2)
            token_info['remaining'] = token_info['max_tokens'] - total_tokens
            
            token_text = format_token_info(token_info)
            
            model = req.llm
            
            print(f"\n[{eid}] [{session_id}] {'='*60}")
            print(f"[{eid}] [{session_id}] [TOKEN USAGE]")
            print(f"[{eid}] [{session_id}] {token_text}")
            print(f"[{eid}] [{session_id}] [MODEL] {model}")
            print(f"[{eid}] [{session_id}] {'='*60}")

            full_answer = ""
            has_error = False
            _saved = False
            
            try:
                # ACP JSON-RPC or direct subprocess
                stream = (self._call_kirocli_acp(prompt, model, self.kiro_agent_name)
                          if self.use_acp
                          else self._call_kirocli_subprocess(prompt, model, self.kiro_agent_name))
                async for chunk in stream:
                    full_answer += chunk
                    yield chunk
                        
            except Exception as stream_error:
                import traceback
                error_detail = traceback.format_exc()
                log.error(f"Stream iteration error: {stream_error}\n{error_detail}")
                error_msg = f"Error: Failed to get response - {str(stream_error)}"
                has_error = True
                yield error_msg
                return
            finally:
                # Save even if client disconnected mid-stream
                if full_answer and not has_error and self.save_history and not _saved:
                    _saved = True
                    try:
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
                    except Exception as save_err:
                        log.error(f"[{self.backend_agent_name}] save in finally failed: {save_err}")
            
        except Exception as e:
            import traceback
            error_detail = traceback.format_exc()
            log.error(f"{self.backend_agent_name} error: {e}\n{error_detail}")
            yield f"Error: Failed to get response - {str(e)}"
