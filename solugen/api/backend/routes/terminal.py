import asyncio
import paramiko
from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Query
from backend.entity.base.Log import log
from backend.settings import sg_mysql_settings
from backend.common.db_util import DatabaseManager

router = APIRouter(prefix="/terminal", tags=["Terminal"])

_terminal_db = DatabaseManager(sg_mysql_settings)

XTERM_ALLOWED_GROUPS = {"Solu-Group329"}

XTERM_ALLOWED_EIDS = {"eeeeeee", "ejiomaa", "ebiazha"}

def _check_xterm_permission(eid: str) -> bool:
    if not eid:
        return False
    if eid.lower() in XTERM_ALLOWED_EIDS:
        return True
    res = _terminal_db.execute_query(
        "SELECT solu_group FROM t_sys_user WHERE LOWER(eid) = LOWER(:eid) AND status = 1",
        {"eid": eid}
    )
    if not res.success or not res.data:
        return False
    return res.data[0].get("solu_group") in XTERM_ALLOWED_GROUPS


@router.get("/check-permission")
async def check_xterm_permission(eid: str = Query("")):
    return {"allowed": _check_xterm_permission(eid)}


@router.websocket("/ws")
async def terminal_ws(websocket: WebSocket, eid: str = Query("")):
    if not _check_xterm_permission(eid):
        await websocket.accept()
        await websocket.close(code=4403, reason="Forbidden: xterm access denied for your group")
        return
    await websocket.accept()
    log.info("[terminal] WebSocket accepted")

    try:
        conn = await websocket.receive_json()
        log.info(f"[terminal] params: protocol={conn.get('protocol')} host={conn.get('host')} port={conn.get('port')}")
        protocol = conn.get("protocol", "ssh").lower()
        host = conn["host"]
        port = conn.get("port")
        username = conn.get("username", "")
        password = conn.get("password", "")
        private_key_str = conn.get("private_key", "")
    except WebSocketDisconnect:
        return
    except Exception as e:
        try:
            await websocket.send_text(f"\r\n\x1b[31m[Error] Invalid params: {e}\x1b[0m\r\n")
        except Exception:
            pass
        return

    if protocol == "telnet":
        await _handle_telnet(websocket, host, port or 23)
    else:
        await _handle_ssh(websocket, host, port or 22, username, password, private_key_str)


async def _handle_ssh(websocket, host, port, username, password, private_key_str):
    log.info(f"[terminal] SSH connecting to {host}:{port}")
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    try:
        pkey = None
        if private_key_str:
            import io
            pkey = paramiko.RSAKey.from_private_key(io.StringIO(private_key_str))
        loop = asyncio.get_event_loop()
        await websocket.send_text(f"\r\n\x1b[33m[Connecting to {host}:{port}...]\x1b[0m\r\n")
        await asyncio.wait_for(
            loop.run_in_executor(None, lambda: client.connect(
                hostname=host, port=port, username=username,
                password=password if not pkey else None, pkey=pkey, timeout=30
            )),
            timeout=35
        )
        log.info(f"[terminal] SSH connected to {host}:{port}")
    except Exception as e:
        import traceback
        log.error(f"[terminal] SSH failed: {e}\n{traceback.format_exc()}")
        try:
            await websocket.send_text(f"\r\n\x1b[31m[SSH Error] {e}\x1b[0m\r\n")
        except Exception:
            pass
        return

    channel = client.invoke_shell(term="xterm-256color", width=220, height=50)
    channel.setblocking(False)
    await websocket.send_text("\r\n[Connected]\r\n")

    async def ssh_to_ws():
        try:
            while True:
                if channel.recv_ready():
                    data = channel.recv(65536).decode("utf-8", errors="replace")
                    await websocket.send_text(data)
                elif channel.closed or channel.exit_status_ready():
                    await websocket.send_text("\r\n\x1b[31m[Disconnected]\x1b[0m\r\n")
                    break
                else:
                    await asyncio.sleep(0.02)
        except asyncio.CancelledError:
            pass
        except Exception:
            pass

    async def ws_to_ssh():
        try:
            while True:
                data = await websocket.receive_text()
                if data.startswith("{"):
                    try:
                        import json
                        msg = json.loads(data)
                        if msg.get("type") == "resize":
                            channel.resize_pty(width=msg["cols"], height=msg["rows"])
                        elif msg.get("type") == "ping":
                            channel.transport.send_ignore()  # SSH-level keepalive, no output
                        continue
                    except Exception:
                        pass
                channel.send(data)
        except asyncio.CancelledError:
            pass
        except (WebSocketDisconnect, Exception):
            pass

    try:
        await asyncio.gather(ssh_to_ws(), ws_to_ssh(), return_exceptions=True)
    except asyncio.CancelledError:
        pass
    finally:
        channel.close()
        client.close()
        try: await websocket.close()
        except Exception: pass


async def _handle_telnet(websocket, host, port):
    log.info(f"[terminal] Telnet connecting to {host}:{port}")
    try:
        reader, writer = await asyncio.open_connection(host, port)
        log.info(f"[terminal] Telnet connected to {host}:{port}")
    except Exception as e:
        log.error(f"[terminal] Telnet failed: {e}")
        await websocket.send_text(f"\r\n\x1b[31m[Telnet Error] {e}\x1b[0m\r\n")
        return

    await websocket.send_text("\r\n[Connected]\r\n")

    async def telnet_to_ws():
        try:
            while True:
                data = await reader.read(4096)
                if not data:
                    break
                await websocket.send_text(data.decode("utf-8", errors="replace"))
        except asyncio.CancelledError:
            pass
        except Exception:
            pass

    async def ws_to_telnet():
        try:
            while True:
                data = await websocket.receive_text()
                if data.startswith("{"):
                    try:
                        import json
                        json.loads(data)
                        continue
                    except Exception:
                        pass
                writer.write(data.encode())
        except asyncio.CancelledError:
            pass
        except (WebSocketDisconnect, Exception):
            pass

    try:
        await asyncio.gather(telnet_to_ws(), ws_to_telnet(), return_exceptions=True)
    except asyncio.CancelledError:
        pass
    finally:
        writer.close()
        try: await websocket.close()
        except Exception: pass
