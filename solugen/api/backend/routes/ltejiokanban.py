import subprocess
from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from backend.entity.base.Result import Result
from backend.entity.base.Log import log

router = APIRouter(prefix="/lteJio/kanban", tags=["LTE Jio Kanban"])

VENV_DIR = "/workspace/eyuehan"
ACTIVATE_SCRIPT = "activate_venv.sh"


class RunStartReq(BaseModel):
    directory: str = "/workspace/eyuehan/lte-jio-kanban-tool/"
    cmd: str = "bash start.sh"


@router.post("/run")
def run_start(req: RunStartReq):
    """先 source activate_venv.sh，再在指定目录下运行指定脚本，流式返回输出"""
    cmd = f"cd {VENV_DIR} && source {ACTIVATE_SCRIPT} && cd {req.directory} && {req.cmd}"

    def generate():
        proc = subprocess.Popen(
            ["bash", "-c", cmd],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True
        )
        for line in iter(proc.stdout.readline, ""):
            yield line
        proc.wait()

    log.info(f"Streaming execution: {req.cmd} in {req.directory}")
    return StreamingResponse(generate(), media_type="text/plain")


@router.get("/download")
def download_file(file: str = ""):
    """下载 lte-jio-kanban-tool 目录下的文件"""
    import os
    from fastapi.responses import FileResponse
    base_dir = "/workspace/eyuehan/lte-jio-kanban-tool/"
    filepath = os.path.join(base_dir, file)
    if not os.path.realpath(filepath).startswith(os.path.realpath(base_dir)):
        return {"code": 403, "message": "Access denied"}
    if not os.path.isfile(filepath):
        return {"code": 404, "message": "File not found"}
    return FileResponse(filepath, filename=os.path.basename(filepath))
