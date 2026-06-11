from promptflow.core import tool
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
    "mcg": {"module": "agent_mcg.run_kirocli_agent", "class": "AgentMCG"},
}

PRELOADED_AGENTS = {}

request_lock = threading.Lock()
active_main_requests = {}

env_file = os.path.expanduser("~/.config/solugen/env.conf")

def delete_solugen_env():
    try:
        if os.path.exists(env_file):
            os.remove(env_file)
            print(f"✅ Delete this conf file successfully: {env_file}")
        else:
            print(f"❌ This file doesn't exist: {env_file}")
    except PermissionError:
        print(f"❌ Insufficient permissions to delete the file (requires root privileges): {env_file}")
    except Exception as e:
        print(f"❌ Failed to delete the file: {str(e)}")

def preload_agents():
    def get_solugen_env():
        if not os.path.exists(env_file):
            print(f"⚠️ {env_file} doesn't exist")
            return None
        with open(env_file, "r") as f:
            for line in f:
                line = line.strip()
                if line.startswith("export SOLUGEN_DEV_ENV="):
                    print(f"⚠️ SOLUGEN_DEV_ENV is saved in : {env_file}")
                    return line.split("=", 1)[1]
        print(f"❌ {env_file} has errors, please check")
        return None

    env_choice = get_solugen_env()
    # env_choice = os.environ.get("SOLUGEN_DEV_ENV")
    print(f"⚠️ SOLUGEN_DEV_ENV has been set to: {env_choice}")
    if not env_choice or env_choice == None:
         env_choice = input("✨ Please select the development environment (0: LAB Development, 1: Local Laptop Development): ")

    if env_choice == '0':
        print("✅ LAB server Development environment selected")
        os.environ["SOLUGEN_DEV_ENV"] = "0"
    elif env_choice == '1':
        print("✅ Local Laptop Development environment selected")
        os.environ["SOLUGEN_DEV_ENV"] = "1"
    else:
        print("❌ Invalid input, default environment will be used")
        return

    for name in AGENT_REGISTRY:
        try:
            agent_info = AGENT_REGISTRY[name]
            module = importlib.import_module(agent_info["module"])
            agent_class = getattr(module, agent_info["class"])
            PRELOADED_AGENTS[name] = agent_class()
            print(f"✅ Agent {name} preload successfully")
        except Exception as e:
            print(f"❌ Failed to preload agent {name}: {str(e)}")

def is_solugen_dev_env_deleted(print_log: bool = True) -> bool:
    os.environ.pop("SOLUGEN_DEV_ENV", None)
    if "SOLUGEN_DEV_ENV" not in os.environ:
        if print_log:
            print(f"✅ ENV 'SOLUGEN_DEV_ENV' has been deleted")
        return True
    else:
        current_value = os.environ["SOLUGEN_DEV_ENV"]
        if print_log:
            print(f"❌ ENV 'SOLUGEN_DEV_ENV' still exist, Current value: {current_value}")
        return False

preload_agents()
is_solugen_dev_env_deleted()



def process(question: str, agent: str = "mum", llm: str = None, chat_history: list = None) -> dict:
    return _process_internal(question, agent, llm, "Main", chat_history or [])

def _process_internal(question: str, agent: str = "mum", llm: str = None, question_type: str = "Main", chat_history: list = None) -> dict:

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
        return {"response": f"❌ Unknown Agent name: {agent}", "status": "error"}

    try:
        if agent in PRELOADED_AGENTS:
            agent_instance = PRELOADED_AGENTS[agent]
        else:
            agent_info = AGENT_REGISTRY[agent]
            module = importlib.import_module(agent_info["module"])
            agent_class = getattr(module, agent_info["class"])
            agent_instance = agent_class()

        result = agent_instance.run(question, llm, chat_history or [])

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
def call_agent(question: str, agent: str, llm: str, chat_history: list = None) -> dict:
    result = _process_internal(question, agent, llm, question_type="Main", chat_history=chat_history)
    return result
