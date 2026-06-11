from promptflow.core import tool
from concurrent.futures import ThreadPoolExecutor, TimeoutError as FuturesTimeoutError
from functools import lru_cache
import importlib
import os
import sys
import threading
import time

current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.append(current_dir)

parent_dir = os.path.dirname(current_dir)
if parent_dir not in sys.path:
    sys.path.append(parent_dir)

# 设置EricAI提供者
from ericai_chat.ericai_setup import setup_ericai
setup_ericai()

# agent name and module/class map
AGENT_REGISTRY = {
    #"mum": {"module": "agent_mum.run", "class": "MumAgent"},
    "3gpp": {"module": "agent_3gpp.run", "class": "Agent3GPP"},
    "realbox": {"module": "agent_realbox.run", "class": "RealboxAgent"},
    "isac": {"module": "agent_isac.run", "class": "AgentISAC"},
    "mkr": {"module": "agent_moshell.run", "class": "AgentMoshell"},
    #"mcg": {"module": "agent_mcg.run_kirocli_agent", "class": "AgentMCG"},
}

PRELOADED_AGENTS = {}

request_lock = threading.Lock()
active_main_requests = {}

def preload_agents():
    print("✅ Using solugen_outside.json configuration")

    for name in AGENT_REGISTRY:
        try:
            agent_info = AGENT_REGISTRY[name]
            module = importlib.import_module(agent_info["module"])
            agent_class = getattr(module, agent_info["class"])
            PRELOADED_AGENTS[name] = agent_class()
            print(f"✅ Agent {name} preload successfully")
        except Exception as e:
            print(f"❌ Failed to preload agent {name}: {str(e)}")

preload_agents()



def process(question: str, agent: str = "mum", llm: str = None, chat_history: list = None, mkr_mode: str = None) -> dict:
    return _process_internal(question, agent, llm, "Main", chat_history or [], mkr_mode=mkr_mode)

def _process_internal(question: str, agent: str = "mum", llm: str = None, question_type: str = "Main", chat_history: list = None, mkr_mode: str = None) -> dict:

    session_id = id(chat_history) if chat_history else id(threading.current_thread())

    if question_type == "Association":
        with request_lock:
            if session_id in active_main_requests and active_main_requests[session_id]:
                print(f"[PRIORITY] Associative question waiting for session {session_id}...")
        while True:
            with request_lock:
                if session_id not in active_main_requests or not active_main_requests[session_id]:
                    break
            time.sleep(0.5)
    else:
        request_id = id(threading.current_thread())
        with request_lock:
            if session_id not in active_main_requests:
                active_main_requests[session_id] = set()
            active_main_requests[session_id].add(request_id)

    if agent not in AGENT_REGISTRY:
        return {"answer": f"❌ Unknown Agent name: {agent}", "status": "error"}

    try:
        if agent in PRELOADED_AGENTS:
            agent_instance = PRELOADED_AGENTS[agent]
        else:
            agent_info = AGENT_REGISTRY[agent]
            module = importlib.import_module(agent_info["module"])
            agent_class = getattr(module, agent_info["class"])
            agent_instance = agent_class()

        with ThreadPoolExecutor(max_workers=1) as executor:
            future = executor.submit(agent_instance.run, question, llm, chat_history or [], mkr_mode)
            try:
                result = future.result(timeout=180)
            except FuturesTimeoutError:
                return {"answer": "❌ Request timed out.", "status": "error"}

        return {
            "answer": result.get("answer", ""),
            "status": "success",
            "sources": result.get("sources", []),
            "chat_history": result.get("chat_history", [])
        }
    except Exception as e:
        return {"answer": f"❌ Fail to call agent: {str(e)}", "status": "error"}
    finally:
        if question_type != "Association":
            request_id = id(threading.current_thread())
            with request_lock:
                if session_id in active_main_requests:
                    active_main_requests[session_id].discard(request_id)
                    if not active_main_requests[session_id]:
                        del active_main_requests[session_id]
            print(f"[PRIORITY] Main question completed (session: {session_id})")

@tool
def call_agent(question: str, agent: str, llm: str, chat_history: list = None, mkr_mode: str = None) -> dict:
    result = _process_internal(question, agent, llm, question_type="Main", chat_history=chat_history, mkr_mode=mkr_mode)
    return result
