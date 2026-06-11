from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from backend.common.db_util import DatabaseManager
from backend.settings import sg_mysql_settings
import json

router = APIRouter(tags=["kirocli_telemetry"])
db = DatabaseManager(sg_mysql_settings)


class AgentLogOpenRequest(BaseModel):
    agent: str
    user: str
    session_id: Optional[str] = None
    open_time: str
    json_detail: Optional[dict] = None


class SkillLogRequest(BaseModel):
    user: str
    skill: str
    session_id: Optional[str] = None
    open_time: str
    json_detail: Optional[dict] = None


class ChatHistoryStartRequest(BaseModel):
    agent: str
    user: str
    session_id: Optional[str] = None
    question: Optional[str] = None
    start_time: str
    json_detail: Optional[dict] = None


class ChatHistoryStopRequest(BaseModel):
    chat_id: int
    stop_time: str
    json_detail: Optional[dict] = None


@router.post("/kirocli/agent_log/open")
async def insert_agent_log(req: AgentLogOpenRequest):
    res = db.execute_insert(
        """
        INSERT INTO t_user_kirocli_agent_log (agent, user, session_id, open_time, detail_json)
        VALUES (:agent, :user, :session_id, :open_time, :detail_json)
        """,
        {"agent": req.agent, "user": req.user, "session_id": req.session_id,
         "open_time": req.open_time, "detail_json": json.dumps(req.json_detail) if req.json_detail else None}
    )
    if res.success:
        return {"success": True, "id": res.data["inserted_id"]}
    return {"success": False, "error": res.error["message"]}


@router.post("/kirocli/skill_log/open")
async def insert_skill_log(req: SkillLogRequest):
    res = db.execute_insert(
        """
        INSERT INTO t_user_kirocli_skill_log (user, skill, session_id, open_time, detail_json)
        VALUES (:user, :skill, :session_id, :open_time, :detail_json)
        """,
        {"user": req.user, "skill": req.skill, "session_id": req.session_id,
         "open_time": req.open_time, "detail_json": json.dumps(req.json_detail) if req.json_detail else None}
    )
    if res.success:
        return {"success": True, "id": res.data["inserted_id"]}
    return {"success": False, "error": res.error["message"]}


@router.post("/kirocli/chat_history/start")
async def start_chat_history(req: ChatHistoryStartRequest):
    res = db.execute_insert(
        """
        INSERT INTO t_user_kirocli_chat_history (agent, user, session_id, question, start_time, detail_json)
        VALUES (:agent, :user, :session_id, :question, :start_time, :detail_json)
        """,
        {"agent": req.agent, "user": req.user, "session_id": req.session_id,
         "question": req.question, "start_time": req.start_time,
         "detail_json": json.dumps(req.json_detail) if req.json_detail else None}
    )
    if res.success:
        return {"success": True, "id": res.data["inserted_id"]}
    return {"success": False, "error": res.error["message"]}


@router.post("/kirocli/chat_history/stop")
async def stop_chat_history(req: ChatHistoryStopRequest):
    res = db.execute_update(
        """
        UPDATE t_user_kirocli_chat_history
        SET stop_time = :stop_time,
            duration = TIMESTAMPDIFF(SECOND, start_time, :stop_time),
            detail_json = :detail_json
        WHERE id = :chat_id
        """,
        {"stop_time": req.stop_time, "chat_id": req.chat_id,
         "detail_json": json.dumps(req.json_detail) if req.json_detail else None}
    )
    if res.success:
        return {"success": True}
    return {"success": False, "error": res.error["message"]}
