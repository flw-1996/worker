from fastapi import APIRouter

from backend.common.db_util import DatabaseManager
from backend.common.handle_exceptions_decorator import handle_exceptions
from backend.entity.base.Log import log
from backend.entity.base.Result import Result
from backend.settings import sg_mysql_settings, solu_gen_controller_settings
from backend.vo.search import ReqVo
from backend.service.SearchService import SearchService
from backend.service.PromptService import PromptService

router = APIRouter(prefix="/search", tags=["Search"])

search_service = SearchService(db_managers=[DatabaseManager(sg_mysql_settings)])
prompt_service = PromptService(db_managers=[DatabaseManager(sg_mysql_settings)])

# 获取后端配置
@router.get('/config', response_model=Result)
@handle_exceptions
def get_config():
    return Result.ok({
        "port": solu_gen_controller_settings.server_port
    })

# 查询智能体信息
@router.post('/agent/list', response_model=Result)
@handle_exceptions
def list_agents():
    log.debug("Received request: /agent/list")
    data = search_service.list_agents()
    return Result.ok(data)

# 查询智能体信息(包含开发中)
@router.post('/agent/list/design', response_model=Result)
@handle_exceptions
def list_agents():
    log.debug("Received request: /agent/list/design")
    data = search_service.list_agents_design()
    return Result.ok(data)

# 查询智能体调用统计信息
@router.post('/agent/usage/statistics', response_model=Result)
@handle_exceptions
def agent_usage_statistics():
    log.debug("Received request: /agent/usage/statistics")
    data = search_service.agent_usage_statistics()
    return Result.ok(data)

# 查询Prompt列表
@router.post('/prompt/list', response_model=Result)
@handle_exceptions
def list_prompts(req: ReqVo.ListPromptVo):
    log.debug(f"Received request: /prompt/list - eid: {req.eid}")
    # Get user's solu_group
    solu_group = None
    if req.eid:
        from backend.common.db_util import DatabaseManager
        from backend.settings import sg_mysql_settings
        db_manager = DatabaseManager(sg_mysql_settings)
        user_res = db_manager.execute_query("SELECT solu_group FROM t_sys_user WHERE eid = :eid", {"eid": req.eid})
        solu_group = user_res.data[0]['solu_group'] if user_res.success and user_res.data else None
    data = prompt_service.list_prompts(req.eid, solu_group)
    return Result.ok(data)

# 添加Prompt
@router.post('/prompt/add', response_model=Result)
@handle_exceptions
def add_prompt(req: ReqVo.AddPromptVo):
    log.debug(f"Received request: /prompt/add - {req.name}")
    # Get user_name from t_sys_user
    from backend.common.db_util import DatabaseManager
    from backend.settings import sg_mysql_settings
    db_manager = DatabaseManager(sg_mysql_settings)
    user_res = db_manager.execute_query("SELECT user_name FROM t_sys_user WHERE eid = :eid", {"eid": req.eid})
    user_name = user_res.data[0]['user_name'] if user_res.success and user_res.data else None
    prompt_id = prompt_service.add_prompt(req.name, req.eid, req.public, req.prompt, req.description, user_name)
    return Result.ok(prompt_id)

# 删除Prompt
@router.post('/prompt/delete', response_model=Result)
@handle_exceptions
def delete_prompt(req: ReqVo.DeletePromptVo):
    log.debug(f"Received request: /prompt/delete - id: {req.id}, eid: {req.eid}")
    prompt_service.delete_prompt(req.id, req.eid)
    return Result.ok(True)

# 更新Prompt
@router.post('/prompt/update', response_model=Result)
@handle_exceptions
def update_prompt(req: ReqVo.UpdatePromptVo):
    log.debug(f"Received request: /prompt/update - id: {req.id}, name: {req.name}")
    # Get user's solu_group
    from backend.common.db_util import DatabaseManager
    from backend.settings import sg_mysql_settings
    db_manager = DatabaseManager(sg_mysql_settings)
    user_res = db_manager.execute_query("SELECT solu_group FROM t_sys_user WHERE eid = :eid", {"eid": req.eid})
    solu_group = user_res.data[0]['solu_group'] if user_res.success and user_res.data else None
    prompt_service.update_prompt(req.id, req.eid, req.name, req.description, req.public, req.prompt, solu_group)
    return Result.ok(True)

