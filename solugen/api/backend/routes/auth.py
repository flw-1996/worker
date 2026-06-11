import json
import base64
from fastapi import APIRouter, Request
from fastapi.responses import RedirectResponse
import requests
import urllib.parse
import os
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), '..', 'config', '.env'))

from backend.common.db_util import DatabaseManager
from backend.common.handle_exceptions_decorator import handle_exceptions
from backend.entity.base.Log import log
from backend.entity.base.Result import Result
from backend.settings import sg_mysql_settings
from backend.vo.auth import ReqVo
from backend.service.AuthService import AuthService

router = APIRouter(prefix="/auth", tags=["Auth"])

auth_service = AuthService(db_managers=[DatabaseManager(sg_mysql_settings)])

CLIENT_ID = os.getenv("AZURE_CLIENT_ID")
TENANT_ID = os.getenv("AZURE_TENANT_ID")
CLIENT_SECRET = os.getenv("AZURE_CLIENT_SECRET")
SCOPE = ["User.Read"]
AUTHORIZE_URL = f"https://login.microsoftonline.com/{TENANT_ID}/oauth2/v2.0/authorize"
TOKEN_URL = f"https://login.microsoftonline.com/{TENANT_ID}/oauth2/v2.0/token"
USER_INFO_URL = "https://graph.microsoft.com/v1.0/me"

FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:5000")

def get_redirect_uri(request: Request) -> str:
    origin = request.headers.get("origin") or request.headers.get("referer")
    
    if origin:
        if "localhost:5173" in origin:
            return "http://localhost:5173/solu/auth/azure/callback"
        elif "localhost:5000" in origin:
            return "http://localhost:5000/solu/auth/azure/callback"
        elif "solugen.cnbj.gic.ericsson.se" in origin:
            return "https://solugen.cnbj.gic.ericsson.se/solu/auth/azure/callback"
    
    return "http://localhost:5000/solu/auth/azure/callback"

def get_frontend_origin(request: Request) -> str:
    x_forwarded_host = request.headers.get("x-forwarded-host")
    x_forwarded_proto = request.headers.get("x-forwarded-proto") or "http"
    x_real_ip = request.headers.get("x-real-ip")
    
    if x_forwarded_host and "solugen.cnbj.gic.ericsson.se" in x_forwarded_host:
        return f"{x_forwarded_proto}://{x_forwarded_host}"

    if x_forwarded_host and "5173" in x_forwarded_host:
        return f"{x_forwarded_proto}://{x_forwarded_host}"
    
    referer = request.headers.get("referer")
    if referer:
        if "solugen.cnbj.gic.ericsson.se" in referer:
            return "https://solugen.cnbj.gic.ericsson.se"
        elif "localhost:5173" in referer:
            return "http://localhost:5173"
        elif "localhost:5000" in referer:
            return "http://localhost:5000"
    
    origin = request.headers.get("origin")
    if origin:
        if "solugen.cnbj.gic.ericsson.se" in origin:
            return "https://solugen.cnbj.gic.ericsson.se"
        elif "localhost:5173" in origin:
            return "http://localhost:5173"
        elif "localhost:5000" in origin:
            return "http://localhost:5000"
    
    host = request.headers.get("host")
    if host:
        if "solugen.cnbj.gic.ericsson.se" in host:
            return "https://solugen.cnbj.gic.ericsson.se"
        elif "5000" in host:
            return "http://localhost:5000"
        elif "5173" in host:
            return "http://localhost:5173"

    return "http://localhost:5000"

@router.get('/')
@handle_exceptions
def auth_root(request: Request):
    code = request.query_params.get('code')
    session_state = request.query_params.get('session_state')
    
    if code and session_state:
        return azure_callback_handler(request)
    
    return Result.ok({'message': 'Auth root endpoint working', 'url': str(request.url)})

@router.get('/azure/login-url')
@handle_exceptions
def get_azure_login_url(request: Request):
    redirect_uri = get_redirect_uri(request)
    prompt = request.query_params.get('prompt', 'none')
    
    params = {
        'client_id': CLIENT_ID,
        'response_type': 'code',
        'redirect_uri': redirect_uri,
        'scope': ' '.join(SCOPE),
        'response_mode': 'query',
        'prompt': prompt,
        'state': base64.b64encode(json.dumps({'origin': redirect_uri.rsplit('/solu/', 1)[0]}).encode()).decode()
    }
    
    auth_url = f"{AUTHORIZE_URL}?{urllib.parse.urlencode(params)}"
    return Result.ok({'login_url': auth_url})

@router.get('/azure/callback')
@handle_exceptions
def azure_callback(request: Request):
    """Azure回调端点"""
    return azure_callback_handler(request)

@router.api_route('/{path:path}', methods=['GET'])
@handle_exceptions
def catch_azure_callback(request: Request, path: str):
    code = request.query_params.get('code')
    session_state = request.query_params.get('session_state')
    
    if code and session_state:
        return azure_callback_handler(request)
    
    from fastapi import HTTPException
    raise HTTPException(status_code=404, detail="Not found")

