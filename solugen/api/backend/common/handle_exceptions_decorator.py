# 新增异常处理装饰器
import traceback
from functools import wraps
from inspect import iscoroutinefunction

from backend.entity.base.Log import log
from backend.entity.base.Result import Result


def handle_exceptions(func):
    """异常处理装饰器，用于捕获函数执行过程中的异常并统一处理
    
    Args:
        func: 要装饰的函数
        
    Returns:
        包装后的函数
    """
    @wraps(func)
    async def async_wrapper(*args, **kwargs):
        try:
            return await func(*args, **kwargs)
        except Exception as e:
            handle_error(e, func.__name__)
            return Result.fail(f'{e}')

    @wraps(func)
    def sync_wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            handle_error(e, func.__name__)
            return Result.fail(f'{e}')

    def handle_error(e, func_name):
        """统一处理异常日志
        
        Args:
            e: 异常对象
            func_name: 发生异常的函数名
        """
        # 使用自定义的错误日志格式记录
        log.error_log(f"异常发生在 {func_name}: {str(e)}")
        # 仅在开发和测试环境记录完整堆栈跟踪
        log.error_log(traceback.format_exc())

    return async_wrapper if iscoroutinefunction(func) else sync_wrapper
