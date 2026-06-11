import asyncio
from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from typing import List, Dict, Any, Optional

from backend.common.handle_exceptions_decorator import handle_exceptions
from backend.entity.base.Log import log
from backend.entity.base.Result import Result

router = APIRouter(prefix="/ericai", tags=["EricAI"])


class _EricAIService:
    _instance: Optional['_EricAIService'] = None
    _lock = asyncio.Lock()
    _initialized = False
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        if not hasattr(self, 'async_client'):
            self.async_client = None
            self.sync_client = None
    
    async def initialize(self):
        if self._initialized:
            return
        
        async with self._lock:
            if self._initialized:
                return
            
            try:
                from ericai import AsyncEricAI, EricAI
                
                self.async_client = AsyncEricAI()
                self.sync_client = EricAI()
                
                _EricAIService._initialized = True
                log.info("EricAI service initialized successfully")
            except Exception as e:
                log.error(f"Failed to initialize EricAI service: {e}")
                raise
    
    async def chat_completion(self, model: str, messages: list, stream: bool = False, **kwargs):
        if not self._initialized:
            await self.initialize()
        
        try:
            result = await self.async_client.chat.completions.create(
                model=model,
                messages=messages,
                stream=stream,
                **kwargs
            )
            return result
        except Exception as e:
            log.error(f"EricAI chat completion error: {e}")
            raise
    
    async def get_models(self):
        if not self._initialized:
            await self.initialize()
        
        try:
            return self.sync_client.models.list()
        except Exception as e:
            log.error(f"Failed to get EricAI models: {e}")
            raise


_ericai_service: Optional[_EricAIService] = None
_init_lock = asyncio.Lock()


async def _get_ericai_service() -> _EricAIService:
    global _ericai_service
    
    if _ericai_service is None:
        async with _init_lock:
            if _ericai_service is None:
                _ericai_service = _EricAIService()
                await _ericai_service.initialize()
    elif not _ericai_service._initialized:
        await _ericai_service.initialize()
    
    return _ericai_service


class ChatRequest(BaseModel):
    model: str
    messages: List[Dict[str, Any]]
    stream: bool = False
    temperature: Optional[float] = None
    max_tokens: Optional[int] = None


@router.post('/chat')
@handle_exceptions
async def chat(req: ChatRequest):
    service = await _get_ericai_service()
    
    kwargs = {}
    if req.temperature is not None:
        kwargs['temperature'] = req.temperature
    if req.max_tokens is not None:
        kwargs['max_tokens'] = req.max_tokens
    
    if req.stream:
        async def generate():
            response = await service.chat_completion(
                model=req.model,
                messages=req.messages,
                stream=True,
                **kwargs
            )
            async for chunk in response:
                if chunk.choices[0].delta.content:
                    yield chunk.choices[0].delta.content
        
        return StreamingResponse(generate(), media_type="text/plain")
    else:
        response = await service.chat_completion(
            model=req.model,
            messages=req.messages,
            stream=False,
            **kwargs
        )
        return Result.ok({
            "content": response.choices[0].message.content,
            "model": response.model,
            "usage": response.usage.model_dump() if response.usage else None
        })


@router.get('/models')
@handle_exceptions
async def get_models():
    log.debug("EricAI get models request")
    service = await _get_ericai_service()
    models = await service.get_models()
    return Result.ok([model.model_dump() for model in models.data])
