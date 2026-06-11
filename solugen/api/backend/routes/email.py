import subprocess
from fastapi import APIRouter
from pydantic import BaseModel
from typing import List

from backend.common.handle_exceptions_decorator import handle_exceptions
from backend.entity.base.Result import Result

router = APIRouter(prefix="/email", tags=["Email"])

FROM_ADDR = "esolugen-monitor@ericsson.com"


class EmailReq(BaseModel):
    to: List[str]
    subject: str
    body: str


@router.post("/send")
@handle_exceptions
def send_email(req: EmailReq):
    try:
        proc = subprocess.run(
            ["mail", "-s", req.subject, "-r", FROM_ADDR] + req.to,
            input=req.body, text=True, timeout=10, capture_output=True
        )
        if proc.returncode == 0:
            return Result.ok({"message": f"Email sent to {', '.join(req.to)}"})
        else:
            return Result.fail(f"mail command failed: {proc.stderr}")
    except Exception as e:
        return Result.fail(str(e))