def azure_callback_handler(request: Request):
    code = request.query_params.get('code')
    error = request.query_params.get('error')
    error_description = request.query_params.get('error_description')
    
    frontend_origin = get_frontend_origin(request)
    # 从state参数恢复授权请求时的来源，确保redirect_uri和重定向目标一致
    state = request.query_params.get('state')
    if state:
        try:
            state_data = json.loads(base64.b64decode(state))
            frontend_origin = state_data.get('origin', frontend_origin)
        except Exception:
            pass
    
    if not code:
        # 静默登录失败时，fallback 到 select_account 直接跳转 Azure
        if error in ('login_required', 'interaction_required', 'consent_required'):
            redirect_uri = f"{frontend_origin}/solu/auth/azure/callback"
            params = {
                'client_id': CLIENT_ID,
                'response_type': 'code',
                'redirect_uri': redirect_uri,
                'scope': ' '.join(SCOPE),
                'response_mode': 'query',
                'prompt': 'select_account',
                'state': base64.b64encode(json.dumps({'origin': frontend_origin}).encode()).decode()
            }
            fallback_url = f"{AUTHORIZE_URL}?{urllib.parse.urlencode(params)}"
            return RedirectResponse(url=fallback_url)
        error_msg = f"authorization_failed_{error}" if error else "authorization_failed"
        redirect_url = f"{frontend_origin}/#/?error={error_msg}"
        return RedirectResponse(url=redirect_url)
    
    # redirect_uri必须和授权请求时一致
    # 开发环境: 前端5173代理到后端5000，授权时origin是5173，回调时可能直接到5000
    # 生产环境: 统一域名，不存在此问题
    redirect_uri = f"{frontend_origin}/solu/auth/azure/callback"
    
    log.info(f"[SSO] Token exchange redirect_uri: {redirect_uri}, frontend_origin: {frontend_origin}")
    
    # Token交换
    token_data = {
        'client_id': CLIENT_ID,
        'client_secret': CLIENT_SECRET,
        'code': code,
        'grant_type': 'authorization_code',
        'redirect_uri': redirect_uri
    }
    
    token_response = requests.post(TOKEN_URL, data=token_data)
    
    if token_response.status_code != 200:
        log.error(f"[SSO] Token exchange failed: status={token_response.status_code}, body={token_response.text}, redirect_uri={redirect_uri}")
        redirect_url = f"{frontend_origin}/#/?error=token_failed"
        return RedirectResponse(url=redirect_url)
    
    token_info = token_response.json()
    access_token = token_info.get('access_token')
    
    headers = {'Authorization': f'Bearer {access_token}'}
    user_response = requests.get(USER_INFO_URL, headers=headers)
    
    if user_response.status_code != 200:
        redirect_url = f"{frontend_origin}/#/?error=user_info_failed"
        return RedirectResponse(url=redirect_url)
    
    user_info = user_response.json()

    onprem_url = "https://graph.microsoft.com/v1.0/me?$select=onPremisesExtensionAttributes"
    onprem_response = requests.get(onprem_url, headers=headers)
    onprem_attrs = onprem_response.json() if onprem_response.status_code == 200 else {}

    eid = onprem_attrs.get('onPremisesExtensionAttributes', {}).get('extensionAttribute7')
    if eid:
        eid = eid.lower()
    
    sso_data = {
        'email': user_info.get('mail') or user_info.get('userPrincipalName'),
        'name': user_info.get('displayName'),
        'id': user_info.get('id'),
        'jobTitle': user_info.get('jobTitle'),
        'department': user_info.get('department'),
        'employeeId': user_info.get('employeeId'),
        'eid': eid,
        'token': access_token,
        'status': 1
    }
    
    user_data_encoded = base64.b64encode(json.dumps(sso_data).encode()).decode()
    encoded_data = urllib.parse.quote(user_data_encoded, safe='')
    
    final_redirect_url = f"{frontend_origin}/#/?sso_success=true&data={encoded_data}"
    
    # 统一使用HTML重定向
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Redirecting...</title>
        <meta http-equiv="refresh" content="0;url={final_redirect_url}">
    </head>
    <body>
        <script>window.location.replace("{final_redirect_url}");</script>
        <p>Redirecting to dashboard...</p>
    </body>
    </html>
    """
    from fastapi.responses import HTMLResponse
    return HTMLResponse(content=html_content)

@router.post('/sso/login', response_model=Result)
@handle_exceptions
def sso_login(req: ReqVo.AuthSSOLogin):
    log.debug(f"Received SSO login request: {req}")
    data = auth_service.sso_login(req)
    return Result.ok(data)

@router.post(f'/login', response_model=Result)
@handle_exceptions
def login(req: ReqVo.AuthLogin):
    log.debug(f"Received request: {req}")
    data = auth_service.login(req)
    return Result.ok(data)

@router.post(f'/register', response_model=Result)
@handle_exceptions
def register(req: ReqVo.AuthRegister):
    log.debug(f"Received request: {req}")
    data = auth_service.register(req)
    return Result.ok(data)

@router.post(f'/logout', response_model=Result)
@handle_exceptions
def logout(req: ReqVo.AuthLogout):
    log.debug(f"Received request: {req}")
    data = auth_service.logout(req)
    return Result.ok(data)
