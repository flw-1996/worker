import os, sys
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.append(current_dir)
from backend.common.db_env_check import ensure_db_env
ensure_db_env()

import ssl, platform, asyncio, argparse
if current_dir not in sys.path:
    sys.path.append(current_dir)
parent_path = [current_dir, ".."]
parent_dir = os.path.join(*parent_path)
if parent_dir not in sys.path:
    sys.path.append(parent_dir)
from uvicorn import Server
from uvicorn.config import Config
from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import HTMLResponse,JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware

from backend.entity.base.Log import log
from contextlib import asynccontextmanager
from backend.routes import search, auth, stats, kirocli, stream, markdown, agents, ericai, terminal, tools, notification, git_pull, kirocli_telemetry, moshellAgent, email, ltejiokanban
from backend.routes.notification import start_scheduler, stop_scheduler
from backend.server import http_server
from backend.miniLlm import allminilml6v2_retriever_api
from backend.bm25 import bm25_retriever_api
from backend.settings import solu_gen_controller_settings

try:
    from backend.bm25.preload_loader import load_bm25_preload_modules
    from backend.miniLlm.preload_loader import load_embedding_preload_modules
    
    load_bm25_preload_modules()
    load_embedding_preload_modules()
    log.info("Preload modules loaded")
except Exception as e:
    log.warning(f"Preload failed: {e}")

@asynccontextmanager
async def lifespan(app: FastAPI):
    start_scheduler()
    yield
    stop_scheduler()

app_name = "solu-gen-controller"
app = FastAPI(summary=app_name, docs_url=None, redoc_url=None, lifespan=lifespan)
api_prefix = '/solu'

os.environ["NO_PROXY"] = "localhost,127.0.0.1,10.163.233.107,10.163.233.54"

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 允许所有源（生产环境建议指定具体域名）
    allow_credentials=True,
    allow_methods=["*"],  # 允许所有 HTTP 方法
    allow_headers=["*"],  # 允许所有请求头:ml-citation{ref="1,2" data="citationList"}
    )

# 挂载静态文件和模板
if os.name == 'nt':
    app.mount("/assets", StaticFiles(directory="static/assets"), name="assets")
    templates = Jinja2Templates(directory="static")
elif os.name == 'posix':
    app.mount("/assets", StaticFiles(directory="api/static/assets"), name="assets")
    templates = Jinja2Templates(directory="./api/static")


@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    """主页面路由"""
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/plantuml", response_class=HTMLResponse)
async def plantuml_page(request: Request):
    """PlantUML Agent 页面"""
    return templates.TemplateResponse("plantuml.html", {"request": request})

# 请求参数校验异常处理
@app.exception_handler(RequestValidationError)
async def request_validation_exception_handler(request, exc):
    log.error_log(f'Request validation error: {exc}')
    return JSONResponse(
        status_code=422,
        content=exc.errors(),
    )

# search api
app.include_router(search.router, prefix=api_prefix)
app.include_router(stats.router, prefix=api_prefix)
app.include_router(auth.router, prefix=api_prefix)
app.include_router(kirocli.router, prefix=api_prefix)
app.include_router(stream.router, prefix=api_prefix)
app.include_router(markdown.router, prefix=api_prefix)
app.include_router(agents.router, prefix=api_prefix)  # Agents 服务
app.include_router(ericai.router, prefix=api_prefix)  # EricAI 服务
app.include_router(terminal.router, prefix=api_prefix)  # Web Terminal
app.include_router(http_server.router, prefix=api_prefix)  # File upload/download
app.include_router(allminilml6v2_retriever_api.router, prefix=api_prefix)
app.include_router(bm25_retriever_api.router, prefix=api_prefix)
app.include_router(tools.router, prefix=api_prefix)
app.include_router(notification.router, prefix=api_prefix)
app.include_router(git_pull.router, prefix=api_prefix)
app.include_router(kirocli_telemetry.router, prefix=api_prefix)
app.include_router(moshellAgent.router, prefix=api_prefix)
app.include_router(email.router, prefix=api_prefix)
app.include_router(ltejiokanban.router, prefix=api_prefix)

parser = argparse.ArgumentParser (description=' ')
parser.add_argument ('--port', type=int, default=5000, help=' service port, default 5000')
args = parser.parse_args ()

solu_gen_controller_settings.server_port = args.port

config = Config (
app="main:app",
host="127.0.0.1" if platform.system () == "Windows" else "0.0.0.0",
port=args.port,
reload=True
)

async def main():
    server = Server(config)
    await server.serve()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass
