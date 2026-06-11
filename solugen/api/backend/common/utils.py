import datetime
import decimal
import json
import os
import re
import zipfile
from collections import defaultdict

import tzlocal


# 定义常量
DEFAULT_DATETIME_FORMAT = "%Y-%m-%d %H:%M:%S"

class DateEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, datetime.datetime):
            return obj.strftime(DEFAULT_DATETIME_FORMAT)
        elif isinstance(obj, decimal.Decimal):
            return float(obj)
        else:
            return json.JSONEncoder.default(self, obj)


def get_time_str(date, sf='%Y-%m-%d %H:%M:%S'):
    return date.strftime(sf)


def get_str_time(str_time, sf='%Y-%m-%d %H:%M:%S'):
    return datetime.datetime.strptime(str_time, sf)


def get_time_range(time_spot, days=3, is_add=False):
    if is_add:
        return [time_spot + datetime.timedelta(minutes=15 * n) for n in range(0, 96 * days + 1)]
    else:
        return [time_spot - datetime.timedelta(minutes=15 * n) for n in range(0, 96 * days + 1)]


def timestamp_ms_to_utc_string(timestamp_ms):
    """
    将毫秒时间戳转换为UTC时间字符串。

    参数:
    timestamp_ms (int): 毫秒时间戳。

    返回:
    str: UTC时间字符串，格式为"%Y-%m-%dT%H:%M:%SZ"。
    """
    # 将毫秒时间戳转换为秒
    timestamp_s = timestamp_ms / 1000
    # 使用utcfromtimestamp创建UTC时间的datetime对象
    dt_utc = datetime.datetime.utcfromtimestamp(timestamp_s)
    # 格式化datetime对象为字符串
    formatted_dt = dt_utc.strftime('%Y-%m-%dT%H:%M:%SZ')
    return formatted_dt


def utc_to_local_time_str(utc_time_str):
    # UTC时区
    utc_tz = datetime.timezone.utc

    # 解析UTC时间字符串
    utc_dt = datetime.datetime.strptime(utc_time_str, "%Y-%m-%dT%H:%M:%S.%fZ")

    # 将datetime对象设置为UTC时区（如果它还没有时区信息）
    utc_dt = utc_dt.replace(tzinfo=utc_tz)

    # 获取本地时区
    local_tz = tzlocal.get_localzone()

    # 将UTC时间转换为本地时间
    local_dt = utc_dt.astimezone(local_tz)

    # 格式化本地时间字符串
    local_time_str = local_dt.strftime(DEFAULT_DATETIME_FORMAT)

    return local_time_str


def local_time_str_to_utc(local_time_str, format_str=DEFAULT_DATETIME_FORMAT):
    # 获取本地时区
    local_tz = tzlocal.get_localzone()

    # 解析本地时间字符串
    # 注意：这里假设本地时间字符串的格式为 DEFAULT_DATETIME_FORMAT，没有微秒部分
    # 如果你的本地时间字符串包含微秒，需要相应地调整strptime的格式字符串
    local_dt = datetime.datetime.strptime(local_time_str, format_str)

    # 将datetime对象设置为本地时区
    local_dt = local_dt.replace(tzinfo=local_tz)

    # 将本地时间转换为UTC时间
    utc_dt = local_dt.astimezone(datetime.timezone.utc)

    # 格式化UTC时间字符串
    utc_time_str = utc_dt.strftime("%Y-%m-%dT%H:%M:%SZ")

    return utc_time_str


def is_file_path_exist(path):
    if os.path.exists(path) is not True:
        os.makedirs(path)


def export_csv(df, path, file):
    is_file_path_exist(path)
    df.to_csv(os.path.join(path, file), index=None)


def is_empty(s):
    if s is None or s == '':
        return True
    else:
        return False


def dumps_date_encoder(dic):
    return json.dumps(dic, cls=DateEncoder)


def get_app_path():
    current_dir = os.path.split(os.path.realpath(__file__))[0]
    file_path = os.path.abspath(os.path.join(current_dir, '../../'))
    return file_path


def get_conf_path():
    current_dir = os.path.split(os.path.realpath(__file__))[0]
    file_path = os.path.abspath(os.path.join(current_dir, '../../conf'))
    return file_path


def get_backup_path():
    current_dir = os.path.split(os.path.realpath(__file__))[0]
    file_path = os.path.abspath(os.path.join(current_dir, '../../backup'))
    return file_path


def get_trigger_data_path(trigger_path=None):
    current_dir = os.path.split(os.path.realpath(__file__))[0]
    file_path = os.path.abspath(
        os.path.join(current_dir, f'../data' if trigger_path is None else f'../triggers/{trigger_path}/data'))
    if not os.path.exists(file_path):
        os.makedirs(file_path)
    return file_path