# 审批Prompt
@router.post('/prompt/approve', response_model=Result)
@handle_exceptions
def approve_prompt(req: ReqVo.ApprovePromptVo):
    log.debug(f"Received request: /prompt/approve - id: {req.id}")
    prompt_service.approve_prompt(req.id, req.eid)
    return Result.ok(True)

# 拒绝Prompt
@router.post('/prompt/reject', response_model=Result)
@handle_exceptions
def reject_prompt(req: ReqVo.RejectPromptVo):
    log.debug(f"Received request: /prompt/reject - id: {req.id}")
    prompt_service.reject_prompt(req.id, req.eid)
    return Result.ok(True)

# Prompt Chat
@router.post('/prompt/chat', response_model=Result)
@handle_exceptions
def prompt_chat(req: ReqVo.PromptChatVo):
    answer = prompt_service.prompt_chat(req.prompt_id, req.eid, req.question, req.llm, req.chat_history, req.session_id)
    return Result.ok(answer)

# Prompt Chat Streaming
@router.post('/prompt/chat/stream')
async def prompt_chat_stream(req: ReqVo.PromptChatVo):
    from fastapi.responses import StreamingResponse
    
    async def generate():
        try:
            async for chunk in prompt_service.prompt_chat_stream(req.prompt_id, req.eid, req.question, req.llm, req.chat_history, req.session_id):
                yield chunk
        except Exception as e:
            log.error(f"Error in prompt chat stream: {e}", exc_info=True)
            raise
    
    return StreamingResponse(generate(), media_type="text/plain")

# 查询所有对话列表
@router.post(f'/session/list', response_model=Result)
@handle_exceptions
def find_session_list(req: ReqVo.SearchSessionListVo):
    log.debug(f"Received request: {req}")
    data = search_service.find_session_list(req)
    return Result.ok(data)

#添加会话
@router.post(f'/session/add', response_model=Result)
@handle_exceptions
def add_session(req: ReqVo.SearchSessionAddVo):
    log.debug(f"Received request: {req}")
    data = search_service.add_session(req)
    return Result.ok(data)

# 删除session
@router.post(f'/session/delete', response_model=Result)
@handle_exceptions
def delete_session(req: ReqVo.SearchDelSessionVo):
    log.debug(f"Received request: {req}")
    search_service.delete_session(req)
    return Result.ok(True)

# 发起聊天
@router.post(f'/chat', response_model=Result)
@handle_exceptions
def chat(req: ReqVo.SearchChatVo):
    from datetime import datetime
    print(f"[TIMING] /chat request received at {datetime.now().isoformat()}")
    data = search_service.chat(req)
    print(f"[TIMING] /chat request completed at {datetime.now().isoformat()}")
    return Result.ok(data)

# 查询chat history by session_id
@router.post(f'/chat/list', response_model=Result)
@handle_exceptions
def find_chat_history(req: ReqVo.SearchChatListVo):
    # log.debug(f"Received request: {req}")
    data = search_service.find_chat_history(req)
    return Result.ok(data)

# 生成联想问题
@router.post(f'/associated/questions', response_model=Result)
@handle_exceptions
async def generate_associated_questions(req: ReqVo.SearchAssociatedQuestionVo):
    from datetime import datetime
    print(f"[TIMING] /associated/questions request received at {datetime.now().isoformat()}")
    data = await search_service.generate_associated_questions(req)
    print(f"[TIMING] /associated/questions request completed at {datetime.now().isoformat()}")
    return Result.ok(data)

# 用户反馈
@router.post(f'/feedback', response_model=Result)
@handle_exceptions
def feedback(req: ReqVo.SearchFeedbackVo):
    data = search_service.feedback(req)
    return Result.ok(data)

# 保存被中断的聊天记录
@router.post(f'/chat/save-aborted', response_model=Result)
@handle_exceptions
def save_aborted_chat(req: ReqVo.SearchChatVo):
    data = search_service.save_aborted_chat(req)
    return Result.ok(data)

# 更新聊天记录的answer内容
@router.post(f'/chat/update-answer', response_model=Result)
@handle_exceptions
def update_chat_answer(req: ReqVo.UpdateChatAnswerVo):
    data = search_service.update_chat_answer(req)
    return Result.ok(data)

# 更新session的title
@router.post(f'/session/update-title', response_model=Result)
@handle_exceptions
def update_session_title(req: ReqVo.UpdateSessionTitleVo):
    data = search_service.update_session_title(req)
    return Result.ok(data)