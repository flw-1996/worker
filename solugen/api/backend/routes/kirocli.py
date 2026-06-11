import subprocess
import asyncio
import os
from fastapi import APIRouter, HTTPException, WebSocket, WebSocketDisconnect
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from typing import Optional
import time
from backend.entity.base.Log import log
from backend.service.SearchService import _add_session, _save_chat_history, _update_session_title
from backend.common.db_util import DatabaseManager
from backend.settings import sg_mysql_settings

router = APIRouter(tags=["kirocli"])

# Cache CLI availability check (expires after 60 seconds)
_cli_check_cache = {"available": None, "timestamp": 0}
_CLI_CACHE_TTL = 60
_cli_check_lock = asyncio.Lock()

_kiro_semaphore = asyncio.Semaphore(3)


async def _get_cmd_acp(cmd_args, agent_name=None, model=None):
    return cmd_args, "local"

async def _get_cmd(cmd_args):
    return cmd_args, "local"


class QChatRequest(BaseModel):
    message: str
    model: Optional[str] = "Auto"  # claude-sonnet-4.5, claude-sonnet-4, claude-haiku-4.5
    agent: Optional[str] = None
    timeout: Optional[int] = 180
    stream: Optional[bool] = False

class QChatResponse(BaseModel):
    response: str

@router.post("/kirocli/chat")
async def kirocli_chat(request: QChatRequest):
    if request.stream:
        return StreamingResponse(kirocli_chat_stream(request), media_type="text/plain")
    
    try:
        timeout = request.timeout
        cmd = ["kiro-cli", "chat", "--no-interactive"]
        if request.model:
            cmd.extend(["--model", request.model])
        if request.agent:
            cmd.extend(["--agent", request.agent])
        
        run_cmd, worker = await _get_cmd(cmd)
        log.info(f"[kirocli/chat] worker={worker}")
        
        process = await asyncio.create_subprocess_exec(
            *run_cmd,
            stdin=asyncio.subprocess.PIPE,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE
        )
        
        process.stdin.write(request.message.encode('utf-8'))
        await process.stdin.drain()
        process.stdin.close()
        
        try:
            stdout, stderr = await asyncio.wait_for(
                process.communicate(),
                timeout=timeout
            )
            result_stdout = stdout.decode('utf-8').strip()
            result_stderr = stderr.decode('utf-8').strip()
        except asyncio.TimeoutError:
            process.kill()
            await process.wait()
            raise HTTPException(status_code=504, detail=f"Request timeout after {timeout}s")
        
        if process.returncode != 0:
            raise HTTPException(
                status_code=500,
                detail=f"Kiro CLI error: {result_stderr}"
            )
        
        return QChatResponse(
            response=result_stdout
        )
    
    except subprocess.TimeoutExpired:
        raise HTTPException(status_code=504, detail="Request timeout")
    except FileNotFoundError:
        raise HTTPException(status_code=500, detail="Kiro CLI not installed")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

async def _check_cli_available():
    current_time = time.time()
    if _cli_check_cache["available"] is not None and (current_time - _cli_check_cache["timestamp"]) < _CLI_CACHE_TTL:
        return _cli_check_cache["available"]
    async with _cli_check_lock:
        current_time = time.time()
        if _cli_check_cache["available"] is not None and (current_time - _cli_check_cache["timestamp"]) < _CLI_CACHE_TTL:
            return _cli_check_cache["available"]
        try:
            test_process = await asyncio.create_subprocess_exec(
                "kiro-cli", "--version",
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE
            )
            await asyncio.wait_for(test_process.wait(), timeout=2)
            available = test_process.returncode == 0
            _cli_check_cache["available"] = available
            _cli_check_cache["timestamp"] = current_time
            return available
        except (asyncio.TimeoutError, FileNotFoundError):
            _cli_check_cache["available"] = False
            _cli_check_cache["timestamp"] = current_time
            return False

