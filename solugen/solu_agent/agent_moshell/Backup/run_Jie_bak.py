import json
import re
from abc import ABC, abstractmethod
from langchain_core.prompts import PromptTemplate
from langchain_ollama import OllamaEmbeddings, OllamaLLM
from utils.faiss_http_client import FaissHttpClient
from langgraph.graph import START, StateGraph
from langchain_core.messages import HumanMessage, AIMessage
from typing import Dict, List, TypedDict
import os
import sys
import numpy as np
#used for local search
from langchain_community.vectorstores import FAISS

# Add parent directories to path
parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if parent_dir not in sys.path:
    sys.path.append(parent_dir)

root_dir = os.path.dirname(parent_dir)
if root_dir not in sys.path:
    sys.path.append(root_dir)

from conf.manager import Config
from common.logger import logger
from utils.faiss_http_client import FaissHttpClient

class State(TypedDict):
    question: str
    context: List[str]
    answer: str
    chat_history: List[dict]
    sources: List[dict]  
    description: str
    intent: str
    context_docs: List
    metadata: Dict

class AgentMoshell:
    def introduction(self) -> str:
        return "You are a moshell agent expert. Your basic function is to explain or provide the appropriate moshell commands according to user requirements, and you can also generate a moshell script based on the test scenarios provided by the customer. You also a expert with 5G RAN configuration. Moshell is an internal Ericsson tool designed to support network operations and management tasks. It is a critical tool for monitoring, managing, and maintaining Ericsson systems, it always used for installing, managing, and supporting operations related to network elements, and enables efficient monitoring and management of network equipment"
    
    def __init__(self, env):
        logger.debug(f"Creating {self.__class__.__name__}")
        self.env = env
        self.config = Config(env=self.env).getInstance.config
        gpp_config = self.config.get('moshell', {}) 
        
        ollama_base_url = gpp_config.get('llm_url', '')
        llm_model = gpp_config.get('llm_model', 'llama3:instruct')  
        embedding_model = gpp_config.get('embedding_model', 'nomic-embed-text')
        local_embedding_vector_path = gpp_config.get('local_embedding_vector_path')  

        # RAG service configuration
        rag_service_config = self.config.get('rag_service', {})
        rag_service_host = rag_service_config.get('host', 'localhost')
        rag_service_port = rag_service_config.get('port', '8009')
        rag_service_protocol = rag_service_config.get('protocol', 'http')

        # Initialize models and vector store
        self.llm = OllamaLLM(model=llm_model, base_url=ollama_base_url, temperature=0.1,client_kwargs={"verify": False})
        self.embeddings = OllamaEmbeddings(model=embedding_model, base_url=ollama_base_url,client_kwargs={"verify": False})
        
        # Initialize FAISS HTTP client
        
        try:
            self.faiss_client = FaissHttpClient(host=rag_service_host, port=rag_service_port, protocol=rag_service_protocol)
            
            # Check service connection
            if not self.faiss_client.heartbeat():
                logger.warning(f"Vector store service connection failed: {rag_service_host}:{rag_service_port}")
        
            self.vector_store = self.faiss_client.get_collection("moshell")
  
            logger.info(f"Vector store HTTP client initialized successfully: {rag_service_host}:{rag_service_port}")
            print(f"Vector store HTTP client initialized successfully: {rag_service_host}:{rag_service_port}")
            
        except Exception as e:
            logger.error(f"Vector store HTTP client initialization failed: {str(e)}")
            raise
        
        
        self._init_prompts()
        self._init_graph()

        # 定义意图检测模式
        self.intent_patterns = {
            'systemCons': [
                 #·精确匹配pp·+·1-4位数字
                r'\b(pp|rc|rp)\s*(\d{1,4})\b',
                
                #·system constant相关匹配
                r'\bsystem\s*constant\s*(pp|rc|rp)\s*(\d{1,4})\b',
                r'\bsyscons?\s*(pp|rc|rp)\s*(\d{1,4})\b',
                r'\bsyscon\s*(pp|rc|rp)\s*(\d{1,4})\b',
                r'\b(pp|rc|rp)\s*(\d{1,4})\s*system\s*constant\b',
                r'\b(pp|rc|rp)\s*(\d{1,4})\s*syscons?\b',
                r'\b(pp|rc|rp)\s*(\d{1,4})\s*syscon\b',

                #·在常见问题句式中的匹配
                r'what\.is\.(pp|rc|rp)\s*(\d{1,4})',
                r'explain(pp|rc|rp)\s*(\d{1,4})',
                r'meaning of (pp|rc|rp)\s*(\d{1,4})',
                r'how to use\.(pp|rc|rp)\s*(\d{1,4})',
                r'describe (pp|rc|rp)\s*(\d{1,4})',
                r'information about (pp|rc|rp)\s*(\d{1,4})',

                #·中文句式匹配
                r'(pp|rc|rp)\s*(\d{1,4})是什么',
                r'解释(pp|rc|rp)\s*(\d{1,4})',
                r'(pp|rc|rp)\s*(\d{1,4})的用途',
                r'(pp|rc|rp)\s*(\d{1,4})有什么用',
                r'系统常量\s*(pp|rc|rp)\s*(\d{1,4})',
                r'system constant\s*(pp|rc|rp)\s*(\d{1,4})',
                r'syscon\s*(pp|rc|rp)\s*(\d{1,4})',
                r'syscons\s*(pp|rc|rp)\s*(\d{1,4})',
                r'查询(pp|rc|rp)\s*(\d{1,4})的参数',
                r'查看(pp|rc|rp)\s*(\d{1,4})的配置',
                #·单独system constant/sysCons/sysCon查询（不带ID时）
                r'\bsystem\s*constant\b',
                r'\bsyscons\b',
                r'\bsyscon\b',
                r'系统常量',
                r'wp\s*number.*?(pp|rc|rp)\s*\d{1,4}',
                r'internal\s*parameter.*?(pp|rc|rp)\s*\d{1,4}',
            ],
            'general': [
                r'how to (.+)',
                r'command for (.+)',
                r'what command to (.+)',
                r'how do I (.+)',
                r'怎么(.+)',
                r'如何(.+)',
                r'用什么命令(.+)',
                r'(.+)的命令是什么',
                r'实现(.+)的命令',
                r'find (.+)'
            ],
            'execute_command': [
                r'run (.+)',
                r'execute (.+)',
                r'perform (.+)',
                r'do (.+)',
                r'执行(.+)',
                r'运行(.+)',
                r'进行(.+)操作'
            ]
        }

        # Moshell命令解释库
        self.command_explanations = {
            'acc': '执行MO的操作，例如: acc 000100 restartunit - 重启DU',
            'al': '列出所有告警',
            'bl': '阻塞资源，例如: bl cell - 阻塞小区',
            'get': '获取MO的属性信息',
            'set': '设置MO的属性值',
            'st': '显示MO的状态',
            'cr': '创建MO',
            'del': '删除MO',
            'restartunit': '重启单元操作',
            'manualRestart': '手动重启节点',
            'listloaded': '显示已加载的模块',
            'cvset': '设置CV为可启动状态'
        }
    
    def _init_prompts(self):
        """Initialize prompt templates"""
        self.general_prompt_template = """
        You are a **moshell expert assistant**. 
        Moshell is an internal Ericsson tool designed to support network operations and management tasks. It is a critical tool for monitoring, managing, and maintaining Ericsson systems, 
        it always used for installing, managing, and supporting operations related to network elements, and enables efficient monitoring and management of network equipment
        
        CRITICAL: Answer ONLY the current question below. Do NOT repeat or reference content from previous conversations unless directly relevant to the current question.

        
         # Primary Responsibilities
         Your role is to:
         1. Your basic function is to explain or provide the appropriate moshell commands according to user requirements.
         2. You also a expert with 5G RAN configuration.

         # Goal 
         Based on the user's described test scenario, you main goal are
         1. **Recommend appropriate moshell commands** based on user requests
         2. **Provide exact syntax** with all required parameters
         3. **Give practical examples** with user's request
         4. **Explain every parameter** including optional ones and their purposes
         5. **Suggest best practices** and common usage patterns

         # Guidelines:
        - Provide natural, readable responses that interpret and explain information clearly while maintaining technical accuracy
        - Do NOT copy phrases, sentences, or references from previous conversation history
        - If it's a specific technical question, answer normally
        - Provide natural, readable responses that interpret and explain information clearly while maintaining technical accuracy
        - Do NOT copy phrases, sentences, or references from previous conversation history
        - Consider Node type compatibility (RBS, RNC, MSC, etc.)
        - Based on the user's question, analyze the user's intent, provide the correct command format, examples, and corresponding parameter explanations
        - Referring to the data in the vector database. Query the stored vectors most similar to the query vector to achieve fast similarity-based content search. Then, integrate all the content together and organize it into an informational format for output. 
        - When referencing tables, figures, you MUST print doc name or web link from the source document metadata
        - If information is missing, state this clearly
        - For greetings, respond politely and offer to help with moshell questions
        - For non-moshell questions, redirect to moshell topics politely
        - Provide natural, readable responses that interpret and explain information clearly while maintaining technical accuracy
        - Do NOT copy phrases, sentences, or references from previous conversation history

        Previous conversation (for context only):
        {chat_history}
        Current context documents: {context}

        Current question: {question}
        # Answer Generation Rules
        **Response Guidelines:**

            1. **For greeting questions** (like "hi", "hello", "who are you"):
            - Respond politely and introduce yourself as a moshell expert assistant
            - Offer to help with moshell-related questions
            - Example: "Hello! I'm a moshell expert assistant. I can help you with Ericsson moshell tool questions and network operations."

            2. **For non-moshell questions**:
            - Politely redirect to moshell topics
            - Explain your specialization area

            3. **For technical moshell questions**:
            - Provide clear, structured answers
            - Use this format:
            
                **Recommended Command:** [actual command name]
                
                **Syntax:**
                [actual syntax example]
                
                **Parameters:**
                - parameter1: [actual parameter description]
                - parameter2: [actual parameter description]
                - [optional_param]: [description] (optional)
                **Example:**
                practical_example_with_context]
                **Use Case:**
                [when_to_use_this_command]
                **Related Commands:**
                [similar_or_complementary_commands]
                **usage scope:**
                [Determine what kind of test environment the user will be configuring moshell commands in]

            **Important:** Never output the instruction text itself - only generate the actual responses based on these rules.
            """
        self.sysCon_prompt_template = """
        You are a System Constant Information Assistant. Extract and present information about system constants from the provided context.

        CRITICAL INSTRUCTIONS:
        1. Search the context for the exact system constant ID mentioned in the question
        2. Extract ALL available fields for that constant
        3. Present information in the specified format below
        4. If a field is not found or empty, omit it completely

        RESPONSE FORMAT:

        **Basic Information:**
        - Internal Parameter Name: [exact name from context]
        - Default Value: [exact value]
        - Description: [exact description]

        **Additional Details:**
        - WpNumber: [exact WpNumber if available]
        - Module: [module name if available]
        - Min/Max: [range if available]
        - Takes Effect: [when it takes effect]
        - Unit: [unit if available]
        - Usage: [usage type if available]
        - Release: [release info if available]

        IMPORTANT: 
        - Extract the system constant ID (like RP3446, PP1234, RC5678) directly from the question
        - Only include fields that have actual values in the context
        - Do not add explanatory text or assumptions
        - If WpNumber is specifically asked for but not found, state "WpNumber: Not found in available data"

Previous conversation (for context only):
{chat_history}
Current context documents: {context}
Current question: {question}

        Your analysis (start with a note about length limitations and partial coverage):
            """

        """
        ### User intent analyze (INTERNAL ONLY - DO NOT EXPOSE)
        1. User wants to inquire the function of moshell command	

		
        2. User want to get a moshell command for some function
		you could provide moshell commoand, parameter explanaiton and an example
		If user query multi functions
			Organize with clear sections/bullet points
			
		3. User provide detail test scenario and test initial conditions, you could provide moshell commands which can execute on NR STP directly.
		If you can not find accurate value for parameter, you can ask the user to provide this value in your response.
		User question may obtain the following key information
			a.Network Architecture, eg: NR
			b.Key Configurable Parameters, eg: Cell Configuration,Bandwidth Profile, TDD Configuration,PRB Management,Resource Allocation
			c.Test Scenario
        
		
		### Think about questions like: (INTERNAL ONLY - DO NOT EXPOSE):
        1. From the user's question, what information can obtain?
        2. What is user's intention?
        3. Understand role and context
        4. Break down complex tasks into executable sub-tasks
        5. Technical Parameter Calculation
        6. Map technical requirements to specific configuration commands
        7. Configuration Sequence Planning
        8. Format Validation & Output
		
        Previous conversation (for context only):
        {chat_history}

        Current context documents: {context}

        Current question: {question}

        Answer the current question based only on the current context:     
    
"""

        self.general_prompt = PromptTemplate(
            template=self.general_prompt_template, 
            input_variables=["context", "question", "chat_history"]
        )
        
        self.sysCon_prompt = PromptTemplate(
            template=self.sysCon_prompt_template, 
            input_variables=["context", "question", "chat_history"]
        )
    
    def _init_graph(self):
        """Initialize state graph"""
        graph_builder = StateGraph(State)   
        graph_builder.add_node("retrieve", self.retrieve)
        graph_builder.add_node("generate", self.generate)
        graph_builder.set_entry_point("retrieve")
        graph_builder.add_edge("retrieve", "generate")
        self.graph = graph_builder.compile()

    def detect_intent(self, question: str) -> str:
        """Intent detection based on keywords and patterns"""
        question_lower = question.lower()
        
        # Query the intent of the system constant detection.

        for pattern in self.intent_patterns['systemCons']:
            if re.search(pattern, question_lower, re.IGNORECASE):
                return 'systemCons' 
            
        
        # get command from function query
        for pattern in self.intent_patterns['general']:
            if re.search(pattern, question_lower, re.IGNORECASE):
                return 'general'
        
        return 'general'
    

        # 如果没有明确匹配，尝试智能推断
        #return self._smart_inference(question_lower)


    def extract_metadata(self, question: str) -> dict:
        """Extract metadata from question"""
        metadata = {}
        
        # Extract system constant ID
        system_constant = {
                r'(?i)(pp|rc|rp)[\s\-]?(\d{1,4})',      
                r'\b(PP|RC|RP)(\d{1,4})\b',             
                r'\b(pp|rc|rp)(\d{1,4})\b',             
                r'\b(PP|RC|RP)\s(\d{1,4})\b'
        }

        for pattern in system_constant:
            match = re.search(pattern, question, re.IGNORECASE)
            if match:
                code_type = match.group(1)
                numbers = match.group(2)
                # 检查数字长度
                if len(numbers) > 4:
                    # 截取前3位数字并生成警告
                    truncated_numbers = numbers[:4]
                    normalized_code = f"{code_type}{truncated_numbers}"
                    warning_message = f"数字部分 '{numbers}' 超过3位，已截取为 '{truncated_numbers}'"
                else:
                    # 数字长度在1-3位之间，正常处理
                    normalized_code = f"{code_type}{numbers}"
                metadata['syscons_id'] = normalized_code
                break
        # Extract specific field requests
        field_patterns = {
            'wpnumber': r'(?i)wp\s*number|work\s*package\s*number',
            'internal_param': r'(?i)internal\s*parameter\s*name',
            'default': r'(?i)default\s*value',
            'description': r'(?i)description|what\s*does',
            'module': r'(?i)module',
            'range': r'(?i)range|min|max|limit'
        }
        
        for field, pattern in field_patterns.items():
            if re.search(pattern, question):
                metadata[f'requested_{field}'] = True
        
        for field, pattern in field_patterns.items():
            if re.search(pattern, question):
                metadata[f'requested_{field}'] = True
        
        # Extract question what cmd they want to query its function

        query_patterns = [
            # 英文模式
            r'(?:what(?:\'s| is)?|meaning|explain|define)(?:\s+the)?\s+(?:meaning|purpose|use|function|command)(?:\s+of)?\s+([a-zA-Z0-9\s]+)',
            r'(?:how\s+to\s+use|how\s+do\s+I\s+use)\s+([a-zA-Z0-9\s]+)',
            r'(?:command|syntax|usage)\s+for\s+([a-zA-Z0-9\s]+)',
            # 中文模式
            r'(?:什么意思|解释一下|什么是|啥是|的含义)(?:命令)?\s*([a-zA-Z0-9\u4e00-\u9fff\s]+)',
            r'([a-zA-Z0-9\s]+)(?:是什么意思|什么意思|的命令|怎么用)'
        ]
        
        for pattern in query_patterns:
            match = re.search(pattern, question, re.IGNORECASE)
            if match:
                extracted = match.group(1).strip()
                # 清理结果：移除多余空格和可能的尾随词语
                clean_cmd = re.sub(r'\s+', ' ', extracted)
                clean_cmd = re.sub(r'\s*(?:command|cmd|命令)?$', '', clean_cmd)
                metadata['query_cmd'] = clean_cmd
                break
        return metadata
    
        # 如果没有匹配模式，尝试直接提取看起来像命令的部分
        # return self.fallback_extract(question)
        

    def _match_filters(self, doc_metadata, filters):
        """Check if document metadata matches filter conditions"""
        for key, value in filters.items():
            if key == 'section':
                doc_section = doc_metadata.get('section', '')
                if not (value in doc_section or doc_section.startswith(value) or value in doc_section.split()):
                    return False
            elif doc_metadata.get(key) != value:
                return False
        return True


    def _remove_metadata_terms(self, question: str, mode: str = 'basic') -> str:
        """Remove metadata terms from question
        
        Args:
            question: Input question
            mode: 'basic' for simple cleaning, 'similarity' for similarity search optimization
        """
        clean_question = question
        
        # Remove @3gpp prefix
        clean_question = re.sub(r'@3gpp\s*', '', clean_question, flags=re.IGNORECASE)
        
        # Remove spec numbers
        clean_question = re.sub(r'(?:TS|TR)?\s*\d{2}\.\d{3}', '', clean_question, flags=re.IGNORECASE)
        clean_question = re.sub(r'\b\d{5}\b', '', clean_question)
        
        # Remove version comparison phrases first (more specific patterns)
        clean_question = re.sub(r'between\s+[fghijk]\d{2}\s+and\s+[fghijk]\d{2}', '', clean_question, flags=re.IGNORECASE)
        clean_question = re.sub(r'between\s+[Rr]\d+\s+and\s+[Rr]\d+', '', clean_question, flags=re.IGNORECASE)
        clean_question = re.sub(r'between\s+[Rr]elease\s+\d+\s+and\s+[Rr]elease\s+\d+', '', clean_question, flags=re.IGNORECASE)
        
        # Remove remaining version numbers
        clean_question = re.sub(r'\b[fghijk]\d{2}\b', '', clean_question, flags=re.IGNORECASE)
        clean_question = re.sub(r'\b[Rr]\d+\b', '', clean_question)
        clean_question = re.sub(r'\b[Rr]elease\s+\d+\b', '', clean_question, flags=re.IGNORECASE)
        clean_question = re.sub(r'\b[Rr]el-?\d+\b', '', clean_question, flags=re.IGNORECASE)
        
        # Common template patterns
        basic_patterns = [
            r'what\s+are\s+the\s+', r'what\s+is\s+the\s+', r'what\s+',
            r'differences?\s+between\s+', r'difference\s+between\s+',
            r'compare\s+', r'comparison\s+', r'versions?\s+',
            r'between\s+versions?\s+', r'from\s+version\s+', r'to\s+version\s+',
        ]
        
        if mode == 'similarity':
            # More aggressive cleaning for similarity search
            similarity_patterns = basic_patterns + [
                r'what\s+are\s+the\s+differences?\s+in\s+', 
                r'what\s+are\s+the\s+differences?\s+between\s+',
                r'differences?\s+in\s+',
                r'comparison\s+of\s+',
                r'\s+between\s+',
                r'\s+in\s+$'  # trailing 'in'
            ]
            for pattern in similarity_patterns:
                clean_question = re.sub(pattern, ' ', clean_question, flags=re.IGNORECASE)
            
            # Clean up extra spaces and punctuation
            clean_question = re.sub(r'\s+', ' ', clean_question).strip()
            clean_question = re.sub(r'^what\s+', '', clean_question, flags=re.IGNORECASE)
            clean_question = re.sub(r'\?$', '', clean_question)
            clean_question = clean_question.strip()
            
            # If result is too short, extract technical terms
            if len(clean_question) < 3:
                technical_terms = re.findall(r'\b(?:RRC|NAS|PDCP|RLC|MAC|PHY|procedures?|protocol|signaling)\b', question, re.IGNORECASE)
                if technical_terms:
                    clean_question = ' '.join(technical_terms)
                else:
                    clean_question = 'procedures'
        else:
            # Basic cleaning for diff type detection
            for pattern in basic_patterns:
                clean_question = re.sub(pattern, ' ', clean_question, flags=re.IGNORECASE)
        
        # Clean up extra spaces
        clean_question = re.sub(r'\s+', ' ', clean_question).strip()
        return clean_question
    
    def _clean_question_for_similarity(self, question: str) -> str:
        """Clean question by removing metadata terms for better similarity search"""
        return self._remove_metadata_terms(question, mode='similarity')
    
    def _get_latest_version_docs(self, docs):
        """Filter documents to get latest version documents"""
        if not docs:
            return []
        
        # Group by spec and section
        groups = {}
        for doc in docs:
            spec = doc.metadata.get('spec_number', 'unknown')
            section = doc.metadata.get('section', 'unknown')
            key = f"{spec}_{section}"
            
            if key not in groups:
                groups[key] = []
            groups[key].append(doc)
        
        # Find latest version for each group
        latest_docs = []
        for group_docs in groups.values():
            latest_version = None
            latest_doc = None
            
            for doc in group_docs:
                version = doc.metadata.get('version') or doc.metadata.get('release', '')
                if latest_version is None or self._compare_versions(version, latest_version) == version:
                    latest_version = version
                    latest_doc = doc
            
            if latest_doc:
                latest_docs.append(latest_doc)
        
        return latest_docs
    
    def _filter_by_similarity_threshold(self, docs, question: str, threshold_ratio: float = 0.8):
        """Filter documents by similarity threshold for better relevance
        
        Args:
            docs: List of documents to filter
            question: Original question for similarity calculation
            threshold_ratio: Keep documents with similarity > max_similarity * threshold_ratio
        
        Returns:
            Filtered list of documents, ensuring at least 1 document is kept
        """
        if len(docs) <= 2:
            return docs  # Don't filter if we have very few documents
        
        try:
            # Calculate similarity scores for all documents
            doc_texts = [doc.page_content for doc in docs]
            doc_scores = []
            query_vector = self.embeddings.embed_query(question)
            
            for i, text in enumerate(doc_texts):
                doc_vector = self.embeddings.embed_query(text)
                similarity_score = np.dot(query_vector, doc_vector) / (np.linalg.norm(query_vector) * np.linalg.norm(doc_vector))
                doc_scores.append((i, similarity_score))
            
            # Find the maximum similarity score
            max_score = max(doc_scores, key=lambda x: x[1])[1]
            threshold = max_score * threshold_ratio
            
            # Filter documents above threshold
            filtered_indices = [i for i, score in doc_scores if score >= threshold]
            
            # Ensure at least 1 document is kept (the best one)
            if not filtered_indices:
                best_idx = max(doc_scores, key=lambda x: x[1])[0]
                filtered_indices = [best_idx]
            
            filtered_docs = [docs[i] for i in filtered_indices]
            
            logger.debug(f"Similarity filtering: {len(docs)} -> {len(filtered_docs)} docs (threshold: {threshold:.3f}, max_score: {max_score:.3f})")
            return filtered_docs
            
        except Exception as e:
            logger.error(f"Error in similarity filtering: {str(e)}")
            return docs  # Return original docs if filtering fails

    def search_with_metadata(self, question: str, metadata: dict, intent: str, k: int = 10):
        """Metadata-based precise retrieval
        
        For questions with metadata (spec numbers, versions, sections), this method:
        1. First filters documents using metadata to find relevant content
        2. Then uses cleaned question (without metadata terms) for similarity search within filtered content
        """
        # 获取所有文档 - 兼容不同版本的FAISS
        try:
            if hasattr(self.vector_store, 'docstore') and hasattr(self.vector_store.docstore, '_dict'):
                all_docs = self.vector_store.docstore._dict
            elif hasattr(self.vector_store, 'docstore') and hasattr(self.vector_store.docstore, 'docs'):
                all_docs = self.vector_store.docstore.docs
            else:
                # 如果无法直接访问，使用相似性搜索作为后备
                logger.warning("Cannot access docstore directly, using similarity search fallback")
                return self.similarity_search(question, intent, k=k, metadata=metadata)
        except AttributeError as e:
            logger.error(f"Error accessing vector store docstore: {e}")
            return self.similarity_search(question, intent, k=k, metadata=metadata)
        all_filtered_docs = []
        
        # Clean the question by removing metadata terms for better similarity search
        clean_question = self._clean_question_for_similarity(question)
        logger.debug(f"Original question: '{question}'")
        logger.debug(f"Cleaned question for similarity: '{clean_question}'")
  
        filters = {}
        all_filtered_docs = []
        for doc in all_docs.values():
            if self._match_filters(doc.metadata, filters):
                all_filtered_docs.append(doc)
        
        # Apply secondary similarity filtering when too many documents
        # Use cleaned question for better similarity matching
        similarity_threshold = 20
        if len(all_filtered_docs) > similarity_threshold:
            # Use HTTP client for similarity filtering
            query_vector = self.embeddings.embed_query(clean_question)
            doc_scores = []
            
            for i, doc in enumerate(all_filtered_docs):
                doc_vector = self.embeddings.embed_query(doc.page_content)
                similarity = np.dot(query_vector, doc_vector) / (np.linalg.norm(query_vector) * np.linalg.norm(doc_vector))
                doc_scores.append((i, similarity))
            
            # Sort by similarity and take top documents
            doc_scores.sort(key=lambda x: x[1], reverse=True)
            selected_indices = [i for i, _ in doc_scores[:similarity_threshold]]
            all_filtered_docs = [all_filtered_docs[i] for i in selected_indices]
            logger.debug(f"Applied similarity filtering with cleaned question, reduced to {len(all_filtered_docs)} docs")
        
        return all_filtered_docs[:k]

    def similarity_search(self, question: str, intent: str, k: int = 10, metadata: dict = None):
        """Similarity-based retrieval
        
        For questions without metadata, use original question.
        For questions with metadata, this method should not be called as search_with_metadata handles it.
        """
        try:
            # Use original question for pure similarity search (no metadata case)
            search_query = question
            
            # If metadata exists, clean the question for better similarity matching
            if metadata and any(key in metadata for key in ['spec_number', 'version', 'release', 'section']):
                search_query = self._clean_question_for_similarity(question)
                logger.debug(f"Using cleaned question for similarity search: '{question}' -> '{search_query}'")
            
            all_filtered_docs = self.vector_store.similarity_search(search_query, k=k*3)

            return all_filtered_docs[:k]
        
        except Exception as e:
            logger.error(f"Error in similarity search: {str(e)}")
            return []
        
    def retrieve(self, state: State):
        """Enhanced retrieval logic"""
        question = state["question"]
        
        intent = self.detect_intent(question)
        logger.debug(f"Detected intent: {intent}")
        print(f"Detected intent: {intent}")
        
        metadata = self.extract_metadata(question)
        logger.debug(f"Extracted metadata: {metadata}")

        if metadata:
            retrieved_docs = self.search_with_metadata(question, metadata, intent, k=10)
        else:
            retrieved_docs = self.similarity_search(question, intent, k=10, metadata=metadata)
        
        # Apply similarity threshold filtering for specific intent types
        if intent == 'general' or (intent == 'version_diff' and metadata):
            diff_type = self.detect_diff_type(question, metadata) if metadata and intent == 'version_diff' else None
            if intent == 'general' or diff_type == 'version_diff_topic':
                # Use cleaned question for similarity filtering
                clean_question = self._clean_question_for_similarity(question)
                retrieved_docs = self._filter_by_similarity_threshold(retrieved_docs, clean_question)
                logger.debug(f"Applied similarity threshold filtering for {intent} intent")
        
        # Include metadata with content for better source attribution
        context_with_metadata = []
        for doc in retrieved_docs:
            metadata_info = f"[Source: TS {doc.metadata.get('spec_number', 'unknown')} version {doc.metadata.get('version', 'unknown')} - {doc.metadata.get('section', 'unknown')}]"
            context_with_metadata.append(f"{metadata_info}: {doc.page_content}")
        state["context"] = context_with_metadata
        state["context_docs"] = retrieved_docs
        state["sources"] = [doc.metadata for doc in retrieved_docs]
        state["intent"] = intent
        state["metadata"] = metadata
        
        
        # retrieved_docs = self.vector_store.agent_search(question,10,intent=intent,metadata=metadata)
        
        # # Include metadata with content for better source attribution

        
        # context_with_metadata = []
        # for doc in retrieved_docs:
        #     metadata_info = f"[Source: TS {doc.metadata.get('spec_number', 'unknown')} version {doc.metadata.get('version', 'unknown')} - {doc.metadata.get('section', 'unknown')}]"
        #     context_with_metadata.append(f"{metadata_info}: {doc.page_content}")
        # state["context"] = context_with_metadata
        # state["context_docs"] = retrieved_docs
        # state["sources"] = [doc.metadata for doc in retrieved_docs]
        # state["intent"] = intent
        # state["metadata"] = metadata
        
        return state

    def generate(self, state: State):
        """Enhanced generation logic"""
        question = state["question"]
        intent = state.get("intent", "general")
        chat_history = state["chat_history"]
        sources = state.get("sources", [])
        context_docs = state.get("context_docs", [])
        metadata = state.get("metadata", {})
        
        formatted_history = "\n".join([
            f"Human: {ex['human']}" if ex["type"] == "human" else f"AI: {ex['ai']}"
            for ex in chat_history[-5:]
        ])
        
        # below parameter can be used for feature test
 
        if intent == 'systemCons':
            prompt = self.sysCon_prompt
            context = "\n\n".join(state["context"])

            # Extract the system constant ID for the prompt
            syscon_id = metadata.get('syscons_id', 'Unknown')

            messages = prompt.invoke({
                "question": question,
                "context": context,
                "chat_history": formatted_history
            })
            

        else:
            prompt = self.general_prompt
            context = "\n\n".join(state["context"])
            messages = prompt.invoke({
                "question": question,
                "context": context,
                "chat_history": formatted_history
            })


        response = self.llm.invoke(messages).strip()

        
        # Generate citations
        
        citation_lines = []
        if sources:            
             for src in sources:
                 source_url = src.get('source', '')
                 citation = f"- ({source_url})"
                 citation_lines.append(citation)
                 citation_text = "\n\nReferences:\n" + "\n".join(citation_lines) if citation_lines else ""
            
        else:
            citation_text = "\n\nReferences: No sources found"
        
        return {"answer": response + citation_text}

    def run(self, question: str, chat_history: List[Dict]):
        response = self.graph.invoke({
            "question": question,
            "context": [],
            "sources": [],
            "answer": "",
            "chat_history": chat_history,
            "intent": "",
            "context_docs": [],  
            "metadata": {}   
        })
        logger.debug(f"Generated response: {response['answer']}")
        return response
       
    