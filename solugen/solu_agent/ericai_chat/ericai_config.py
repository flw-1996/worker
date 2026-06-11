# EricAI配置文件
# 修改这里的配置来控制是否使用EricAI，无需修改环境变量

# EricAI开关配置
USE_ERICAI = True  # 设置为True启用EricAI，False使用Ollama

# EricAI模型配置
# deepseek-ai/DeepSeek-V3.2
# Qwen/Qwen2.5-14B-Instruct-1M
# Qwen/Qwen3-Coder-480B-A35B-Instruct-FP8
# openai/gpt-oss-120b
# Qwen/Qwen2.5-32B-Instruct
# Qwen/Qwen3-32B
# Qwen/Qwen2.5-32B-Instruct
ERICAI_LLM_MODEL = "tag:fast"
ERICAI_EMBEDDING_MODEL = "BAAI/bge-m3/heavy"