async def kirocli_chat_stream(request: QChatRequest):
    import os
    import datetime
    
    if not await _check_cli_available():
        yield "Error: Amazon Q CLI is not available. Please install and configure it."
        return
    
    cmd = ["kiro-cli", "chat", "--no-interactive"]
    if request.model:
        cmd.extend(["--model", request.model])
    if request.agent:
        cmd.extend(["--agent", request.agent])
    
    t_start = datetime.datetime.now()

    t_wait = datetime.datetime.now()
    run_cmd, worker = await _get_cmd(cmd)
    wait_ms = int((datetime.datetime.now() - t_wait).total_seconds() * 1000)
    log.info(f"[kirocli/stream] worker={worker} wait={wait_ms}ms")

    try:
        process = await asyncio.create_subprocess_exec(
            *run_cmd,
            stdin=asyncio.subprocess.PIPE,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
        )
        process.stdin.write(request.message.encode('utf-8'))
        await process.stdin.drain()
        process.stdin.close()
    finally:
        pass  # worker pool handles concurrency, no semaphore to release

    first_chunk = True
    try:
        while True:
            chunk = await process.stdout.read(1024)
            if not chunk:
                break
            if first_chunk:
                first_chunk = False
                t_first = datetime.datetime.now()
                print(f"[kirocli_stream FIRST_CHUNK] {t_first.strftime('%H:%M:%S.%f')[:-3]} | ttfb={int((t_first-t_start).total_seconds()*1000)}ms", flush=True)
            decoded = chunk.decode('utf-8', errors='ignore')
            yield decoded

        await process.wait()

        if process.returncode != 0:
            stderr = await process.stderr.read()
            error_msg = stderr.decode('utf-8').strip()
            log.error(f"kirocli process error: {error_msg}")
            yield f"\n\nError: {error_msg}"
    except Exception as e:
        log.error(f"kirocli stream exception: {e}", exc_info=True)
        process.kill()
        yield f"\n\nError: {str(e)}"

@router.get("/kirocli/status")
async def kirocli_status():
    try:
        result = subprocess.run(
            ["kiro-cli", "--version"],
            capture_output=True,
            text=True,
            timeout=5
        )
        return {
            "available": result.returncode == 0,
            "version": result.stdout.strip()
        }
    except:
        return {"available": False, "version": None}


class AcpRequest(BaseModel):
    message: Optional[str] = None
    timeout: Optional[int] = 60
    cwd: Optional[str] = None

@router.post("/kirocli/acp")
async def kirocli_acp(request: AcpRequest):
    if not await _check_cli_available():
        raise HTTPException(status_code=503, detail="kiro-cli not available")

    cmd = ["kiro-cli", "acp"]
    if request.message:
        cmd.extend(["-m", request.message])

    run_cmd, worker = await _get_cmd(cmd)
    log.info(f"[kirocli/acp] worker={worker} msg={request.message}")

    try:
        process = await asyncio.create_subprocess_exec(
            *run_cmd,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
            cwd=request.cwd
        )
        stdout, stderr = await asyncio.wait_for(
            process.communicate(), timeout=request.timeout
        )
        out = stdout.decode('utf-8').strip()
        err = stderr.decode('utf-8').strip()

        if process.returncode != 0:
            raise HTTPException(status_code=500, detail=f"acp failed: {err or out}")

        return {"success": True, "output": out, "worker": worker}

    except asyncio.TimeoutError:
        raise HTTPException(status_code=504, detail=f"acp timeout after {request.timeout}s")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.websocket("/kirocli/ws3")
