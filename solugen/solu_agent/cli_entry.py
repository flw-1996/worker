from promptflow.core import tool
import os,sys,re,importlib
from typing import Optional
try:
    from agent_cache import agent_cache
except ImportError:
    from solu_agent.agent_cache import agent_cache

# 添加当前目录到sys.path以确保能正确导入agent模块
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.append(current_dir)

# 添加父目录到sys.path以导入common模块
parent_dir = os.path.dirname(current_dir)
if parent_dir not in sys.path:
    sys.path.append(parent_dir)

# 设置EricAI提供者
from ericai_chat.ericai_setup import setup_ericai
setup_ericai()

# agent name and module/class map
AGENT_REGISTRY = {
    "mum": {"module": "agent_mum.run", "class": "MumAgent"},
    "3gpp": {"module": "agent_3gpp.run", "class": "Agent3GPP"},
    "realbox": {"module": "agent_realbox.run", "class": "RealboxAgent"},
    "isac": {"module": "agent_isac.run", "class": "AgentISAC"},
    #"capacity": {"module": "agent_capacity.run", "class": "CapacityAgent"},
    "ppt": {"module": "agent_ppt.run", "class": "AgentPPT"},
    "moshell":{"module": "agent_moshell.run", "class": "AgentMoshell"},
    #"test": {"module": "agent_simple_test", "class": "SimpleTestAgent"},
    #"mcg": {"module": "agent_mcg.run_prompt", "class": "AgentMCG"},
}

def convert_chat_history(chat_history: list) -> list:
    """
    转换chat_history格式为agent期望的格式
    """
    if not chat_history:
        return []

    converted = []
    for msg in chat_history:
        if isinstance(msg, dict) and 'inputs' in msg and 'outputs' in msg:
            question = msg['inputs'].get('question', '')
            answer = msg['outputs'].get('answer', '')
            _, cleaned_question = extract_agent_type(question)
            converted.extend([
                {"type": "human", "human": cleaned_question},
                {"type": "ai", "ai": answer}
            ])
    return converted

def extract_agent_type(question: str) -> tuple:
    """
    从问题中提取@agent_type, 返回(agent_type, cleaned_question)
    """
    # 匹配@agent_type模式
    pattern = r'@(\w+)'
    match = re.search(pattern, question)

    if match:
        agent_type = match.group(1)
        cleaned_question = re.sub(pattern, '', question).strip()
        return agent_type, cleaned_question
    return "3gpp", question

def _process_internal(question: str, llm: str = "Qwen/Qwen2.5-32B-Instruct", chat_history: list = None) -> dict:
    # 提取代理类型和清理问题
    agent_type, cleaned_question = extract_agent_type(question)

    if agent_type not in AGENT_REGISTRY:
        return {"answer": f"Unknown Agent type: {agent_type}", "status": "error"}

    print("✅ Using solugen_outside.json configuration")

    try:

        converted_history = convert_chat_history(chat_history or [])
        agent_instance = agent_cache.get_agent(agent_type)

        if agent_instance is None:
            print(f"Loading agent {agent_type} for the first time...")
            agent_info = AGENT_REGISTRY[agent_type]
            module = importlib.import_module(agent_info["module"])
            agent_class = getattr(module, agent_info["class"])
            agent_instance = agent_class()
            agent_cache.set_agent(agent_type, agent_instance)
            print(f"Agent {agent_type} loaded and cached successfully")
        else:
            print(f"Using cached agent {agent_type}")

        result = agent_instance.run(question=cleaned_question, llm=llm, chat_history=converted_history)

        return {
            "answer": result.get("answer", ""),
            "status": "success"
        }
    except Exception as e:
        return {"answer": f"Fail to call agent: {str(e)}", "status": "error"}

@tool
def call_agent(question: str, llm: str, chat_history: list = None) -> dict:
    return _process_internal(question, llm, chat_history or [])
