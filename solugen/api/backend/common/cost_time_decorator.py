import time
import traceback

from backend.entity.base.Log import log


# 装饰器工厂函数
def cost_time_decorator_factory(show_pre_log=True, pre_log_content="", after_log_content=""):
    """
    装饰器工厂函数，用于创建测量函数执行时间并在执行前后打印日志的装饰器。
    
    Args:
        show_pre_log: 是否在执行前打印日志
        pre_log_content: 执行前日志的内容，如果为空则默认显示函数名
        after_log_content: 执行后日志的内容，如果为空则默认显示完成信息
        
    Returns:
        返回一个装饰器函数
    """

    def cost_time_decorator(func):
        """
        装饰器函数，用于测量函数执行时间，并在执行前后打印日志。

        Args:
            func: 要被装饰的函数
            
        Returns:
            返回一个包装器函数，该函数包装了原函数的执行并添加了时间测量和日志记录的功能
        """

        def wrapper(*args, **kwargs):
            try:
                func_name = func.__name__
                if show_pre_log:
                    pre_log = pre_log_content if pre_log_content else f'开始执行 {func_name}'
                    log.info(f"[计时] {pre_log}")

                start_time = time.time()
                result = func(*args, **kwargs)
                end_time = time.time()
                time_diff = end_time - start_time

                after_log = after_log_content if after_log_content else f'完成 {func_name}'
                log.info(f"[计时] {after_log}，耗时：{time_diff:.3f}秒")
                return result
            except Exception as e:
                log.error(f"执行 {func.__name__} 时发生错误: {str(e)}")
                # 仅在DEBUG级别记录详细堆栈
                log.debug(traceback.format_exc())

                raise e  # 重新抛出异常，以便上层调用者可以处理

        return wrapper

    return cost_time_decorator


# 为了保持向前兼容，创建两个预定义的装饰器
cost_time = cost_time_decorator_factory()
cost_time_without_pre_log = cost_time_decorator_factory(show_pre_log=False)
