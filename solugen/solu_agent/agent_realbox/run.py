# realbox_agent.py
import re
import json
import difflib
import subprocess
from langchain_core.prompts import PromptTemplate
from langchain_ollama import OllamaLLM
from langchain_ollama import OllamaEmbeddings
from utils.faiss_http_client import FaissHttpClient
from langgraph.graph import START, END, StateGraph
from typing import Dict, Any, List, TypedDict
from langchain_core.vectorstores import VectorStore
from langchain_core.embeddings import Embeddings
from fastapi import FastAPI, HTTPException
import threading
from pydantic import BaseModel
import numpy as np

import os
import sys
# Add parent directories to path
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)
from conf.manager import Config
from common.logger import logger

class State(TypedDict):
    question: str
    context: List[str]
    answer: str
    chat_history: List[dict]
    sources: List[dict]

class RealboxAgent():
    def __init__(self):
        self.request_type = "general"
        self.config_file = ""
        self.resolved_version = None
        self.last_matched_configs = []
        self.pending_config = None
        self.agent_name = "scene_replay"

        self.config = Config.getInstance().config
        realbox_config = self.config.get('realbox', {})
        ollama_base_url = realbox_config.get('llm_url', '')
        llm_model = realbox_config.get('llm_model', '')

        embedding_model = realbox_config.get('embedding_model', '')
        local_embedding_material_path = realbox_config.get('local_embedding_material_path', '')

        # RAG service configuration
        rag_service_config = self.config.get('rag_service', {})
        rag_service_host = rag_service_config.get('host', 'localhost')
        rag_service_port = rag_service_config.get('port', '8009')
        rag_service_protocol = rag_service_config.get('protocol', 'http')

        self.scene_des_path = os.path.join(local_embedding_material_path, "scene_desc.json")
        # self.command_path = realbox_config.get('command_path', '')
        self.project_root = os.path.dirname(os.path.abspath(__file__))
        self.script_path = os.path.join(self.project_root, "script")

        # Initialize LLM
        self.llm = OllamaLLM(model=llm_model, base_url=ollama_base_url,client_kwargs={"verify": False})
        self.embeddings = OllamaEmbeddings(
            model=embedding_model,
            base_url=ollama_base_url,client_kwargs={"verify": False}
        )

        # Initialize FAISS HTTP client
        try:
            self.faiss_client = FaissHttpClient(host=rag_service_host, port=rag_service_port, protocol=rag_service_protocol)

            # Check service connection
            if not self.faiss_client.heartbeat():
                logger.warning(f"Vector store service connection failed: {rag_service_host}:{rag_service_port}")

            self.vector_store = self.faiss_client.get_collection("realbox")
            logger.info(f"Vector store HTTP client initialized successfully: {rag_service_host}:{rag_service_port}")
            print(f"[{self.agent_name}] Vector store loaded successfully")

        except Exception as e:
            logger.error(f"Vector store HTTP client initialization failed: {str(e)}")
            print(f"[{self.agent_name}] Error loading vector store: {str(e)}")
            self.vector_store = None

        self.intent_prompt = PromptTemplate(
            template="""Classify the user's request into ONE of these categories:

            Categories and examples:
            [list] - Requests to list, show, or display available scenarios
            [replay_realbox] - Requests to execute realbox replay; contains "realbox" or realbox-related terms
            [check] - Requests to check, analyze, or show result
            [general] - All other requests, including questions about how things work

            Important rules:
            1. Return ONLY the category label in brackets, e.g., "[list]"
            2. Do not add any other text or explanations
            3. If the input contains ".json" or looks like a config file, classify as [replay_realbox]
            4. If the input explicitly mentions "realbox", classify as [replay_realbox]
            5. If the input asks to list, show, or display scenarios, classify as [list]
            6. If the input asks to check or analyze results, classify as [check]
            7. For all other cases, use [general]

            Examples:
            User: "list all scenarios" → [list]
            User: "show available tests" → [list]
            User: "What are all the scenes in Zhangjiagang?" → [list]
            User: "replay zhangjiagang realbox scenario" → [replay_realbox]
            User: "zjgP14024_realbox_18_C31_10ms_150m_h_v_jizi_R1B13.json" → [replay_realbox]
            User: "check result" → [check]
            User: "how does this work?" → [general]

            User input: {question}

            Previous Conversation (ONLY use if directly relevant):
            {chat_history}

            Category:""",
            input_variables=["question", "chat_history"]
        )
        # Build LangGraph workflow
        graph_builder = StateGraph(State)

        graph_builder.add_node("classify", self.classify_request)
        graph_builder.add_node("list_scenarios", self.list_scenarios)
        graph_builder.add_node("replay_scenarios", self.replay_scenarios)
        graph_builder.add_node("check_replay_result", self.check_replay_result)
        graph_builder.add_node("generate_response", self.generate_response)
        graph_builder.add_node("update_history", self.update_chat_history)

        graph_builder.set_entry_point("classify")
        graph_builder.add_conditional_edges(
            "classify",
            self.route_by_type,
            {
                "list": "list_scenarios",
                "replay_realbox": "replay_scenarios",
                "check": "check_replay_result",
                "general": "generate_response"
            }
        )
        graph_builder.add_edge("list_scenarios", "generate_response")
        graph_builder.add_edge("replay_scenarios", "generate_response")
        graph_builder.add_edge("check_replay_result", "generate_response")
        graph_builder.add_edge("generate_response", "update_history")

        self.graph = graph_builder.compile()
        self.similarity_threshold = 0.5

        logger.debug(f"Compiled StateGraph nodes: {list(self.graph.nodes.keys())}")

    def cosine_similarity(self, vec1: List[float], vec2: List[float]) -> float:
        vec1 = np.array(vec1)
        vec2 = np.array(vec2)
        if np.linalg.norm(vec1) == 0 or np.linalg.norm(vec2) == 0:
            return 0.0
        return np.dot(vec1, vec2) / (np.linalg.norm(vec1) * np.linalg.norm(vec2))

    def _format_chat_history(self, chat_history: List[dict]) -> str:
        """Format chat history for prompts"""
        return "\n".join(
            [f"{msg['role'].capitalize()}: {msg['content']}"
                for msg in chat_history]
        )

    def classify_request(self, state: State) -> Dict[str, Any]:
        """Classify request type"""
        question = state["question"]

        chat_history_str = self._format_chat_history(state["chat_history"])

        prompt = self.intent_prompt.invoke({
            "question": question,
            "chat_history": chat_history_str
        })

        intent = self.llm.invoke(prompt).strip().lower()
        logger.debug(f"intent: {intent}")

        match = re.search(r"\[(list|replay_realbox|check)\]", intent, re.IGNORECASE)
        if match:
            self.request_type = match.group(1).lower()
        else:
            normalized_input = state["question"].lower()

            if re.search(r"\.json$", normalized_input):
                self.request_type = "replay_realbox"
            elif any(word in normalized_input for word in ["list", "show", "display", "available", "what scenarios"]):
                self.request_type = "list"
            elif any(word in normalized_input for word in ["check", "analyze", "result", "analysis"]):
                self.request_type = "check"
            elif any(word in normalized_input for word in ["replay", "execute", "run", "start", "select", "select config"]):
                self.request_type = "replay_realbox"
            else:
                self.request_type = "general"

        logger.info(f"Request classified: {question} -> {self.request_type}")
        return state

    def route_by_type(self, state: State) -> str:
        """Route based on request type"""
        logger.info(f"route_by_type - request_type:  {self.request_type}")
        return self.request_type

    def _vector_search_configs(self, query: str, num_results: int = 3) -> List[dict]:
        if not self.vector_store:
            logger.warning("Vector store not available, plese ensure that self.vector_store exists !!!")
            return

        try:
            query_vector = self.embeddings.embed_query(query)
            docs = self.vector_store.similarity_search(query, k=num_results)

            matched_configs = []
            for doc in docs:
                metadata = doc.metadata
                config_file = metadata.get("config_file", "")
                version = metadata.get("version", "")
                description = metadata.get("description", "")

                doc_vector = self.embeddings.embed_query(doc.page_content)
                similarity = self.cosine_similarity(query_vector, doc_vector)
                logger.info(f"question doc similarity: {similarity:.4f} config_file:{config_file}")

                config_item = {
                    "file": config_file,
                    "version": version,
                    "description": description,
                    "path": os.path.join(self.project_root, "script", "config", version, config_file)
                    # "path": os.path.join(self.command_path, "config", version, config_file)
                }
                if similarity >= self.similarity_threshold:
                    matched_configs.append(config_item)

            return matched_configs
        except Exception as e:
            logger.error(f"Vector search error: {str(e)}")
            return []

    def match_config(self, state: State) -> Dict[str, Any]:
        user_input = state["question"].lower()
        cleaned_input = user_input.lower().replace("replay", "").strip()
        matched_configs = self._vector_search_configs(cleaned_input, num_results=3)
        if matched_configs:
            config = matched_configs[0]
            self.pending_config = config

            if len(matched_configs) == 1:

                state["answer"] = (
                    f"✅ Found matching config:\n"
                    f"File: {config['file']}\n"
                    f"Version: {config['version']}\n"
                    f"Description: {config['description']}\n\n"
                    "Reply 'ok' to execute"
                )
            else:
                config_list = "\n".join(
                    [f"{i+1}. {c['file']} ({c['version']}) - {c['description']}..."
                     for i, c in enumerate(matched_configs)]
                )
                state["answer"] = (
                    "🔍 Multiple matches found:\n\n"
                    f"{config_list}\n\n"
                    "Please reply with the config number you want to execute\n"
                    "Example: 'select config 1' or 'select 1'"
                )
                # self.last_matched_configs = matched_configs
            return self.execute_realbox_replay(state)
        else:
            sample_config = "zjgP14024_realbox_20_C31_10ms_150m_faxian2.json"
            sample_version = "R1B13"

            state["answer"] = (
                "🤔 No matching config found. Please try:\n"
                "- Adding more details to your description\n"
                "- Specifying the version explicitly\n\n"
                f"Example: 'Replay Zhangjiagang scenario 20 with cluster 31, 10m/s speed, 150m distance, faxian 2 scenario version {sample_version}'\n"
            )
        return state

    def list_scenarios(self, state: State) -> Dict[str, Any]:
        """List available scenarios"""
        try:
            if not os.path.exists(self.scene_des_path):
                logger.warning(f"Scene description file not found: {self.scene_des_path}")
                state["answer"] = "⚠️ Scene description file not found"
                return state

            with open(self.scene_des_path, 'r', encoding='utf-8') as f:
                scenarios = json.load(f)

            if scenarios:
                scenario_list = "\n".join(
                    [f"- {s['file']} ({s['version']}):\n\t{s['description']}\n"
                    for s in scenarios]
                )
                state["answer"] = (
                    "🎯 Available replay scenarios:\n\n" +
                    scenario_list
                )
            else:
                state["answer"] = "⚠️ No available scenarios found"

            return state
        except Exception as e:
            logger.error(f"Failed to list scenarios: {str(e)}")
            return {
                **state,
                "answer": f"🚫 Failed to list scenarios: {str(e)}"
            }

    def check_replay_result(self, state: State):
        if not self.pending_config:
            state["answer"] = "🚫 No replay configuration found. Please start a replay first."
            return state

        config = self.pending_config
        config_path = config.get("path", "")
        config_file = config.get("file", "")

        try:
            if not os.path.exists(f"{self.script_path}/check_vb.sh"):
                state["answer"] = f"🚫 Check script not found: {self.script_path}"
                return state

            result = subprocess.run(
                ["./check_vb.sh", config_path],
                cwd=self.script_path,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )

            if result.returncode != 0:
                state["answer"] = (
                    f"⚠️ Error analyzing replay for '{config_file}':\n"
                    f"Exit code: {result.returncode}\n"
                    f"Error output: {result.stderr.strip()}"
                )
                return state

            analysis_result = result.stdout.strip()

            # try:
            #     with open(os.path.join(self.project_root, "replay.log"), 'a') as log_file:
            #             log_file.write(f"\n=== Analysis Result for {config_file} ===\n")
            #             log_file.write(analysis_result)
            #             log_file.write(f"\n=== End of Analysis ===\n")
            # except Exception as e:
            #     logger.error(f"Failed to write analysis result to log file: {str(e)}")

            state["answer"] = (
                f"📊 Analysis completed for '{config_file}'\n"
                f"{analysis_result}\n\n"
                # f"✅ Analysis result has been saved to {os.path.join(self.project_root, 'replay.log')}"
            )
            return state
        except Exception as e:
            logger.error(f"Error checking replay result: {str(e)}")
            state["answer"] = f"🚫 Failed to analyze replay: {str(e)}"
            return state

    def execute_realbox_replay(self, state: State) -> Dict[str, Any]:
        """Execute replay command"""
        if not self.pending_config:
            state["answer"] = "🚫 Cannot execute replay: No valid config selected"
            return state
        config = self.pending_config
        config_path = config.get("path", "")
        config_file = config.get("file", "")
        if not os.path.exists(config_path):
            state["answer"] = f"🚫 Config file not found: {config_file} config_path: {config_path}"
            return state
        try:
            # logger.info("Stopping existing rbc_daemon processes...")
            # subprocess.run("sudo pkill -f rbc_daemon.py", shell=True, check=False)
            def run_replay_background():
                try:
                    logger.info(f"Starting replay for {config_file} in background...")

                    with open(os.path.join(self.project_root, "replay.log"), 'w') as f:
                        result = subprocess.Popen(
                            # ["python3", "rbc_daemon.py", "replay", "--config", config_path],
                            ["./replay.sh", config_path],
                            cwd=self.script_path,
                            stdout=f,
                            stderr=f,
                            text=True
                        )
                    result.wait()
                    logger.info(f"Replay completed with exit code: {result.returncode}")
                except Exception as e:
                    logger.error(f"Error in background replay: {str(e)}")
            replay_thread = threading.Thread(target=run_replay_background)
            replay_thread.daemon = True
            replay_thread.start()
            state["answer"] = (
                f"🚀 Started replay for '{config_file}'!\n\n"
                f"📍 View trajectory at: https://solugen.cnbj.gic.ericsson.se/isac/vf/#/\n"
                "🕒 Results will be displayed on the website when completed\n"
                f"✅ Replay log has been saved to {os.path.join(self.project_root, 'replay.log')}\n"
                "📊 When finished, you can send 'check result' to analyze the replay."
            )
            return state
        except Exception as e:
            logger.error(f"Replay execution error: {str(e)}")
            state["answer"] = f"🚫 Replay execution failed: {str(e)}"
            return state

    def replay_scenarios(self, state: State) -> Dict[str, Any]:
        user_input = state["question"].lower()
        logger.info(f"user_input:{user_input}")

        # if re.search(r"select( config)?", user_input, re.IGNORECASE):
        #     try:
        #         config_num = int(user_input.split(" ")[-1].strip())
        #         logger.debug(f"config_num:{config_num}")
        #         if 1 <= config_num <= len(self.last_matched_configs):
        #             selected_config = self.last_matched_configs[config_num-1]
        #             self.pending_config = selected_config
        #             return self.execute_replay(state)
        #     except (IndexError, ValueError):
        #         pass
        state = self.match_config(state)
        return state

    def generate_response(self, state: State) -> Dict[str, Any]:
        """Generate response for user"""
        question = state["question"]
        logger.info(f"question:{question}")
        if state.get("answer"):
            return state

        response = self.llm.invoke(question).strip()
        state["answer"] = response
        logger.info(f"response:{response}")

        return state

    def update_chat_history(self, state: State) -> Dict[str, Any]:
        """Update chat history"""
        original_question = state.get("question")

        state["chat_history"].append({
            "role": "user",
            "content": state["question"]
        })

        state["chat_history"].append({
            "role": "ai",
            "content": state["answer"]
        })

        # Limit history length
        if len(state["chat_history"]) > 10:
            state["chat_history"] = state["chat_history"][-10:]

        return state

    def run(self, question: str, chat_history: List[Dict]):
        """Run the request processing workflow"""
        logger.info(f"Processing request: {question}")

        initial_state = {
            "question": question,
            "context": [],
            "fallback_context": [],
            "sources": [],
            "fallback_sources": [],
            "answer": "",
            "chat_history": chat_history
        }
        response = self.graph.invoke(initial_state)
        logger.debug(response)
        return response

    def introduction(self) -> str:
        return (
            "🤖 Hello! I'm the Realbox Assistant. I can help you:\n"
                "1. List scenarios:\n"
                "   • 'list all scenarios'\n"
                "   • 'what scenarios are available?'\n"
                "   • 'What are all the scenes in Zhangjiagang?'\n"
                "2. Execute realbox replay:\n"
                "   • 'Replay Zhangjiagang P14024 realbox scenario 18, cluster 31 configuration, version R1B13'\n"
                "   • 'zjgP14024_realbox_18_C31_10ms_150m_h_v_jizi_R1B13.json'\n"
                "3. Check replay result:\n"
                "   • 'check result'\n"
        )
