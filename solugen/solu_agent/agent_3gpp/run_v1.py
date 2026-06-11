import json
import re
from abc import ABC, abstractmethod
from langchain_core.prompts import PromptTemplate
from langchain_ollama import OllamaLLM, OllamaEmbeddings
from langchain_community.vectorstores import FAISS
from langgraph.graph import START, StateGraph
from langchain_core.messages import HumanMessage, AIMessage
from typing import Dict, List, TypedDict
import os
import sys
import numpy as np

# Add parent directories to path
parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if parent_dir not in sys.path:
    sys.path.append(parent_dir)

root_dir = os.path.dirname(parent_dir)
if root_dir not in sys.path:
    sys.path.append(root_dir)

from conf.manager import Config
from common.logger import logger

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

class Agent3GPP:
    def introduction(self) -> str:
        return "I am the 3GPP standard expert agent."
    
    def __init__(self):
        logger.debug(f"Creating {self.__class__.__name__}")

        self.config = Config.getInstance().config
        gpp_config = self.config.get('3gpp', {}) 
        
        ollama_base_url = gpp_config.get('llm_url', '')
        llm_model = gpp_config.get('llm_model', 'llama3:instruct')  
        embedding_model = gpp_config.get('embedding_model', 'nomic-embed-text')
        local_embedding_vector_path = gpp_config.get('local_embedding_vector_path')  

        # Initialize models and vector store
        self.llm = OllamaLLM(model=llm_model, base_url=ollama_base_url, temperature=0.1)
        self.embeddings = OllamaEmbeddings(model=embedding_model, base_url=ollama_base_url)
        self.vector_store = FAISS.load_local(
            local_embedding_vector_path, 
            self.embeddings, 
            allow_dangerous_deserialization=True
        )
        
        self.release_version_map = self._load_release_version_map()
        self._init_prompts()
        self._init_graph()
    
    def _load_release_version_map(self):
        """Load Release to latest version mapping"""
        try:
            current_dir = os.path.dirname(os.path.abspath(__file__))
            processed_version_path = os.path.join(current_dir, "3gpp_processed_versions.json")
            with open(processed_version_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # Build mapping: {spec_number: {release: latest_version}}
            release_map = {}
            for spec_number, spec_data in data.items():
                release_map[spec_number] = {}
                for release, versions in spec_data.items():
                    if versions:
                        latest_version = max(versions, key=lambda v: (v[0], int(v[1:])))
                        release_map[spec_number][release] = latest_version
            
            logger.debug(f"Loaded release-version mapping for {len(release_map)} specs")
            return release_map
        except Exception as e:
            logger.error(f"Failed to load release-version mapping: {e}")
            return {}
    
    def _init_prompts(self):
        """Initialize prompt templates"""
        self.general_prompt_template = """
        You are a 3GPP standards expert. Answer the question based on the provided documents.
        
        CRITICAL: Answer ONLY the current question below. Do NOT repeat or reference content from previous conversations unless directly relevant to the current question.
        
        Guidelines:
        - Focus exclusively on the current question and provided context
        - Quote directly from documents when relevant
        - When referencing tables, figures, or sections, you MUST use the correct 3GPP standard number from the source document metadata
        - If information is missing, state this clearly
        - For greetings, respond politely and offer to help with 3GPP questions
        - For non-3GPP questions, redirect to 3GPP topics politely
        - Provide natural, readable responses that interpret and explain information clearly while maintaining technical accuracy
        - Do NOT copy phrases, sentences, or references from previous conversation history

        Previous conversation (for context only):
        {chat_history}

        Current context documents: {context}

        Current question: {question}

        Answer the current question based only on the current context:
        """

        self.full_diff_prompt_template = """
You are a 3GPP standards expert. I will provide you with content from two versions of the same specification.

Analyze the main differences between these two versions and provide a concise and thorough summary report.

Important Note: Due to the large size of 3GPP standards, only a subset of sections could be retrieved and analyzed. The comparison below is based on the available sections that were found to be most relevant to your query.

The format is: 【Section Name】: 【Section Content】

Version {v_from} (Retrieved Sections):
{context1}

Version {v_to} (Retrieved Sections):
{context2}

**Answer Instructions**: 
- Compare the corresponding sections between the two versions (sections are aligned by name)
- Focus on the main differences and changes
- Note that this analysis covers only the retrieved sections, not the entire specification
- When referencing tables, figures, or sections, you MUST use the correct 3GPP standard number from the source document metadata.
- Provide natural, readable responses. Don't just copy raw table content or technical specifications verbatim. Instead, interpret and explain the information in a clear, conversational manner while maintaining technical accuracy.
- Keep your answer concise and avoid detailed section-by-section enumeration.

Question: {question}

Your analysis (start with a note about length limitations and partial coverage):
        """
        
        self.topic_diff_prompt_template = """
You are a 3GPP standards expert. I need you to compare how a specific technical topic is handled in two different versions of the same specification.

Topic of Interest: {topic}

Version {v_from} Content:
{context1}

Version {v_to} Content:
{context2}

Think about questions like:
1. How does the topic "{topic}" differ between version {v_from} and version {v_to}?
2. What are the key changes, additions, or modifications?
3. What is the impact of these changes?

Focus specifically on the technical topic "{topic}" and provide a clear comparison.

Note: 
- When referencing tables, figures, or sections, you MUST use the correct 3GPP standard number from the source document metadata.
- Provide natural, readable responses. Don't just copy raw table content or technical specifications verbatim. Instead, interpret and explain the information in a clear, conversational manner while maintaining technical accuracy.

Original Question: {question}

Your analysis:
        """
        
        self.section_diff_prompt_template = """
You are a 3GPP standards expert. I will provide you with the same section from two different versions of a specification.

Section: {section}

Version {v_from} Content:
{context1}

Version {v_to} Content:
{context2}

Compare these two versions of the section and provide a detailed comparison focusing on the exact differences in this section.

Note:
- When referencing tables, figures, or sections, you MUST use the correct 3GPP standard number from the source document metadata.
- Provide natural, readable responses. Don't just copy raw table content or technical specifications verbatim. Instead, interpret and explain the information in a clear, conversational manner while maintaining technical accuracy.

Original Question: {question}

Your analysis:
        """
        
        self.same_version_prompt_template = """
You are a 3GPP standards expert. The user is asking about differences between the same version ({version}) of a specification.

Content from version {version}:
{context}

Since both versions are identical ({version}), there are no differences to compare. Please explain this to the user and offer to help with:
1. Information about the content in this version
2. Comparison with a different version if they specify one
3. General questions about the specification

Original Question: {question}

Your response:
        """

        self.general_prompt = PromptTemplate(
            template=self.general_prompt_template, 
            input_variables=["context", "question", "chat_history"]
        )
        self.diff_prompt = PromptTemplate(
            template=self.full_diff_prompt_template, 
            input_variables=["context1", "context2", "question", "v_from", "v_to"]
        )
        self.topic_diff_prompt = PromptTemplate(
            template=self.topic_diff_prompt_template, 
            input_variables=["context1", "context2", "question", "topic", "v_from", "v_to"]
        )
        self.section_diff_prompt = PromptTemplate(
            template=self.section_diff_prompt_template, 
            input_variables=["context1", "context2", "question", "section", "v_from", "v_to"]
        )
        self.same_version_prompt = PromptTemplate(
            template=self.same_version_prompt_template, 
            input_variables=["context", "question", "version"]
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
        
        # Overview patterns
        spec_patterns = r'(?:TS|TR)?\s*\d{2}\.\d{3}|\d{5}'
        overview_patterns = [
            rf'what is .*?({spec_patterns}).* about\??$',
            rf'what does .*?({spec_patterns}).* contain\??$',
            rf'what is .*?({spec_patterns}).* for\??$',
            rf'purpose of .*?({spec_patterns}).*\??$',
            rf'overview of .*?({spec_patterns}).*\??$'
        ]
        
        for pattern in overview_patterns:
            if re.search(pattern, question_lower, re.IGNORECASE):
                return 'overview'
        
        # Version comparison keywords
        diff_keywords = [
            'difference', 'differences', 'differ',
            'change', 'changes', 'changed', 'what changed',
            'compare', 'comparison', 'vs', 'versus',
            'between versions', 'between version',
            'from version', 'to version',
            'update', 'updated', 'modification',
            'new in', 'added in', 'removed in'
        ]
        
        # Version comparison patterns
        version_pairs = [
            r'between\s+([fghijk]\d{2})\s+and\s+([fghijk]\d{2})',
            r'versions?\s+([fghijk]\d{2})\s+and\s+([fghijk]\d{2})',
            r'([fghijk]\d{2})\s+and\s+([fghijk]\d{2})',
            r'between\s+([Rr]\d+)\s+and\s+([Rr]\d+)',
            r'versions?\s+([Rr]\d+)\s+and\s+([Rr]\d+)',
            r'\b([Rr]\d+)\s+and\s+([Rr]\d+)\b',
            r'between\s+[Rr]elease\s+(\d+)\s+and\s+[Rr]elease\s+(\d+)',
            r'versions?\s+[Rr]elease\s+(\d+)\s+and\s+[Rr]elease\s+(\d+)',
            r'[Rr]elease\s+(\d+)\s+and\s+[Rr]elease\s+(\d+)',
            r'between\s+[Rr]el-?(\d+)\s+and\s+[Rr]el-?(\d+)',
            r'versions?\s+[Rr]el-?(\d+)\s+and\s+[Rr]el-?(\d+)',
            r'[Rr]el-?(\d+)\s+and\s+[Rr]el-?(\d+)'
        ]
        
        has_diff_keyword = any(keyword in question_lower for keyword in diff_keywords)
        has_version_pair = any(re.search(pattern, question_lower) for pattern in version_pairs)
        
        return 'version_diff' if (has_diff_keyword and has_version_pair) else 'general'
    
    def detect_diff_type(self, question: str, metadata: dict) -> str:
        """Distinguish version comparison question types"""
        # Check for both version and release comparisons
        has_version_pair = (metadata.get('from_version') and metadata.get('to_version')) or \
                          (metadata.get('from_release') and metadata.get('to_release'))
        
        if not has_version_pair:
            return 'general'
        
        # Check if there's substantial content after removing spec numbers and versions
        clean_question = question.lower()
        
        # Remove common version comparison template words
        template_words = [
            'differences between', 'compare', 'vs', 'versus',
            'what are the differences', 'differences',
            'differently', 'difference',
            metadata.get('spec_number', '').lower(),
            metadata.get('from_version', '').lower(), 
            metadata.get('to_version', '').lower(),
            metadata.get('from_release', '').lower(),
            metadata.get('to_release', '').lower(),
            'tr', 'ts', 'in', 'of', 'the', 'and', 'between',
            'versions', 'what', 'changed', '@3gpp',
            'are', 'is'
        ]
        
        for word in template_words:
            if word:  # Only process non-empty words
                clean_question = clean_question.replace(word, ' ')
        
        remaining_words = [w for w in clean_question.split() if len(w) > 2]
        
        # If substantial content remains after removing template words, it's topic-specific comparison
        if len(remaining_words) > 0:
            return 'version_diff_topic'  # e.g., "ways of working of RRC"
        else:
            return 'version_diff_full'   # e.g., pure standard comparison

    def extract_metadata(self, question: str) -> dict:
        """Extract metadata from question"""
        metadata = {}
        
        # Extract spec number
        spec_patterns = [
            r'(?:TS|TR)\s*(\d{2}\.\d{3})',
            r'\b(\d{2}\.\d{3})\b',
            r'\b(\d{5})\b'
        ]
        for pattern in spec_patterns:
            match = re.search(pattern, question, re.IGNORECASE)
            if match:
                spec = match.group(1)
                if '.' not in spec and len(spec) == 5:
                    spec = f"{spec[:2]}.{spec[2:]}"
                metadata['spec_number'] = spec
                break
        
        # Extract version pairs
        version_pair_patterns = [
            r'between\s+([fghijk]\d{2})\s+and\s+([fghijk]\d{2})',
            r'versions?\s+([fghijk]\d{2})\s+and\s+([fghijk]\d{2})',
            r'([fghijk]\d{2})\s+and\s+([fghijk]\d{2})',
            r'between\s+([Rr]\d+)\s+and\s+([Rr]\d+)',
            r'versions?\s+([Rr]\d+)\s+and\s+([Rr]\d+)',
            r'\b([Rr]\d+)\s+and\s+([Rr]\d+)\b',
            r'between\s+[Rr]elease\s+(\d+)\s+and\s+[Rr]elease\s+(\d+)',
            r'versions?\s+[Rr]elease\s+(\d+)\s+and\s+[Rr]elease\s+(\d+)',
            r'[Rr]elease\s+(\d+)\s+and\s+[Rr]elease\s+(\d+)',
            r'between\s+[Rr]el-?(\d+)\s+and\s+[Rr]el-?(\d+)',
            r'versions?\s+[Rr]el-?(\d+)\s+and\s+[Rr]el-?(\d+)',
            r'[Rr]el-?(\d+)\s+and\s+[Rr]el-?(\d+)'
        ]
        for pattern in version_pair_patterns:
            match = re.search(pattern, question, re.IGNORECASE)
            if match:
                v1, v2 = match.group(1).lower(), match.group(2).lower()
                if self._is_release_format(v1) and self._is_release_format(v2):
                    num1 = self._extract_release_number(v1)
                    num2 = self._extract_release_number(v2)
                    if num1 is not None and num2 is not None:
                        metadata['from_release'] = f"R{min(num1, num2)}"
                        metadata['to_release'] = f"R{max(num1, num2)}"
                else:
                    metadata['from_version'] = v1 if v1 <= v2 else v2
                    metadata['to_version'] = v2 if v1 <= v2 else v1
                break
        
        # Extract single version if no pair found
        if 'from_version' not in metadata and 'from_release' not in metadata:
            single_version = re.search(r'\b([fghijk]\d{2})\b', question, re.IGNORECASE)
            if single_version:
                metadata['version'] = single_version.group(1).lower()
            else:
                release_patterns = [
                    r'\b([Rr]\d+)\b',
                    r'\b[Rr]elease\s+(\d+)\b',
                    r'\b[Rr]el-?(\d+)\b'
                ]
                for pattern in release_patterns:
                    single_release = re.search(pattern, question, re.IGNORECASE)
                    if single_release:
                        release_num = single_release.group(1)
                        if release_num.isdigit():
                            metadata['release'] = f"R{release_num}"
                        else:
                            metadata['release'] = release_num.upper()
                        break
        
        # Extract section information
        section_patterns = [
            r'section\s+"([^"]+)"',
            r'section\s+(\d+(?:\.\d+)*)',
            r'chapter\s+(\d+)',
            r'annex\s+([A-Z])'
        ]
        for pattern in section_patterns:
            match = re.search(pattern, question, re.IGNORECASE)
            if match:
                metadata['section'] = match.group(1)
                break
        
        return metadata
    
    def _is_release_format(self, version_str):
        """Check if it's Release format"""
        if not version_str:
            return False
        return version_str.isdigit() or version_str.lower().startswith('r')
    
    def _extract_release_number(self, version_str):
        """Extract number from various Release formats"""
        if not version_str:
            return None
        
        if version_str.isdigit():
            return int(version_str)
        
        if version_str.lower().startswith('r'):
            try:
                return int(version_str[1:])
            except ValueError:
                return None
        
        return None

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
    
    def _compare_versions(self, version1, version2):
        """Compare two version numbers and return the newer version"""
        if not version1:
            return version2
        if not version2:
            return version1
            
        # Handle Release versions (R15, R16, etc.)
        if version1.startswith('R') and version2.startswith('R'):
            try:
                num1 = int(version1[1:])
                num2 = int(version2[1:])
                return version1 if num1 > num2 else version2
            except ValueError:
                return version2
        
        # Handle letter+number versions (f10, g00, etc.)
        if len(version1) >= 3 and len(version2) >= 3:
            try:
                letter1, letter2 = version1[0].lower(), version2[0].lower()
                if letter1 != letter2:
                    return version1 if letter1 > letter2 else version2
                
                num1 = int(version1[1:])
                num2 = int(version2[1:])
                return version1 if num1 > num2 else version2
            except (ValueError, IndexError):
                return version2
        
        return version1 if version1 > version2 else version2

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
            
            for i, text in enumerate(doc_texts):
                temp_store = FAISS.from_texts([text], self.embeddings)
                scores = temp_store.similarity_search_with_score(question, k=1)
                similarity_score = 1.0 - scores[0][1] if scores else 0.0  # Convert distance to similarity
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
        all_docs = self.vector_store.docstore._dict
        all_filtered_docs = []
        
        # Clean the question by removing metadata terms for better similarity search
        clean_question = self._clean_question_for_similarity(question)
        logger.debug(f"Original question: '{question}'")
        logger.debug(f"Cleaned question for similarity: '{clean_question}'")
        
        if intent == 'version_diff':
            diff_type = self.detect_diff_type(question, metadata)
            logger.debug(f"Detected diff type: {diff_type}")
            
            # Build filter conditions for source and target versions
            from_filters = {}
            to_filters = {}
            
            if 'from_version' in metadata and 'to_version' in metadata:
                from_filters['version'] = metadata['from_version']
                to_filters['version'] = metadata['to_version']
            elif 'from_release' in metadata and 'to_release' in metadata:
                spec_number = metadata.get('spec_number')
                from_release = metadata['from_release']
                to_release = metadata['to_release']
                
                if spec_number and spec_number in self.release_version_map:
                    spec_releases = self.release_version_map[spec_number]
                    from_version = spec_releases.get(from_release)
                    to_version = spec_releases.get(to_release)
                    
                    if from_version and to_version:
                        from_filters['version'] = from_version
                        to_filters['version'] = to_version
                        logger.debug(f"Converted {spec_number} {from_release} -> {from_version}, {to_release} -> {to_version}")
                    else:
                        logger.warning(f"Could not find version mapping for {spec_number} {from_release} or {to_release}")
                        return []
                else:
                    logger.warning(f"No release mapping found for spec {spec_number}")
                    return []
            else:
                return []
            
            # Apply common filter conditions
            if 'spec_number' in metadata:
                from_filters['spec_number'] = metadata['spec_number']
                to_filters['spec_number'] = metadata['spec_number']
            if 'section' in metadata:
                from_filters['section'] = metadata['section']
                to_filters['section'] = metadata['section']
            
            # Retrieve documents for both versions
            for doc in all_docs.values():
                if self._match_filters(doc.metadata, from_filters):
                    all_filtered_docs.append(doc)
            
            for doc in all_docs.values():
                if self._match_filters(doc.metadata, to_filters):
                    all_filtered_docs.append(doc)
            
            if diff_type == 'version_diff_same':
                # Same version comparison - return empty or single version docs
                logger.debug("Same version comparison detected - no differences expected")
                return all_filtered_docs[:k//2]  # Return some docs from one version only
            elif diff_type == 'version_diff_section':
                # Direct section comparison - no similarity ranking needed
                logger.debug("Direct section comparison - using all matched documents")
                return all_filtered_docs
            elif diff_type == 'version_diff_full':
                return all_filtered_docs
            elif diff_type == 'version_diff_topic':
                # Group documents by section for both versions
                from_sections = {}
                to_sections = {}
                
                for doc in all_filtered_docs:
                    doc_version = doc.metadata.get('version') or doc.metadata.get('release')
                    section = doc.metadata.get('section', 'Unknown')
                    
                    if doc_version == from_filters.get('version') or doc_version == from_filters.get('release'):
                        from_sections[section] = doc
                    elif doc_version == to_filters.get('version') or doc_version == to_filters.get('release'):
                        to_sections[section] = doc
                
                # Find common sections and create section pairs
                common_sections = set(from_sections.keys()) & set(to_sections.keys())
                section_pairs = [(from_sections[sec], to_sections[sec]) for sec in common_sections]
                
                # Use similarity search to select most relevant section pairs for topic-specific comparison
                if len(section_pairs) > k // 2:
                    pair_texts = [f"{pair[0].page_content} {pair[1].page_content}" for pair in section_pairs]
                    pair_scores = []
                    
                    for i, text in enumerate(pair_texts):
                        temp_store = FAISS.from_texts([text], self.embeddings)
                        scores = temp_store.similarity_search_with_score(clean_question, k=1)
                        pair_scores.append((i, scores[0][1] if scores else float('inf')))
                    
                    pair_scores.sort(key=lambda x: x[1])
                    selected_pairs = [section_pairs[i] for i, _ in pair_scores[:k//2]]
                elif len(section_pairs) > 1:
                    # Even with fewer pairs, use clean question for better similarity ranking
                    pair_texts = [f"{pair[0].page_content} {pair[1].page_content}" for pair in section_pairs]
                    pair_scores = []
                    
                    for i, text in enumerate(pair_texts):
                        temp_store = FAISS.from_texts([text], self.embeddings)
                        scores = temp_store.similarity_search_with_score(clean_question, k=1)
                        pair_scores.append((i, scores[0][1] if scores else float('inf')))
                    
                    # Sort by similarity score (lower is better) and take all pairs (already sorted by relevance)
                    pair_scores.sort(key=lambda x: x[1])
                    selected_pairs = [section_pairs[i] for i, _ in pair_scores]
                else:
                    selected_pairs = section_pairs
                
                # Flatten pairs into final document list
                all_filtered_docs = []
                for from_doc, to_doc in selected_pairs:
                    all_filtered_docs.extend([from_doc, to_doc])
                
                logger.debug(f"Selected {len(selected_pairs)} section pairs ({len(all_filtered_docs)} documents) using clean question")
                return all_filtered_docs
            else:
                # Fallback to full diff
                return all_filtered_docs
        
        else:
            filters = {}
            has_version_filter = False
            
            if 'version' in metadata:
                filters['version'] = metadata['version']
                has_version_filter = True
            elif 'release' in metadata:
                filters['release'] = metadata['release']
                has_version_filter = True
            
            if 'spec_number' in metadata:
                filters['spec_number'] = metadata['spec_number']
            if 'section' in metadata:
                filters['section'] = metadata['section']
            
            if intent == 'overview' and 'section' not in metadata:
                filters['section'] = '1 Scope'
            
            if not has_version_filter:
                candidate_docs = []
                for doc in all_docs.values():
                    temp_filters = {k: v for k, v in filters.items() if k not in ['version', 'release']}
                    if self._match_filters(doc.metadata, temp_filters):
                        candidate_docs.append(doc)
                
                all_filtered_docs = self._get_latest_version_docs(candidate_docs)
            else:
                for doc in all_docs.values():
                    if self._match_filters(doc.metadata, filters):
                        all_filtered_docs.append(doc)
        
        # Apply secondary similarity filtering when too many documents
        # Use cleaned question for better similarity matching
        similarity_threshold = 20
        if len(all_filtered_docs) > similarity_threshold:
            temp_texts = [doc.page_content for doc in all_filtered_docs]
            temp_metadatas = [doc.metadata for doc in all_filtered_docs]
            temp_store = FAISS.from_texts(temp_texts, self.embeddings, metadatas=temp_metadatas)
            
            # Use cleaned question for similarity search within filtered documents
            similar_docs = temp_store.similarity_search(clean_question, k=similarity_threshold)
            all_filtered_docs = similar_docs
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
            
            docs = self.vector_store.similarity_search(search_query, k=k*3)
            
            has_version_filter = False
            if metadata:
                has_version_filter = 'version' in metadata or 'release' in metadata
            
            if not has_version_filter:
                docs = self._get_latest_version_docs(docs)
            
            return docs[:k]
        except Exception as e:
            logger.error(f"Error in similarity search: {str(e)}")
            return []

    def retrieve(self, state: State):
        """Enhanced retrieval logic"""
        question = state["question"]
        
        intent = self.detect_intent(question)
        logger.debug(f"Detected intent: {intent}")
        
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
        
        spec = metadata.get('spec_number', '')
        v_from = metadata.get('from_version') or metadata.get('from_release', '')
        v_to = metadata.get('to_version') or metadata.get('to_release', '')
        section = metadata.get('section', '')

        if intent == 'version_diff':
            # Check if this is a topic-specific comparison
            diff_type = self.detect_diff_type(question, metadata) if metadata else 'version_diff_full'
            
            if diff_type == 'version_diff_same':
                # Handle same version case with specialized prompt
                prompt = self.same_version_prompt
                logger.debug(f"Same version detected - using same_version_prompt")
            elif diff_type == 'version_diff_section':
                # Direct section comparison with specialized prompt
                prompt = self.section_diff_prompt
                section_name = metadata.get('section', 'Unknown Section')
                logger.debug(f"Direct section comparison - using section_diff_prompt for section: {section_name}")
            elif diff_type == 'version_diff_topic':
                prompt = self.topic_diff_prompt
                # Extract the clean topic for focused comparison
                topic = self._clean_question_for_similarity(question)
                logger.debug(f"Using topic_diff_prompt with topic: '{topic}'")
            else:
                prompt = self.diff_prompt
                logger.debug(f"Using standard diff_prompt")
            
            from_docs = []
            to_docs = []
            
            for doc in context_docs:
                doc_version = doc.metadata.get('version')
                doc_release = doc.metadata.get('release')
                
                if (doc_version == v_from) or (doc_release == v_from):
                    from_docs.append(doc)
                elif (doc_version == v_to) or (doc_release == v_to):
                    to_docs.append(doc)
            
            # For version_diff_full, align sections and limit to ensure one-to-one correspondence
            if diff_type == 'version_diff_full':
                from_sections = {}
                for doc in from_docs:
                    section = doc.metadata.get('section', 'Unknown')
                    from_sections[section] = doc
                
                to_sections = {}
                for doc in to_docs:
                    section = doc.metadata.get('section', 'Unknown')
                    to_sections[section] = doc
                
                # Find common sections (one-to-one alignment)
                common_sections = set(from_sections.keys()) & set(to_sections.keys())
                
                # Limit to maximum 10 section pairs to control context size
                max_sections = 10
                if len(common_sections) > max_sections:
                    # Sort sections and take first N (prioritize earlier sections)
                    sorted_common = sorted(common_sections, key=lambda x: (x.split()[0] if x.split() and x.split()[0].replace('.', '').isdigit() else '999', x))
                    common_sections = set(sorted_common[:max_sections])
                    logger.debug(f"Limited to {max_sections} section pairs from {len(sorted_common)} available")
                
                # Build aligned contexts
                context1_parts = []
                context2_parts = []
                for section in sorted(common_sections, key=lambda x: (x.split()[0] if x.split() and x.split()[0].replace('.', '').isdigit() else '999', x)):
                    if 'change history' not in section.lower():
                        from_doc = from_sections[section]
                        to_doc = to_sections[section]
                        from_metadata = f"[Source: TS {from_doc.metadata.get('spec_number', 'unknown')} v{from_doc.metadata.get('version', 'unknown')}]"
                        to_metadata = f"[Source: TS {to_doc.metadata.get('spec_number', 'unknown')} v{to_doc.metadata.get('version', 'unknown')}]"
                        context1_parts.append(f"【{section}】 {from_metadata}: 【{from_doc.page_content}】")
                        context2_parts.append(f"【{section}】 {to_metadata}: 【{to_doc.page_content}】")
                
                context1 = "\n\n".join(context1_parts) if context1_parts else "[No sections found]"
                context2 = "\n\n".join(context2_parts) if context2_parts else "[No sections found]"
                
                logger.debug(f"Aligned {len(context1_parts)} section pairs for version_diff_full comparison")
            else:
                # Original logic for other diff types
                from_sections = {}
                for doc in from_docs:
                    section = doc.metadata.get('section', 'Unknown')
                    from_sections[section] = doc
                
                context1_parts = []
                for section in sorted(from_sections.keys()):
                    if 'change history' not in section.lower():
                        from_doc = from_sections[section]
                        from_metadata = f"[Source: TS {from_doc.metadata.get('spec_number', 'unknown')} v{from_doc.metadata.get('version', 'unknown')}]"
                        context1_parts.append(f"【{section}】 {from_metadata}: 【{from_doc.page_content}】")
                context1 = "\n\n".join(context1_parts) if context1_parts else "[No sections found]"
                
                to_sections = {}
                for doc in to_docs:
                    section = doc.metadata.get('section', 'Unknown')
                    to_sections[section] = doc
                
                context2_parts = []
                for section in sorted(to_sections.keys()):
                    if 'change history' not in section.lower():
                        to_doc = to_sections[section]
                        to_metadata = f"[Source: TS {to_doc.metadata.get('spec_number', 'unknown')} v{to_doc.metadata.get('version', 'unknown')}]"
                        context2_parts.append(f"【{section}】 {to_metadata}: 【{to_doc.page_content}】")
                context2 = "\n\n".join(context2_parts) if context2_parts else "[No sections found]"
            
            if diff_type == 'version_diff_same':
                # For same version, use specialized same version prompt
                combined_context = "\n\n".join([context1, context2])
                messages = prompt.invoke({
                    "question": question,
                    "context": combined_context,
                    "version": v_from  # Same as v_to
                })
            elif diff_type == 'version_diff_section':
                # For section comparison, use specialized section prompt
                messages = prompt.invoke({
                    "question": question,
                    "context1": context1,
                    "context2": context2,
                    "section": section_name,
                    "v_from": v_from,
                    "v_to": v_to
                })
            elif diff_type == 'version_diff_topic':
                messages = prompt.invoke({
                    "question": question,
                    "context1": context1,
                    "context2": context2,
                    "topic": topic,
                    "v_from": v_from,
                    "v_to": v_to
                })
            else:  # version_diff_full
                messages = prompt.invoke({
                    "question": question,
                    "context1": context1,
                    "context2": context2,
                    "v_from": v_from,
                    "v_to": v_to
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
        if sources:
            citation_lines = []
            seen_sources = set()
            
            if intent == 'version_diff':
                if diff_type == 'version_diff_full':
                    # For version_diff_full, only cite at version level with source URLs
                    version_sources = {}
                    for src in sources:
                        spec_num = src.get('spec_number', 'unknown')
                        doc_version = src.get('version')
                        doc_release = src.get('release')
                        source_url = src.get('source', '')
                        
                        # Check if this document matches either v_from or v_to
                        matches_from = (doc_version == v_from) or (doc_release == v_from)
                        matches_to = (doc_version == v_to) or (doc_release == v_to)
                        
                        if matches_from or matches_to:
                            # Use the original v_from/v_to for display, but store actual doc version for dedup
                            display_version = v_from if matches_from else v_to
                            key = f"{spec_num}_{display_version}"
                            if key not in version_sources:
                                version_sources[key] = (spec_num, display_version, source_url)
                    
                    # Add citations for both versions with deduplication
                    for spec_num, version, source_url in sorted(version_sources.values()):
                        citation = f"- [3GPP {spec_num} (Version {version})]({source_url})" if source_url else f"- 3GPP {spec_num} (Version {version})"
                        citation_lines.append(citation)
                else:
                    # For other version diff types, use detailed section-level citations
                    from_sources_list = []
                    to_sources_list = []
                    from_sources_set = set()
                    to_sources_set = set()
                    
                    for src in sources:
                        spec_num = src.get('spec_number', 'unknown')
                        version = src.get('version') or src.get('release', 'unknown')
                        section_name = src.get('section', 'unknown')
                        source_url = src.get('source', '')
                        key = f"{spec_num}_{version}_{section_name}"
                        
                        if (version == v_from) or (src.get('release') == v_from):
                            if key not in from_sources_set:
                                from_sources_set.add(key)
                                citation = f"- [3GPP {spec_num} (Version {v_from}) Section {section_name}]({source_url})" if source_url else f"- 3GPP {spec_num} (Version {v_from}) Section {section_name}"
                                from_sources_list.append(citation)
                        elif (version == v_to) or (src.get('release') == v_to):
                            if key not in to_sources_set:
                                to_sources_set.add(key)
                                citation = f"- [3GPP {spec_num} (Version {v_to}) Section {section_name}]({source_url})" if source_url else f"- 3GPP {spec_num} (Version {v_to}) Section {section_name}"
                                to_sources_list.append(citation)
                    
                    max_citations = 10
                    for i in range(max_citations):
                        from_idx = i // 2
                        to_idx = i // 2
                        
                        if i % 2 == 0:
                            if from_idx < len(from_sources_list):
                                citation_lines.append(from_sources_list[from_idx])
                        else:
                            if to_idx < len(to_sources_list):
                                citation_lines.append(to_sources_list[to_idx])
            else:
                for src in sources[:10]:
                    spec_num = src.get('spec_number', 'unknown')
                    version = src.get('version', 'unknown')
                    section_name = src.get('section', 'unknown')
                    source_url = src.get('source', '')
                    source_key = f"{spec_num}_{version}_{section_name}"
                    if source_key not in seen_sources:
                        seen_sources.add(source_key)
                        if source_url:
                            citation_lines.append(f"- [3GPP {spec_num} (Version {version}) Section {section_name}]({source_url})")
                        else:
                            citation_lines.append(f"- 3GPP {spec_num} (Version {version}) Section {section_name}")
            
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