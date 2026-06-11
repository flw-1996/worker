
import json
import os
import sys

current_dir = os.path.dirname(os.path.abspath(__file__))
common_dir = os.path.join(current_dir, "..", "")
if common_dir not in sys.path:
    sys.path.append(common_dir)

from common.logger import logger

class SingletonException(Exception):
    def __init__(self, message):
        # Call the base class constructor with the parameters it needs
        super().__init__(message)


class Config():
    __instance = None
    except_message = "This class is a singleton!"
    dev_env_value = int(os.environ.get("SOLUGEN_DEV_ENV", 0))
    if dev_env_value == 0:
        config_file_name = "solugen.json"
    else:
        config_file_name = "solugen_outside.json"
    print(f"⚠️ Selected manager config file: {config_file_name}, SOLUGEN_DEV_ENV={dev_env_value}")

    @staticmethod
    def getInstance():
        if Config.__instance == None:
            current_dir = os.path.dirname(os.path.abspath(__file__))
            common_dir = os.path.join(current_dir, Config.config_file_name)
            Config(common_dir)
        return Config.__instance

    def __init__(self, config_file_path):
        if Config.__instance != None:
            raise SingletonException(Config.except_message)
        else:
            with open(config_file_path,"r") as config:
                self.config = json.load(config)
            Config.__instance = self
            self.config_file_path = config_file_path
            logger.debug(self.config_file_path)
            