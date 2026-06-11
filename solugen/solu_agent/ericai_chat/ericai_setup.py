"""
EricAI设置模块 - 用于PromptFlow环境
"""
import os
import sys

# 添加父目录到路径
parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if parent_dir not in sys.path:
    sys.path.append(parent_dir)

_ericai_registered = False

def setup_ericai():
    """全局EricAI设置函数，确保只注册一次"""
    global _ericai_registered
    
    if _ericai_registered:
        return
        
    # 导入配置
    try:
        from .ericai_config import USE_ERICAI
        use_ericai = USE_ERICAI
    except ImportError:
        # 如果配置文件不存在，回退到环境变量
        use_ericai = os.getenv("SOLUGEN_USE_ERICAI", "false").lower() == "true"
    
    if use_ericai:
        try:
            import litellm
            
            # 兼容不同版本的litellm
            if hasattr(litellm, '_load_litellm'):
                litellm._load_litellm()
            
            # 确保能找到common模块
            current_dir = os.path.dirname(os.path.abspath(__file__))
            project_root = os.path.dirname(current_dir)
            if project_root not in sys.path:
                sys.path.insert(0, project_root)
            
            # 使用本地ericai_chat
            try:
                from ericai_chat.ericai_litellm import ericai_litellm
                print("Successfully imported ericai_litellm from ericai_chat")
            except ImportError as e:
                print(f"Failed to import ericai_litellm: {e}")
                return
            
            # 尝试多种注册方式
            registered = False
            
            # 方式1: 直接设置custom_provider_map
            if hasattr(litellm, 'custom_provider_map'):
                litellm.custom_provider_map = [
                    {"provider": "EricAI", "custom_handler": ericai_litellm}
                ]
                registered = True
                print("EricAI registered via litellm.custom_provider_map")
            
            # 方式2: 通过_lazy_module
            elif hasattr(litellm, '_lazy_module') and hasattr(litellm._lazy_module, 'custom_provider_map'):
                litellm._lazy_module.custom_provider_map = [
                    {"provider": "EricAI", "custom_handler": ericai_litellm}
                ]
                registered = True
                print("EricAI registered via _lazy_module.custom_provider_map")
            
            # 方式3: 尝试register_model函数
            elif hasattr(litellm, 'register_model'):
                litellm.register_model({
                    "provider": "EricAI", 
                    "custom_handler": ericai_litellm
                })
                registered = True
                print("EricAI registered via register_model")
            
            if not registered:
                print("Warning: Unable to register EricAI provider - unsupported litellm version")
                print(f"LiteLLM version: {getattr(litellm, '__version__', 'unknown')}")
                print(f"Available attributes: {[attr for attr in dir(litellm) if 'custom' in attr.lower() or 'provider' in attr.lower()]}")
                return
                
            _ericai_registered = True
            print("EricAI provider registered successfully")
        except Exception as e:
            print(f"Failed to register EricAI provider: {e}")
    else:
        print("EricAI not enabled (SOLUGEN_USE_ERICAI=false)")