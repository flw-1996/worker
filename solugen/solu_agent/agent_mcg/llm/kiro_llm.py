#!/usr/bin/env python3
import requests
import re
import html
import time
from typing import Optional

# kiro-cli login --license pro --identity-provider https://d-9367077c28.awsapps.com/start --region eu-west-1 --use-device-flow
class KiroLLM:
    
    def __init__(
        self,
        base_url: str,
        model: Optional[str] = "claude-sonnet-4.5",  # claude-sonnet-4.5, claude-sonnet-4, claude-haiku-4.5
        agent: str = "mcg-agent",
        timeout: int = 120,
        stream: bool = False,
    ):
        self.base_url = base_url.rstrip('/')
        self.model = model
        self.agent = agent
        self.timeout = timeout
        self.stream = stream
        print(f"[Kirocli] Initialized with URL: {self.base_url}, model: {self.model}, agent: {self.agent}")
    
    def invoke(self, prompt) -> str:
        if self.stream:
            return ''.join(self._invoke_stream(prompt))
        
        try:
            if hasattr(prompt, 'to_string'):
                prompt_text = prompt.to_string()
            elif hasattr(prompt, 'text'):
                prompt_text = prompt.text
            else:
                prompt_text = str(prompt)
            
            payload = {
                "message": prompt_text,
                "stream": False
            }
            
            if self.model:
                payload["model"] = self.model

            if self.agent:
                payload["agent"] = self.agent
            
            if self.timeout:
                payload["timeout"] = self.timeout

            url = f"{self.base_url}/kirocli/chat"
            response = requests.post(
                url,
                json=payload,
                timeout=self.timeout + 5
            )
            
            if response.status_code != 200:
                raise RuntimeError(f"Kirocli API error: {response.status_code} - {response.text}")
            
            try:
                result = response.json()
            except ValueError as e:
                raise RuntimeError(f"Invalid JSON response from API. Status: {response.status_code}, Body: {response.text[:200]}")
            
            output = result.get('response', '')
            if not output:
                raise RuntimeError(f"Empty response from API. Full response: {result}")

            output = self._clean_ansi_codes(output)
            output = html.unescape(output)
            
            return output
            
        except requests.exceptions.Timeout:
            raise RuntimeError(f"Kirocli request timeout after {self.timeout}s")
        except requests.exceptions.RequestException as e:
            raise RuntimeError(f"Kirocli API request failed: {str(e)}")
        except RuntimeError:
            raise
        except Exception as e:
            raise RuntimeError(f"Kirocli invocation failed: {str(e)}")
    
    def _invoke_stream(self, prompt):
        """Generator version for streaming"""
        if hasattr(prompt, 'to_string'):
            prompt_text = prompt.to_string()
        elif hasattr(prompt, 'text'):
            prompt_text = prompt.text
        else:
            prompt_text = str(prompt)
        
        payload = {
            "message": prompt_text,
            "stream": True
        }
        
        if self.model:
            payload["model"] = self.model
        if self.agent:
            payload["agent"] = self.agent
        if self.timeout:
            payload["timeout"] = self.timeout
        url = f"{self.base_url}/kirocli/chat"
        try:
            response = requests.post(
                url,
                json=payload,
                stream=True,
                timeout=self.timeout + 5
            )
            
            if response.status_code != 200:
                error_msg = f"Error: Kirocli API returned {response.status_code} - {response.text[:200]}"
                print(f"[Kirocli] {error_msg}")
                yield error_msg
                return
            
            chunk_count = 0
            for chunk in response.iter_content(chunk_size=100, decode_unicode=True):
                if chunk:
                    chunk_count += 1
                    cleaned = self._clean_ansi_codes(chunk)
                    cleaned = html.unescape(cleaned)
                    yield cleaned
            
            if chunk_count == 0:
                yield "Error: No response received from Kirocli"
                    
        except requests.exceptions.ConnectionError as e:
            error_msg = f"Error: Cannot connect to Kirocli service at {url}. Is the service running? ({str(e)})"
            print(f"[Kirocli] {error_msg}")
            yield error_msg
        except requests.exceptions.Timeout:
            error_msg = f"Error: Request timeout after {self.timeout}s"
            print(f"[Kirocli] {error_msg}")
            yield error_msg
        except requests.exceptions.RequestException as e:
            error_msg = f"Error: API request failed: {str(e)}"
            print(f"[Kirocli] {error_msg}")
            yield error_msg
        except Exception as e:
            error_msg = f"Error: Unexpected error: {str(e)}"
            print(f"[Kirocli] {error_msg}")
            yield error_msg
    
    def _clean_ansi_codes(self, text: str) -> str:
        text = re.sub(r'\x1b\[1m(.*?)\x1b\[22m', r'**\1**', text)
        ansi_escape = re.compile(r'\x1B(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])')
        return ansi_escape.sub('', text)
    
    def _remove_prefix_symbols(self, text: str) -> str:
        lines = text.split('\n')
        cleaned_lines = []
        for line in lines:
            cleaned = re.sub(r'^[│|>]\s*', '', line)
            cleaned = re.sub(r'^&gt;\s*', '', cleaned)
            cleaned_lines.append(cleaned)
        return '\n'.join(cleaned_lines)
    
    def __call__(self, prompt: str) -> str:
        return self.invoke(prompt)
