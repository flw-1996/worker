import sys, os
from langchain_ollama import OllamaLLM
from utils.faiss_http_client import FaissHttpClient
from langgraph.graph import StateGraph, START, END
from typing import Dict, List
from conf.manager import Config
from common.logger import logger

parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if parent_dir not in sys.path:
    sys.path.append(parent_dir)

root_dir = os.path.dirname(parent_dir)
if root_dir not in sys.path:
    sys.path.append(root_dir)

import agent_moshell.template_prompt as pt
import agent_moshell.template_state as st
import agent_moshell.similarity_search as ss
import agent_moshell.metadata as mtd
import agent_moshell.intent_detector as idet
import agent_moshell.query_rewriter as qrw
import json


class AgentMoshell:
    def introduction(self) -> str:
        return pt.introduction

    def __init__(self, llm_model=None):
        logger.debug(f"Creating {self.__class__.__name__}")

        self.config = Config.getInstance().config
        gpp_config = self.config.get('moshell', {})

        ollama_base_url = gpp_config.get('llm_url', '')
        default_ollama_llm_model = gpp_config.get('llm_model', 'llama3:instruct')

        rag_service_config = self.config.get('rag_service', {})
        rag_service_host = rag_service_config.get('host', 'localhost')
        rag_service_port = rag_service_config.get('port', '8009')
        rag_service_protocol = rag_service_config.get('protocol', 'http')

        from ericai_chat.ericai_config import USE_ERICAI, ERICAI_LLM_MODEL, ERICAI_EMBEDDING_MODEL
        self.current_llm_model = llm_model or (ERICAI_LLM_MODEL if USE_ERICAI else default_ollama_llm_model)

        if USE_ERICAI:
            # 使用EricAI
            import litellm

            class EricAILLMWrapper:
                def __init__(self, model_name):
                    self.model_name = f"EricAI/{model_name}"

                def invoke(self, prompt):
                    if isinstance(prompt, str):
                        messages = [{"role": "user", "content": prompt}]
                    else:
                        # 假设是PromptTemplate的结果
                        messages = [{"role": "user", "content": str(prompt)}]

                    response = litellm.completion(
                        model=self.model_name,
                        messages=messages,
                        temperature=0.1,
                        timeout=120
                    )
                    return response.choices[0].message.content

            self.llm = EricAILLMWrapper(self.current_llm_model)
            print(f"Moshell Agent initialized with EricAI model: {self.current_llm_model}")
        else:
            # 使用原来的Ollama
            self.llm = OllamaLLM(model=self.current_llm_model, base_url=ollama_base_url, temperature=0.1,client_kwargs={"verify": False})
            print(f"Moshell Agent initialized with Ollama model: {self.current_llm_model}")

        try:
            self.faiss_client = FaissHttpClient(host=rag_service_host, port=rag_service_port, protocol=rag_service_protocol)

            if not self.faiss_client.heartbeat():
                logger.warning(f"Moshell vector store service connection failed: {rag_service_host}:{rag_service_port}")

            self.vector_store = self.faiss_client.get_collection("moshell")

            logger.info(
                f"Moshell Vector store HTTP client initialized successfully: {rag_service_host}"
                if rag_service_protocol == "https"
                else f"Moshell Vector store HTTP client initialized successfully: {rag_service_host}:{rag_service_port}"
            )
            print(
                f"Moshell Vector store HTTP client initialized successfully: {rag_service_host}"
                if rag_service_protocol == "https"
                else f"Moshell Vector store HTTP client initialized successfully: {rag_service_host}:{rag_service_port}"
            )

            logger.info(f"Vector store HTTP client initialized successfully: {rag_service_host}:{rag_service_port}")
            print(f"Vector store HTTP client initialized successfully: {rag_service_host}:{rag_service_port}")

        except Exception as e:
            logger.error(f"Vector store HTTP client initialization failed: {str(e)}")
            raise

        self._init_graph()

    def _init_graph(self):
        """Initialize state graph"""
        graph_builder = StateGraph(st.State)
        graph_builder.add_node("retrieve", self.retrieve)
        graph_builder.add_node("generate", self.generate)

        graph_builder.add_edge(START, "retrieve")
        graph_builder.add_edge("retrieve", "generate")
        graph_builder.add_edge("generate", END)

        self.graph = graph_builder.compile()

    def _citation_lines(self, state: st.State) -> str:
        sources = state.get("sources", [])
        if not sources:
            return "\n\nReferences: No sources found"
        seen, lines = set(), []
        for src in sources:
            basename = os.path.basename(src.get('source', ''))
            if basename and basename not in seen:
                seen.add(basename)
                lines.append(f"- ({basename})")
            if len(lines) == 5:
                break
        return "\n\nReferences:\n" + "\n".join(lines) if lines else ""

    def _rerank(self, docs: list, query: str, top_k: int = 15) -> list:
        """Re-rank docs by cosine similarity to query, return top_k."""
        if len(docs) <= top_k:
            return docs
        try:
            import numpy as np
            query_vec = np.array(self.vector_store.embed_query(query))
            scored = []
            for doc in docs:
                doc_vec = np.array(self.vector_store.embed_query(doc.page_content))
                norm = np.linalg.norm(query_vec) * np.linalg.norm(doc_vec)
                score = float(np.dot(query_vec, doc_vec) / norm) if norm > 0 else 0.0
                scored.append((score, doc))
            scored.sort(key=lambda x: x[0], reverse=True)
            return [doc for _, doc in scored[:top_k]]
        except Exception as e:
            logger.warning(f"[Rerank] failed: {e}, returning original order")
            return docs[:top_k]

    def _build_grouped_context(self, groups: List[dict]) -> str:
        """Format retrieval groups into labelled context sections."""
        parts = []
        total_chars = 0
        MAX_CHARS = 18000
        for group in groups:
            query = group["query"]
            section = f"[Retrieved context for: {query}]\n"
            for doc in group["docs"]:
                param = doc.metadata.get('complete_param_name', doc.metadata.get('parameter_name', 'unknown'))
                sc = doc.metadata.get('system_constant', 'unknown')
                entry = f"  [{sc} - {param}]: {doc.page_content}\n"
                if total_chars + len(section) + len(entry) > MAX_CHARS:
                    break
                section += entry
                total_chars += len(entry)
            parts.append(section)
        return "\n".join(parts)

    def retrieve(self, state: st.State) -> st.State:
        """New pipeline: intent → rewrite → per-subquery metadata → multi-retrieve."""
        import re as _re
        question = _re.sub(r'^@\w+\s*', '', state["question"]).strip()
        state["question"] = question
        chat_history = state.get("chat_history", [])

        # GTMS session check (unchanged)
        from agent_gtms.run import _session_key, _get_state
        gtms_key = _session_key(chat_history, question)
        gtms_step = _get_state(gtms_key).get("step", "INIT")
        if gtms_step not in ("INIT", ""):
            state.update({"intent": "gtms_query", "context": [], "context_docs": [],
                          "sources": [], "metadata": {}, "sub_queries": [], "retrieval_groups": []})
            return state

        # Step 1: Detect intent (original question, no expansion yet)
        intent = idet.detect_intent(question)
        print(f"[Retrieve] intent={intent}")

        # Pass-through for non-RAG intents
        if intent in ('historical_sp_config', 'chitchat'):
            state.update({"intent": intent, "context": [], "context_docs": [],
                          "sources": [], "metadata": {}, "sub_queries": [], "retrieval_groups": []})
            return state

        # Step 2: Rewrite + decompose (intent-aware)
        from ericai_chat.ericai_config import ERICAI_LLM_MODEL
        sub_queries = qrw.rewrite(question, chat_history, ERICAI_LLM_MODEL, intent=intent)
        print(f"[Retrieve] sub_queries={sub_queries}")

        # Step 3: Per-subquery intent + metadata extraction, then retrieve
        # Also extract feature_names from original question (before abbreviation expansion)
        # so both raw and expanded terms are searched
        original_meta = idet.extract_metadata(question, intent)
        original_feature_names = original_meta.get("feature_names", [])

        groups = []
        seen_ids = set()
        for sub_query in sub_queries:
            # Re-detect intent on expanded sub-query (may differ from parent for compound questions)
            sub_intent = idet.detect_intent(sub_query) if len(sub_queries) > 1 else intent
            sub_metadata = idet.extract_metadata(sub_query, sub_intent)

            # Merge original feature_names (OR search: raw + expanded)
            merged_names = list({*sub_metadata.get("feature_names", []), *original_feature_names})
            sub_metadata["feature_names"] = merged_names

            print(f"[Retrieve] sub={sub_query!r} intent={sub_intent} metadata={sub_metadata}")

            has_metadata = any(v for v in sub_metadata.values() if v)
            if has_metadata:
                docs = mtd.search_with_metadata(self.vector_store, sub_query, sub_metadata, sub_intent, k=20) or []
            else:
                docs = ss.similarity_search(self.vector_store, sub_query, sub_intent, k=20, metadata={}) or []

            docs = self._rerank(docs, sub_query, top_k=15)
            unique_docs = []
            for doc in docs:
                doc_id = hash(doc.page_content)
                if doc_id not in seen_ids:
                    seen_ids.add(doc_id)
                    unique_docs.append(doc)
            groups.append({"query": sub_query, "docs": unique_docs})

        all_docs = [doc for g in groups for doc in g["docs"]]
        state["sub_queries"] = sub_queries
        state["retrieval_groups"] = groups
        state["context"] = []
        state["context_docs"] = all_docs
        state["sources"] = [doc.metadata for doc in all_docs]
        state["intent"] = intent
        state["metadata"] = {}
        return state

    def generate(self, state: st.State):
        """Generate answer using grouped context and intent-specific prompt."""
        intent = state.get("intent", "general")

        # Delegate GTMS intents to AgentGtms
        if intent in ('gtms_query', 'historical_sp_config'):
            from agent_gtms.run import AgentGtms as _AgentGtms
            result = _AgentGtms().run(question=state["question"], chat_history=state.get("chat_history", []))
            return {"answer": result.get("answer", ""), "gtms_state_raw": ""}

        # chitchat: answer directly without RAG context
        if intent == 'chitchat':
            prompt = (
                "You are a moshell expert assistant for Ericsson RAN. "
                "Respond in the SAME language as the user's question. "
                "When asked about your capabilities, describe them based on the following:\n"
                "- SC (System Constants): query system parameters and constants (e.g. RP2198, PP100)\n"
                "- License & Features: retrieve license and feature information (e.g. CXC numbers, FeatureKey, FeatureName)\n"
                "- MOM (Managed Object Model): get details about MO classes, attributes, and PM counters\n"
                "- Moshell commands: recommend and explain moshell commands for configuration, monitoring, and troubleshooting\n"
                "- Historical SP Configuration: reference past Solution Package configurations for testing\n"
                "Answer the following question directly and concisely.\n\n"
                f"Question: {state['question']}"
            )
            return {"answer": self.llm.invoke(prompt).strip()}

        groups = state.get("retrieval_groups") or []
        chat_history = state.get("chat_history", [])
        formatted_history = "\n".join([
            f"Human: {ex['human']}" if ex.get("type") == "human" else f"AI: {ex.get('ai', '')}"
            for ex in chat_history[-5:]
        ])

        if groups:
            grouped_context = self._build_grouped_context(groups)
            if intent == "sc_query":
                prompt_str = pt.SC_prompt
            elif intent == "license_query":
                prompt_str = pt.LICENSE_prompt
            else:
                prompt_str = pt.GENERAL_prompt
            prompt = prompt_str.format(
                grouped_context=grouped_context,
                question=state["question"],
                chat_history=formatted_history,
            )
            answer = self.llm.invoke(prompt).strip()
        else:
            prompt = (
                f"You are an Ericsson moshell and RAN expert.\n"
                f"No relevant information was found in the knowledge base for this question.\n"
                f"Answer based on your own knowledge, and start your response with: "
                f"'No relevant information found in the knowledge base. Based on general knowledge:'\n\n"
                f"Question: {state['question']}"
            )
            answer = self.llm.invoke(prompt).strip()

        return {"answer": answer + self._citation_lines(state)}

    def run(self, question: str, llm: str = None, chat_history: List[Dict] = None, mkr_mode: str = None) ->List[Dict]:
        if llm and llm != self.current_llm_model:
            self._reinit_llm(llm)

        response = self.graph.invoke({
            "question": question,
            "mkr_mode": mkr_mode,
            "context": [],
            "sources": [],
            "answer": "",
            "gtms_state_raw": "",
            "chat_history": chat_history or [],
            "intent": "",
            "context_docs": [],
            "metadata": {},
            "sub_queries": [],
            "retrieval_groups": [],
        })
        logger.debug(f"Generated response: {response['answer']}")
        return response

    def _reinit_llm(self, llm_model: str):
        from ericai_chat.ericai_config import USE_ERICAI

        self.current_llm_model = llm_model

        if USE_ERICAI:
            import litellm

            class EricAILLMWrapper:
                def __init__(self, model_name):
                    self.model_name = f"EricAI/{model_name}"

                def invoke(self, prompt):
                    if isinstance(prompt, str):
                        messages = [{"role": "user", "content": prompt}]
                    else:
                        messages = [{"role": "user", "content": str(prompt)}]

                    response = litellm.completion(
                        model=self.model_name,
                        messages=messages,
                        temperature=0.1,
                        timeout=120
                    )
                    return response.choices[0].message.content

            self.llm = EricAILLMWrapper(llm_model)
            logger.info(f"LLM reinitialized with EricAI model: {llm_model}")
        else:
            ollama_base_url = self.config.get('moshell', {}).get('llm_url', '')
            self.llm = OllamaLLM(model=llm_model, base_url=ollama_base_url, temperature=0.1, client_kwargs={"verify": False})
            logger.info(f"LLM reinitialized with Ollama model: {llm_model}")


