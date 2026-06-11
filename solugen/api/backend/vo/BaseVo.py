from enum import Enum
from pydantic import BaseModel


class BaseVo(BaseModel):

    def __str__(self):
        properties = ', '.join([f"{key}={value}" for key, value in self.__dict__.items()])
        return f"{self.__class__.__name__}({properties})"

    def __json__(self):
        attr_dict = {}
        for key, value in self.__dict__.items():
            if isinstance(value, Enum):
                attr_dict[key] = value.name
            else:
                attr_dict[key] = value
        return attr_dict