def get_trigger_tmp_path(trigger_path=None):
    current_dir = os.path.split(os.path.realpath(__file__))[0]
    file_path = os.path.abspath(
        os.path.join(current_dir, f'../tmp' if trigger_path is None else f'../triggers/{trigger_path}/tmp'))
    if not os.path.exists(file_path):
        os.makedirs(file_path)
    return file_path


def str2num(str_num):
    try:
        result = int(str_num)
    except ValueError:
        try:
            result = float(str_num)
        except ValueError:
            result = str_num
    return result


def get_template(trigger_path, template_name):
    current_dir = os.path.split(os.path.realpath(__file__))[0]
    html_path = os.path.abspath(os.path.join(current_dir, f'../triggers/{trigger_path}/html'))
    file_path = os.path.join(html_path, template_name)
    with open(file_path, 'r', encoding="utf8") as file:
        return file.read()


def extract_key(dict_list, key, s=","):
    result = []
    for d in dict_list:
        if key in d:
            result.append(str(d[key]))

    return s.join(result)


def create_zip_file(source_file, dest_zip):
    with zipfile.ZipFile(dest_zip, 'w') as zf:
        zf.write(source_file)


def del_file(conf, file_path):
    if os.path.isfile(file_path):
        # 使用os.remove()方法删除文件
        conf.log.info(f'delete {file_path}')
        os.remove(file_path)


def timestamp_ms_to_str(timestamp_ms):
    timestamp_s = timestamp_ms // 1000  # 转换为秒
    dt_object = datetime.datetime.fromtimestamp(timestamp_s)
    return dt_object.strftime(DEFAULT_DATETIME_FORMAT)


def camel_and_dash_to_snake(name):
    """
    Convert CamelCase and hyphens to snake_case, leaving underscores unchanged but
    reducing multiple consecutive underscores to a single underscore.

    :param name: The string to convert.
    :return: The converted string.
    """
    # 输入验证
    if not isinstance(name, str):
        raise ValueError("Input must be a string")

    # 步骤1：将CamelCase转换为snake_case
    def camel_to_snake(s):
        return re.sub('([a-z0-9])([A-Z])', r'\1_\2', s)

    # 步骤2：将连字符替换为下划线
    def dash_to_snake(s):
        return s.replace('-', '_')

    # 步骤3：合并连续的下划线
    def reduce_underscores(s):
        return re.sub(r'_+', '_', s)

    # 主逻辑：依次调用上述函数
    if not name:  # 处理空字符串
        return name

    result = camel_to_snake(name)
    result = dash_to_snake(result)
    result = reduce_underscores(result)

    return result.lower()  # 最终统一转为小写


def group_data(data, group_by_fields):
    """
    根据分组字段列表将数据进行分组。

    :param data: 原始数据列表，每个元素是一个字典。
    :param group_by_fields: 分组字段列表，按顺序指定分组的层级。
    :return: 分组后的嵌套字典。

    # 示例使用
    data = [
        {'type': 'A', 'subtype': '1', 'id': 1},
        {'type': 'A', 'subtype': '2', 'id': 2},
        {'type': 'B', 'subtype': '1', 'id': 3},
        {'type': 'B', 'subtype': '1', 'id': 4},
        {'type': 'C', 'subtype': '3', 'id': 5},
    ]

    group_by_fields = ['type', 'subtype']
    grouped_data = group_data(data, group_by_fields)

    # 打印结果以验证
    for type_, subtypes in grouped_data.items():
        print(f"Type: {type_}")
        for subtype, items in subtypes.items():
            print(f"  Subtype: {subtype}, Items: {[i['id'] for i in items]}")
    """
    # 初始化最外层的defaultdict
    grouped = defaultdict(lambda: defaultdict(list) if len(group_by_fields) > 1 else list)

    # 遍历数据，进行分组
    for item in data:
        current_level = grouped
        for field in group_by_fields:
            # 根据当前字段的值，在嵌套字典中逐级下探
            # 如果当前字段是最后一个分组字段，则直接添加数据项
            if field == group_by_fields[-1]:
                current_level[item[field]].append(item)
            else:
                current_level = current_level[item[field]]

    # 通常情况下，不需要将defaultdict转换为普通的dict
    # 但如果确实需要，可以在外部调用这个函数后进行转换
    # 例如：grouped_as_dict = {k: dict(v) if isinstance(v, defaultdict) else v for k, v in grouped.items()}

    return grouped
