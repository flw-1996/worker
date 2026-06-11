import datetime
import logging
import os
import re


def get_log_del_day(saving_days):
    if saving_days < 0 or saving_days > 365:
        saving_days = 30
    d = datetime.datetime.now()
    d2 = d - datetime.timedelta(days=saving_days)
    threshold = d2.strftime("%Y%m%d")
    return threshold


def clean_log(threshold, LOG_DIR, log_name):
    files = os.listdir(LOG_DIR)
    for file in files:
        pattern = r'' + log_name + "([0-9]+)."
        m = re.search(pattern, file)
        if m:
            time_spot = m.group(1)
            if time_spot < threshold:
                # print("clean log")
                os.remove(os.path.abspath(os.path.join(LOG_DIR, file)))


# group 为日志分组 name 为日志文件名 saving_days 为日志保留时长
class Log(logging.Logger):

    def __init__(self, name='log_', suffix_date=True, saving_days=90):
        # logger(name)  直接超继承logger当中的name
        super().__init__(name="root,main")

        # 设置收集器级别
        self.setLevel("DEBUG")  # 继承了Logger 返回的实例就是自己

        # 初始化format，设置格式
        fmt_str = '%(asctime)s [%(levelname)s] [thread-%(thread)d] [%(filename)s %(funcName)s line:%(lineno)d] %(message)s'

        fmt = logging.Formatter(fmt_str)

        # 日志存放路径
        current_dir = os.path.split(os.path.realpath(__file__))[0]

        # 基础存放路径
        log_dir = os.path.abspath(os.path.join(current_dir, '../../../logs'))

        # 分组存放路径
        # group_log_dir = None
        # if group:
        #     group_log_dir = os.path.abspath(os.path.join(log_dir, group))
        #     if sub_group:
        #         group_log_dir = os.path.abspath(os.path.join(group_log_dir, sub_group))

        if os.path.exists(log_dir) is not True:
            os.makedirs(log_dir)
        if suffix_date:
            file_name = name + datetime.datetime.now().strftime("%Y%m%d")
        else:
            file_name = name
        file = os.path.abspath(
            os.path.join(log_dir, file_name + ".log"))

        # print(log_dir)

        # 初始化处理器
        # 如果file为空，就执行stream_handler,如果有，两个都执行
        if file:
            file_handler = logging.FileHandler(file, 'a', encoding='utf-8')
            # 设置handler级别
            file_handler.setLevel("DEBUG")
            # 添加handler
            self.addHandler(file_handler)
            # 添加日志处理器
            file_handler.setFormatter(fmt)

        stream_handler = logging.StreamHandler()
        stream_handler.setLevel("DEBUG")
        self.addHandler(stream_handler)
        stream_handler.setFormatter(fmt)

        threshold_for_log = get_log_del_day(saving_days)
        clean_log(threshold_for_log, log_dir, name)

    def error_log(self, msg):
        super().error(msg)
        err_log = Log(name='error_')
        err_log.error(msg)


log = Log()
