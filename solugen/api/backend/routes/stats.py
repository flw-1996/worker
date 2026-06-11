from fastapi import APIRouter

from backend.common.db_util import DatabaseManager
from backend.common.handle_exceptions_decorator import handle_exceptions
from backend.entity.base.Log import log
from backend.entity.base.Result import Result
from backend.settings import sg_mysql_settings
from backend.service.GetStats import GetStats
from backend.vo.search import ReqVo

router = APIRouter(prefix="/search", tags=["stats"])

get_stats = GetStats(db_managers=[DatabaseManager(sg_mysql_settings)])



# 获取feedback信息
@router.post('/get/feedback/grade', response_model=Result)
@handle_exceptions
def get_feedback_grade(req: ReqVo.FeedbackDuration):
    data = get_stats.get_feedback_grade(req)
    return Result.ok(data)


# 获取visit信息
@router.post('/get/visit', response_model=Result)
@handle_exceptions
def get_visit(req: ReqVo.FeedbackDuration):
    data = get_stats.get_visit(req)
    return Result.ok(data)


# 获取feedback detail信息
@router.post('/get/feedback/detail', response_model=Result)
@handle_exceptions
def get_visit(req: ReqVo.FeedbackDuration):
    data = get_stats.get_feedback_detail(req)
    return Result.ok(data)


# 获取待approve account信息
@router.post('/get/account/pending', response_model=Result)
@handle_exceptions
def get_visit(req: ReqVo.Account):
    data = get_stats.get_account_pending(req)
    return Result.ok(data)


# 批准pending approve account
@router.post('/approve/account', response_model=Result)
@handle_exceptions
def approve_account(req: ReqVo.AccountPendingApproval):
    data = get_stats.approve_account(req)
    return Result.ok(data)

# 删除pending/approval account
@router.post('/delete/account', response_model=Result)
@handle_exceptions
def get_visit(req: ReqVo.AccountId):
    data = get_stats.delete_account(req)
    return Result.ok(data)


# 获取待all account信息
@router.post('/get/account/all', response_model=Result)
@handle_exceptions
def get_visit(req: ReqVo.Account):
    data = get_stats.get_account_all(req)
    return Result.ok(data)


# 获取sso account信息 (status=2)
@router.post('/get/account/sso', response_model=Result)
@handle_exceptions
def get_account_sso(req: ReqVo.Account):
    data = get_stats.get_account_sso(req)
    return Result.ok(data)


# 获取agent总数（web + kiro cli 合并去重）
@router.get('/get/agent/count', response_model=Result)
@handle_exceptions
def get_agent_count():
    data = get_stats.get_total_agent_count()
    return Result.ok(data)