async def kirocli_ws3(websocket: WebSocket, agent: str = "moshell-coder", model: str = "", eid: str = ""):
    import json as _json, html as _html, re as _re
    from backend.routes.terminal import _check_xterm_permission
    await websocket.accept()
    if not _check_xterm_permission(eid):
        await websocket.close(code=4403, reason="Forbidden: xterm access denied for your group")
        return
    log.info(f"[kirocli/ws3] connected, agent={agent}, eid={eid}")

    if not await _check_cli_available():
        await websocket.send_text(_json.dumps({"type": "error", "text": "kiro-cli not available"}))
        await websocket.close()
        return

    from backend.routes.agents import _AGENT_REGISTRY
    await websocket.send_text(_json.dumps({"type": "connected"}))

    _ansi_re = _re.compile(r'\x1b(?:\[[0-9;?]*[a-zA-Z]|\][^\x07\x1b]*(?:\x07|\x1b\\)|[^\[\]])')
    _braille_re = _re.compile(r'^[\u2800-\u28FF\s]*$')

    _WF_CLASS_TO_MARKER = {
        'wf-analysis':  '#WORKFLOW_ANALYSIS',
        'wf-check':     '#WORKFLOW_STEP_1_CHECK',
        'wf-configure': '#WORKFLOW_STEP_2_CONFIGURE',
        'wf-verify':    '#WORKFLOW_STEP_3_VERIFY',
        'wf-fix':       '#WORKFLOW_STEP_FIX',
        'wf-input':     '#USER_INPUT_REQUIRED',
    }

    # State for skipping startup decorations (logo + Did you know box)
    skip_state = {"in_box": False, "logo_done": False}

    def is_decoration_line(line: str) -> bool:
        """Return True if line is part of kiro-cli startup decoration."""
        stripped = line.strip()
        # Braille ASCII art logo
        if stripped and _braille_re.match(stripped):
            return True
        # Box-drawing: start/end borders or interior lines
        if stripped.startswith('╭') or stripped.startswith('╰'):
            skip_state["in_box"] = stripped.startswith('╭')
            return True
        if skip_state["in_box"]:
            return True
        # Model: line
        if stripped.startswith('Model:'):
            return True
        return False

    def clean_output(raw: str) -> str:
        s = _ansi_re.sub('', raw)
        s = _html.unescape(s)
        s = _re.sub(r'(?m)^\s*(?:⚠.*|WARNING:.*|MCP.*|▸\s*Time:.*|Copy)\s*$', '', s)
        s = s.replace('\r\n', '\n').replace('\r', '\n')
        # Remove Braille logo lines
        s = _re.sub(r'(?m)^[\u2800-\u28FF\s]+$', '', s)
        # Remove box-drawing blocks (Did you know, etc.)
        s = _re.sub(r'(?m)^╭.*$(?:\n.*$)*?\n^╰.*$', '', s)
        # Remove Model: line
        s = _re.sub(r'(?m)^Model:.*$', '', s)
        s = _re.sub(r'^> ', '', s, flags=_re.MULTILINE)
        def _banner_to_marker(m):
            cls = m.group(1)
            return _WF_CLASS_TO_MARKER.get(cls, cls)
        s = _re.sub(r'<div class="wf-banner ([\w-]+)">[^<]*</div>', _banner_to_marker, s)
        s = _re.sub(r'\n{3,}', '\n\n', s)
        # Wrap bare #MOSHELL_CODE_START...#MOSHELL_CODE_STOP into ```moshell fences
        s = _re.sub(
            r'(```[\s\S]*?```)|#MOSHELL_CODE_START([\s\S]*?)#MOSHELL_CODE_STOP',
            lambda m: m.group(0) if m.group(1) is not None else '```moshell\n#MOSHELL_CODE_START' + m.group(2) + '#MOSHELL_CODE_STOP\n```',
            s
        )
        return s

    db_manager = DatabaseManager(sg_mysql_settings)
    session_id_state = None  # track session across turns
    _disconnected = False

    def _is_ws_closed(exc):
        if isinstance(exc, WebSocketDisconnect):
            return True
        if isinstance(exc, (ConnectionResetError, BrokenPipeError)):
            return True
        if isinstance(exc, (RuntimeError, OSError)) and "close" in str(exc).lower():
            return True
        return False

    async def _safe_send(data):
        nonlocal _disconnected
        if _disconnected:
            return False
        try:
            await websocket.send_text(data)
            return True
        except Exception as e:
            if _is_ws_closed(e):
                _disconnected = True
                return False
            raise

    try:
        while True:
            try:
                payload = await websocket.receive_text()
            except WebSocketDisconnect:
                break
            try:
                msg = _json.loads(payload)
            except Exception:
                continue
            if msg.get("type") != "question":
                continue
            question = msg.get("text", "").strip()
            if not question:
                continue

            eid = msg.get("eid", "")
            session_id = msg.get("sessionId") or session_id_state
            chat_history_items = msg.get("chatHistory", [])  # [{question, answer, status, id}]
            agent_key = msg.get("agent", agent)
            llm_model = msg.get("llm") or model or "claude-sonnet-4.5"
            max_tokens = msg.get("maxTokens")

            import datetime
            t0 = datetime.datetime.now()
            print(f"[ws3 Q] {t0.strftime('%H:%M:%S.%f')[:-3]} | {question[:80]}", flush=True)

            agent_obj = _AGENT_REGISTRY.get(agent_key if agent_key in _AGENT_REGISTRY else "moshell-coder")
            history_text = "\n".join(
                f"User: {h['question']}\nAssistant: {h['answer']}"
                for h in chat_history_items if h.get('answer') and h.get('status', 1) == 1
            )
            await _safe_send(_json.dumps({"type": "status", "text": "🔍 Searching knowledge base..."}))
            t_rag_start = datetime.datetime.now()
            try:
                prompt = await agent_obj.build_prompt(question, history_text, max_tokens=max_tokens)
            except Exception as e:
                await _safe_send(_json.dumps({"type": "error", "text": str(e)}))
                continue
            t_rag_end = datetime.datetime.now()
            print(f"[ws3 RAG] {t_rag_end.strftime('%H:%M:%S.%f')[:-3]} | rag={int((t_rag_end-t_rag_start).total_seconds()*1000)}ms | prompt_len={len(prompt)}", flush=True)

            # Calculate token info (same as AgentMcg.chat)
            try:
                from solu_agent.agent_mcg.tools.token_calculator import estimate_tokens, calculate_token_percentage, format_token_info
                _max_tk = max_tokens or 200000
                context_tokens = 0
                _ctx_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), '..', 'solu_agent', 'agent_mcg', 'context', 'kiro_cli_format_md')
                if os.path.exists(_ctx_dir):
                    for fn in os.listdir(_ctx_dir):
                        if fn.endswith('.md'):
                            with open(os.path.join(_ctx_dir, fn), 'r', encoding='utf-8') as f:
                                context_tokens += estimate_tokens(f.read())
                prompt_tokens = estimate_tokens(prompt)
                total_tokens = prompt_tokens + context_tokens
                token_info = {
                    'token_count': total_tokens,
                    'max_tokens': _max_tk,
                    'percentage': round((total_tokens / _max_tk) * 100, 2),
                    'remaining': _max_tk - total_tokens,
                }
                token_text = format_token_info(token_info)
                await _safe_send(_json.dumps({"type": "token_info", "text": token_text}))
            except Exception as tok_err:
                log.warning(f"[ws3] token calc error: {tok_err}")


            if _disconnected:
                log.info("[ws3] Client disconnected before ACP call, skipping")
                break

            await _safe_send(_json.dumps({"type": "status", "text": "🤖 Calling AI model (ACP)..."}))

            full_answer = ""
            try:
                from backend.service.KiroAgent import call_acp_stream
                async for chunk in call_acp_stream(
                        prompt, llm_model, agent_obj.kiro_agent_name, cwd="/tmp", tag="WS3"):
                    if chunk.startswith("Error:") or chunk.startswith("\nError:"):
                        await _safe_send(_json.dumps({"type": "error", "text": chunk.strip()}))
                        full_answer = ""
                        break
                    full_answer += chunk
                    await _safe_send(_json.dumps({"type": "chunk", "text": chunk}))
            except asyncio.CancelledError:
                raise
            except Exception as e:
                if _is_ws_closed(e) or _disconnected:
                    log.info("[ws3] Client disconnected during ACP streaming")
                    break
                log.error(f"[ws3] ACP error: {e}")
                await _safe_send(_json.dumps({"type": "error", "text": f"ACP error: {e}"}))
                continue

            t1 = datetime.datetime.now()
            print(f"[ws3 DONE] {t1.strftime('%H:%M:%S.%f')[:-3]} | elapsed={int((t1-t0).total_seconds()*1000)}ms", flush=True)

            if eid and full_answer:
                try:
                    if not session_id:
                        session_id = _add_session(db_manager, eid, question)
                    else:
                        _update_session_title(db_manager, session_id, question)
                    _save_chat_history(
                        db_manager=db_manager, eid=eid, session_id=session_id,
                        question_context=question, question_prompt=question,
                        answer=full_answer, agent=agent_obj.backend_agent_name, step_responses=[]
                    )
                    session_id_state = session_id
                except Exception as db_err:
                    log.error(f"[ws3] Failed to save chat history: {db_err}")

            await _safe_send(_json.dumps({"type": "done", "sessionId": session_id_state}))

    except WebSocketDisconnect:
        log.info("[kirocli/ws3] client disconnected")
    except Exception as e:
        if _is_ws_closed(e):
            log.info("[kirocli/ws3] client disconnected")
        else:
            log.error(f"[kirocli/ws3] error: {e}")
    finally:
        log.info("[kirocli/ws3] session closed")
