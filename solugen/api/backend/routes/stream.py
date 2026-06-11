from fastapi import APIRouter
from fastapi.responses import StreamingResponse
import httpx

from backend.common.handle_exceptions_decorator import handle_exceptions
from backend.common.agent_config import AGENT_CONFIGS
from backend.entity.base.Log import log
from backend.settings import solu_gen_controller_settings
from backend.vo.search import ReqVo

router = APIRouter(prefix="/stream", tags=["Stream"])

_FRONTEND_TO_ROUTE = {config["frontend_agent_name"]: route_name for route_name, config in AGENT_CONFIGS.items()}

@router.post('/chat')
@handle_exceptions
async def stream_chat(req: ReqVo.SearchChatVo):
    log.debug(f"Forwarding stream request for session: {req.sessionId}")

    agent = req.agent
    agent_route = _FRONTEND_TO_ROUTE.get(agent, "mcg")
    
    log.debug(f"Routing to agent: {agent_route}")
    
    async def forward_stream():
        agent_timeout = 600 if agent in ("@trg", "@dcgm-analyzer", "@moshell-coder", "@mia", "@vizcraft") else 180
        log.debug(f"[stream/chat] agent='{agent}' timeout={agent_timeout}s")
        async with httpx.AsyncClient(timeout=agent_timeout) as client:
            async with client.stream(
                "POST",
                f"http://localhost:{solu_gen_controller_settings.server_port}/solu/agents/{agent_route}/chat",
                json=req.dict()
            ) as response:
                async for chunk in response.aiter_text():
                    yield chunk
    
    return StreamingResponse(forward_stream(), media_type="text/plain")


@router.post('/xterm-chat')
@handle_exceptions
async def xterm_stream_chat(req: ReqVo.SearchChatVo):
    from backend.routes.terminal import _check_xterm_permission
    from fastapi import HTTPException
    if not _check_xterm_permission(req.eid):
        raise HTTPException(status_code=403, detail="Forbidden: xterm access denied for your group")
    log.debug(f"[xterm-chat] session={req.sessionId} agent={req.agent}")

    agent = req.agent
    agent_route = _FRONTEND_TO_ROUTE.get(agent, "moshell-coder")

    async def forward_stream():
        async with httpx.AsyncClient(timeout=180) as client:
            async with client.stream(
                "POST",
                f"http://localhost:{solu_gen_controller_settings.server_port}/solu/agents/{agent_route}/chat",
                json=req.dict()
            ) as response:
                async for chunk in response.aiter_text():
                    yield chunk

    return StreamingResponse(forward_stream(), media_type="text/plain")
