from pydantic import Field
import typing as t

from backend.vo.BaseVo import BaseVo

class AuthLogin(BaseVo):
    username: t.Optional[str] = Field(..., description="Username")
    password: t.Optional[str] = Field(..., description="password")

class AuthRegister(BaseVo):
    eid: t.Optional[str] = Field(..., description="eid")
    user_name: t.Optional[str] = Field(..., description="user name")
    password: t.Optional[str] = Field(..., description="password")
    email: t.Optional[str] = Field(..., description="email")
    solu_group: t.Optional[str] = Field(..., description="solu_group")

class AuthLogout(BaseVo):
    username: t.Optional[str] = Field(..., description="Username")

class AuthSSOLogin(BaseVo):
    eid: t.Optional[str] = Field(..., description="eid")
    email: t.Optional[str] = Field(..., description="email")
    name: t.Optional[str] = Field(..., description="name")
