import os
import subprocess
from fastapi import APIRouter
from pydantic import BaseModel
from typing import List
from backend.entity.base.Result import Result
from backend.entity.base.Log import log

router = APIRouter(prefix="/git", tags=["Git"])

GIT_PULL_TOKEN = "6d750150b5a21632"

ALLOWED_REPOS = [
    "/mnt/c/myself/solugen_v2",
    "/workspace/ejiomaa/solugen",
    "/workspace/ejiomaa/amzn-agents",
]


class GitPullReq(BaseModel):
    token: str
    repos: List[str]


@router.post("/pull", response_model=Result)
def git_pull(req: GitPullReq):
    if not GIT_PULL_TOKEN or req.token != GIT_PULL_TOKEN:
        return Result.fail("Unauthorized", code=401)

    results = {}
    for repo_path in req.repos:
        if repo_path not in ALLOWED_REPOS:
            results[repo_path] = {"success": False, "output": "Path not allowed"}
            continue
        if not os.path.isdir(repo_path):
            results[repo_path] = {"success": False, "output": "Path does not exist"}
            continue
        try:
            proc = subprocess.run(
                ["git", "pull"],
                cwd=repo_path,
                capture_output=True,
                text=True,
                timeout=60
            )
            success = proc.returncode == 0
            results[repo_path] = {"success": success, "output": (proc.stdout + proc.stderr).strip()}
            log.info(f"git pull {repo_path}: {'ok' if success else 'failed'}")
        except Exception as e:
            results[repo_path] = {"success": False, "output": str(e)}

    return Result.ok(results)
