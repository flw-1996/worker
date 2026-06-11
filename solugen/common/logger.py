__all__ = ["logger"]

import logging
import logging.config
import os.path
from io import StringIO

# git_modules = os.path.dirname(__file__)
# git_modules = git_modules + r'/../../../.gitmodules'
# if os.path.exists(git_modules):
    # from doja.doja.config import Config
# else:
    # from doja.config import Config

from common.config import Config

default_logging_template = """
;; loggers list
[loggers]
keys = root,mp2file

[logger_root]
level = {root_logger_level}
handlers = basic
propagate = 0

[logger_mp2file]
level = {logging_level}
handlers = file
qualname = coco.file
propagate = 0

;; handlers list
[handlers]
keys = basic,null,file

[handler_basic]
class = StreamHandler
formatter = basic
args = (sys.stderr,)

[handler_null]
;; do nothing
class = NullHandler

[handler_file]
class = FileHandler
formatter = simple
args = ('{logging_file}', 'a', None, True)

;; formatters list
[formatters]
keys = basic,simple

[formatter_basic]
format = %(levelname)s:%(name)s:%(message)s

[formatter_simple]
format = %(asctime)s - [pid:%(process)d,tid:%(thread)d]%(funcName)s:%(lineno)d - %(levelname)s - %(message)s
datefmt = %Y-%m-%d,%H:%M:%S
"""


coco_config = Config()
logging_config = coco_config.logging_config
if isinstance(logging_config, dict):
    logging_config = default_logging_template.format_map(logging_config)

logging.config.fileConfig(StringIO(logging_config), disable_existing_loggers=False)

logger = logging.getLogger(coco_config.default_logger)
