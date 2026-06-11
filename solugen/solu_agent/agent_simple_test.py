"""
简化的测试Agent - 不依赖外部服务
"""
import os
from typing import List, Dict, Any

class SimpleTestAgent:
    """简化的测试Agent，用于验证EricAI集成"""

    def __init__(self):
        self.name = "SimpleTest"

    def run(self, question: str, chat_history: List[Dict] = None) -> Dict[str, Any]:
        """运行简化的Agent逻辑"""

        # 检查是否启用了EricAI
        try:
            from ericai_chat.ericai_config import USE_ERICAI, ERICAI_LLM_MODEL
            use_ericai = USE_ERICAI
            ericai_model = ERICAI_LLM_MODEL  # 不需要移除前缀，因为配置中已经不包含 EricAI/
        except ImportError:
            # 如果配置文件不存在，回退到环境变量
            use_ericai = os.getenv("SOLUGEN_USE_ERICAI", "false").lower() == "true"
            ericai_model = os.getenv("SOLUGEN_ERICAI_MODEL", "Qwen/Qwen2.5-32B-Instruct").replace("EricAI/", "")

        if use_ericai:
            try:
                import litellm

                # 检查EricAI提供者是否注册
                provider_registered = False
                if hasattr(litellm, 'custom_provider_map') and litellm.custom_provider_map:
                    provider_registered = any(p.get('provider') == 'EricAI' for p in litellm.custom_provider_map)
                elif hasattr(litellm, '_lazy_module') and hasattr(litellm._lazy_module, 'custom_provider_map'):
                    if litellm._lazy_module.custom_provider_map:
                        provider_registered = any(p.get('provider') == 'EricAI' for p in litellm._lazy_module.custom_provider_map)

                if not provider_registered:
                    return {
                        "answer": "EricAI提供者未正确注册。请检查ericai_setup.py中的注册逻辑。",
                        "status": "error",
                        "provider": "registration_failed",
                        "sources": []
                    }

                # 构建消息
                messages = [
                    {"role": "system", "content": "你是一个专业的AI助手。"},
                    {"role": "user", "content": question}
                ]

                response = litellm.completion(
                    model=f"EricAI/{ericai_model}",
                    messages=messages,
                    temperature=0.1
                )

                answer = response.choices[0].message.content

                return {
                    "answer": f"{answer}",
                    "status": "success",
                    "provider": "EricAI",
                    "model": ericai_model,
                    "sources": []
                }

            except Exception as e:
                return {
                    "answer": f"EricAI调用失败: {str(e)}。使用默认回复。",
                    "status": "error",
                    "provider": "fallback",
                    "error": str(e),
                    "sources": []
                }
        else:
            # 使用默认回复
            return {
                "answer": f"这是一个测试回复。您的问题是: {question}。EricAI未启用，请在ericai_chat/ericai_config.py中设置USE_ERICAI=True来启用。",
                "status": "success",
                "provider": "default",
                "sources": []
            }

    def introduction(self) -> str:
        """Agent介绍"""
        return "这是一个简化的测试Agent，用于验证EricAI集成功能。"

# 测试函数
def test_simple_agent():
    """测试简化Agent"""
    agent = SimpleTestAgent()

    print("=== 测试简化Agent ===")
    result = agent.run("什么是人工智能？")
    print(f"问题: 什么是人工智能？")
    print(f"回答: {result['answer']}")
    print(f"状态: {result['status']}")
    print(f"提供者: {result.get('provider', 'unknown')}")

    return result

if __name__ == "__main__":
    test_simple_agent()