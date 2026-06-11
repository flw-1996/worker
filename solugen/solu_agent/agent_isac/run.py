import json
import re
from abc import ABC, abstractmethod
from langchain import hub
from langchain_core.prompts import PromptTemplate
from langchain_ollama import OllamaLLM
from langchain_ollama import OllamaEmbeddings
from langgraph.graph import START, StateGraph
from utils.faiss_http_client import FaissHttpClient
from langchain_core.messages import HumanMessage, AIMessage
from prompt_toolkit.history import InMemoryHistory
from prompt_toolkit import PromptSession, print_formatted_text, HTML
from prompt_toolkit.formatted_text import FormattedText
from typing import Dict, List, TypedDict
import os
import sys
# Add current and parent directory to sys.path for local imports
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.append(current_dir)
parent_path = [current_dir, ".."]
parent_dir = os.path.join(*parent_path)
if parent_dir not in sys.path:
    sys.path.append(parent_dir)

from conf.manager import Config, SingletonException
from common.logger import logger
from dataclasses import dataclass, field


# Define state for application with chat history
class State(TypedDict):
    question: str
    context: List[str]
    answer: str
    chat_history: List[dict]
    sources: List[dict]
    description: str

class AgentISAC():
    def introduction(self) -> str:
        return "I am the ISAC project expert agent."

    def __init__(self):
        super().__init__()
        logger.debug(f"Creating {self.__class__.__name__}")


        self.config = Config.getInstance().config
        gpp_config = self.config.get('isac', {})

        ollama_base_url = gpp_config.get('llm_url', '')
        llm_model = gpp_config.get('llm_model', 'llama3:instruct')
        embedding_model = gpp_config.get('embedding_model', 'nomic-embed-text')
        local_embedding_vector_path = gpp_config.get('local_embedding_vector_path')


        # RAG service configuration
        rag_service_config = self.config.get('rag_service', {})
        rag_service_host = rag_service_config.get('host', 'localhost')
        rag_service_port = rag_service_config.get('port', '8009')
        rag_service_protocol = rag_service_config.get('protocol', 'http')

        # Initialize LLM and embeddings - support EricAI
        from ericai_chat.ericai_config import USE_ERICAI, ERICAI_LLM_MODEL, ERICAI_EMBEDDING_MODEL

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
                        temperature=0
                    )
                    return response.choices[0].message.content

            class EricAIEmbeddingsWrapper:
                def __init__(self, model_name):
                    self.model_name = f"EricAI/{model_name}"

                def embed_query(self, text):
                    response = litellm.embedding(
                        model=self.model_name,
                        input=[text]
                    )
                    return response.data[0].embedding

                def embed_documents(self, texts):
                    response = litellm.embedding(
                        model=self.model_name,
                        input=texts
                    )
                    return [item.embedding for item in response.data]

            self.llm = EricAILLMWrapper(ERICAI_LLM_MODEL)
            self.embeddings = EricAIEmbeddingsWrapper(ERICAI_EMBEDDING_MODEL)
            print("ISAC Agent initialized with EricAI (LLM + Embeddings)")
        else:
            self.llm = OllamaLLM(model=llm_model, base_url=ollama_base_url)
            self.embeddings = OllamaEmbeddings(model=embedding_model, base_url=ollama_base_url)
            print("ISAC Agent initialized with Ollama")

        # Initialize FAISS HTTP client
        try:
            self.faiss_client = FaissHttpClient(host=rag_service_host, port=rag_service_port,protocol=rag_service_protocol)

            # Check service connection
            if not self.faiss_client.heartbeat():
                logger.warning(f"Vector store service connection failed: {rag_service_host}:{rag_service_port}")

            self.vector_store = self.faiss_client.get_collection("isac")
            logger.info(f"Vector store HTTP client initialized successfully: {rag_service_host}:{rag_service_port}")

        except Exception as e:
            logger.error(f"Vector store HTTP client initialization failed: {str(e)}")
            raise


        # Define prompt for question-answering
        # prompt = hub.pull("rlm/rag-prompt")
        prompt_template = """
        <Role Definition>
        You are a ISAC standards expert. Answer the user's question based on the provided document content. If the user is greeting or saying something casual, respond politely and briefly
        Do NOT cite any sources or links yourself. References will be appended later.

        <Example 1>
        Question: what is dpdk?
        Answer:
        AI: DPDK stands for Data Plane Development Kit. It's an open-source toolset used to accelerate network traffic processing in data center and enterprise networks. DPDK provides a low-level, performance-critical interface between the network equipment and the operating system, allowing applications to directly access the hardware resources such as network interfaces, memory, and CPUs.

        References:
        - [None](/ssd1/share/materials/isac_data/How To Deploy DPDK.pptx)
        - [None](/ssd1/share/materials/isac_data/README_rb_rep.md)

        Previous conversation:
        {chat_history}

        Context: {context}

        Question: {question}

        Answer:

        """

        self.prompt = PromptTemplate(template=prompt_template, input_variables=["context", "question", "chat_history"])  # Add "chat_history" if you use it

        # Compile application
        graph_builder = StateGraph(State)

        graph_builder.add_node("retrieve", self.retrieve)
        graph_builder.add_node("generate", self.generate)

        graph_builder.set_entry_point("retrieve")
        graph_builder.add_edge("retrieve", "generate")

        self.graph = graph_builder.compile()


   # Define application steps
    def retrieve(self, state: State):
        retrieved_docs = self.vector_store.similarity_search(state["question"], k=10)
        return {
            "context": [doc.page_content for doc in retrieved_docs],
            "sources": [doc.metadata for doc in retrieved_docs],
        }

    def generate(self, state: State):
        chat_history = [
            (HumanMessage(content=ex["human"]) if ex["type"] == "human"
            else AIMessage(content=ex["ai"]))
            for ex in state["chat_history"]
        ]

        messages = self.prompt.invoke({
            "question": state["question"],
            "context": "\n\n".join(state["context"]),
            "chat_history": chat_history
        })
        response = self.llm.invoke(messages).strip()

        citation_lines = []
        if state.get("sources"):
            seen_urls = set()

            for src in state["sources"][:5]:
                url   = src.get("source", "")
                if url not in seen_urls:
                       seen_urls.add(url)
                       #match = re.search(r'/([^/]+)\.htm$', url)
                       match = re.search(r'/([^/]+)\.(docx|pptx|md|htm|html)$', url, re.IGNORECASE)
                       doc = match.group(1) if match else None
                       line = f"- [{doc}]({url})"
                       citation_lines.append(line)

            if not citation_lines:
                citation_text = "\n\nReferences:\n- Unknown Source"
            else:
                citation_text = "\n\nReferences:\n" + "\n".join(citation_lines)
        else:
            citation_text = "\n\nReferences:\n- Unknown Source"

        return {"answer": response + citation_text}



    def run(self, question: str, chat_history: List[Dict]):
        response = self.graph.invoke({
            "question": question,
            "context": [],
            "sources": [],
            "answer": "",
            "chat_history": chat_history
        })
        logger.debug(response)
        return response


