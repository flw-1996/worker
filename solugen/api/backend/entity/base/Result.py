from enum import Enum
from pydantic import BaseModel, Field
import typing as t
from datetime import datetime, timezone


class Result(BaseModel):
    code: int = Field(..., description="HTTP code")
    message: str = Field(..., description="Response message")
    success: bool = Field(..., description="Request success code")
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc), description="Timestamp of response")
    data: t.Optional[t.Union[object, list, dict]] = Field(None, description="Response data")

    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat(),
            Enum: lambda v: v.name
        }

    def __str__(self) -> str:
        return f"{self.__class__.__name__}({', '.join(f'{k}={v}' for k, v in self.__dict__.items())})"

    @staticmethod
    def ok(
            data: t.Optional[t.Union[object, list, dict]] = None,
            message: str = "Operation successful"
    ) -> "Result":
        """Successful response shortcut"""
        return Result(
            code=200,
            message=message,
            success=True,
            data=data
        )

    @staticmethod
    def fail(
            message: str = "An error occurred",
            code: int = 500,
            data: t.Optional[t.Union[object, list, dict]] = None
    ) -> "Result":
        """Error response shortcut"""
        return Result(
            code=code,
            message=message,
            success=False,
            data=data
        )
