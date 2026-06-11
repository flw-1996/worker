from fastapi import APIRouter
from fastapi.responses import StreamingResponse

from backend.common.db_util import DatabaseManager
from backend.common.handle_exceptions_decorator import handle_exceptions
from backend.common.agent_config import AGENT_CONFIGS
from backend.entity.base.Log import log
from backend.settings import sg_mysql_settings
from backend.vo.search import ReqVo
from backend.service.AgentMcg import AgentMcg
from backend.service.KiroAgent import KiroAgent
import os; os.makedirs("/tmp/lumina_studio", exist_ok=True)
from backend.service.AgentGtms import AgentGtms

router = APIRouter(prefix="/agents", tags=["Agents"])

_AGENT_REGISTRY = {
    "mcg": AgentMcg(
        db_managers=[DatabaseManager(sg_mysql_settings)],
        **AGENT_CONFIGS["mcg"],
        use_acp=True
    ),
    "moshell-coder": AgentMcg(
        db_managers=[DatabaseManager(sg_mysql_settings)],
        **AGENT_CONFIGS["moshell-coder"],
        use_acp=True
    ),
    "mia": KiroAgent(
        db_managers=[DatabaseManager(sg_mysql_settings)],
        **AGENT_CONFIGS["mia"],
        use_acp=True
    ),
    "dcgm-analyzer": KiroAgent(
        db_managers=[DatabaseManager(sg_mysql_settings)],
        **AGENT_CONFIGS["dcgm-analyzer"],
        use_acp=True
    ),
    "trg": KiroAgent(
        db_managers=[DatabaseManager(sg_mysql_settings)],
        **AGENT_CONFIGS["trg"],
        save_history=False,
        use_acp=True
    ),
    "vizcraft": KiroAgent(
        db_managers=[DatabaseManager(sg_mysql_settings)],
        **AGENT_CONFIGS["vizcraft"],
        use_acp=True,
        cwd="/tmp/lumina_studio"
    ),
    "plantuml": KiroAgent(
        db_managers=[DatabaseManager(sg_mysql_settings)],
        **AGENT_CONFIGS["plantuml"],
        save_history=False,
        use_acp=True
    ),
    "gtms": AgentGtms(
        db_managers=[DatabaseManager(sg_mysql_settings)],
        **AGENT_CONFIGS["gtms"]
    )
}

@router.post('/{agent_name}/chat')
@handle_exceptions
async def agent_chat(agent_name: str, req: ReqVo.SearchChatVo):
    log.debug(f"{agent_name.upper()} Agent service received request for session: {req.sessionId}")

    agent = _AGENT_REGISTRY.get(agent_name.lower())
    if not agent:
        return {"error": f"Agent '{agent_name}' not found"}

    return StreamingResponse(
        agent.chat(req),
        media_type="text/plain"
    )
