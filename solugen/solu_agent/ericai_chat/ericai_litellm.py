import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from litellm import LiteLLM_Params, completion
from litellm.llms.custom_llm import CustomLLM, CustomLLMError

from ericai import AsyncEricAI, EricAI

import httpx

from typing import Any, AsyncIterator, Callable, Iterator, Optional, Union, Tuple, Dict, List

from litellm.llms.custom_httpx.http_handler import AsyncHTTPHandler, HTTPHandler
from litellm.types.utils import GenericStreamingChunk
from litellm.types.utils import ModelResponse
from litellm.litellm_core_utils.streaming_handler import CustomStreamWrapper


class EricAILiteLLM(CustomLLM):
    def __init__(self):
        self.async_client = AsyncEricAI()
        self.sync_client = EricAI()
    
    def embedding(
        self,
        model: str,
        input: list,
        api_base: str = None,
        api_key: str = None,
        **kwargs
    ):
        """Handle embedding requests"""
        try:
            response = self.sync_client.embeddings.create(
                model=model,
                input=input
            )
            return response
        except Exception as e:
            from litellm.llms.custom_llm import CustomLLMError
            raise CustomLLMError(status_code=500, message=f"EricAI embedding error: {str(e)}")

    async def astreaming(
        self,
        model: str,
        messages: List[Any],
        api_base: str,
        custom_prompt_dict: Dict[str,str],
        model_response: ModelResponse,
        print_verbose: Optional[Any],
        encoding,
        api_key:Optional[str],
        logging_obj,
        optional_params: Dict[str,Any],
        acompletion=None,
        litellm_params=None,
        logger_fn:Optional[Any]=None,
        headers:Dict[str,str]={},
        timeout: Optional[Union[float, httpx.Timeout]] = None,
        client: Optional[AsyncHTTPHandler] = None,
    ) -> AsyncIterator[GenericStreamingChunk]:
        
        stream_response = await self.async_client.chat.completions.create(
                                    model=model, messages=messages, stream=True
                                    )

        headers = dict(stream_response.response.headers)
        
        async for chunk in stream_response:
            content = chunk.choices[0].delta.content
            if content is None and chunk.choices[0].delta.reasoning_content is None:
                continue
            
            schunk = GenericStreamingChunk(
                text=content if content else "",
                tool_use=None,
                is_finished=False,
                finish_reason="streaming",
                usage=None,
                index=0,
                provider_specific_fields=None
            )
            yield schunk

    def completion(
        self,
        model: str,
        messages: list,
        api_base: str,
        custom_prompt_dict: dict,
        model_response: ModelResponse,
        print_verbose: Callable,
        encoding,
        api_key,
        logging_obj,
        optional_params: dict,
        acompletion=None,
        litellm_params=None,
        logger_fn=None,
        headers={},
        timeout: Optional[Union[float, httpx.Timeout]] = None,
        client: Optional[HTTPHandler] = None,
    ) -> Union[ModelResponse, "CustomStreamWrapper"]:
        
        response = self.sync_client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=optional_params.get("temperature", 0),
            # max_tokens=optional_params.get("max_tokens", 0),
        )
        return response

    def streaming(
        self,
        model: str,
        messages: List[Any],
        api_base: str,
        custom_prompt_dict: Dict[str,str],
        model_response: ModelResponse,
        print_verbose: Optional[Any],
        encoding,
        api_key:Optional[str],
        logging_obj,
        optional_params: Dict[str,Any],
        acompletion=None,
        litellm_params=None,
        logger_fn:Optional[Any]=None,
        headers:Dict[str,str]={},
        timeout: Optional[Union[float, httpx.Timeout]] = None,
        client: Optional[AsyncHTTPHandler] = None,
    ) -> Iterator[GenericStreamingChunk]:
        
        stream_response = self.sync_client.chat.completions.create(model=model, messages=messages, stream=True)

        headers = dict(stream_response.response.headers)

        for chunk in stream_response:
            if chunk.choices[0].delta.content is None and chunk.choices[0].delta.reasoning_content is None:
                continue
            schunk = GenericStreamingChunk( text=chunk.choices[0].delta.content, tool_use=None, is_finished=False, finish_reason="streaming", usage=None, index=0, provider_specific_fields=None)

            yield schunk

ericai_litellm = EricAILiteLLM()