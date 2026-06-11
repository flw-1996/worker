"""Agent-specific query logic"""
import json
from typing import List, Dict, Any, Optional
from langchain_core.documents import Document
from langchain_community.vectorstores import FAISS
import re
from common.logger import logger
import os
import numpy as np

class AgentQueryHandler:
    """Agent query handler"""
    
    def __init__(self, vector_manager):
        self.vector_manager = vector_manager
        self.release_version_map = self._load_release_version_map()
        self.vector_store = None
        self.embeddings = self._get_embeddings("3gpp")
        
    def _get_embeddings(self, agent_type: str = "3gpp"):
        """Get embeddings for specific agent type"""
        return self.vector_manager.get_embeddings(agent_type)
    
 
        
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

    def _gpp_search_with_metadata(self, question: str, metadata: dict, intent: str, k: int = 10):
        """Metadata-based precise retrieval
        
        For questions with metadata (spec numbers, versions, sections), this method:
        1. First filters documents using metadata to find relevant content
        2. Then uses cleaned question (without metadata terms) for similarity search within filtered content
        """
        if not self.vector_store:
            self.vector_store = self.vector_manager.get_vector_store("3gpp")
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
            
            similar_docs = temp_store.similarity_search(clean_question, k=similarity_threshold)
            all_filtered_docs = similar_docs
            logger.debug(f"Applied similarity filtering with cleaned question, reduced to {len(all_filtered_docs)} docs")
        
        return all_filtered_docs[:k]

    def _gpp_similarity_search(self, question: str, k: int = 10, metadata: dict = None):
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
            
            if not self.vector_store:
                self.vector_store = self.vector_manager.get_vector_store("3gpp")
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
        
    def gpp_search(self, question: str,intent: str,  k: int = 10,metadata: dict = None) -> List[Document]:
        """3GPP Agent specific search"""
        # return docs
        if metadata:
            retrieved_docs = self._gpp_search_with_metadata(question,  metadata, intent, k)
        else:
            retrieved_docs = self._gpp_similarity_search(question, k, metadata)
        
        # Apply similarity threshold filtering for specific intent types
        if intent == 'general' or (intent == 'version_diff' and metadata):
            diff_type = self.detect_diff_type(question, metadata) if metadata and intent == 'version_diff' else None
            if intent == 'general' or diff_type == 'version_diff_topic':
                # Use cleaned question for similarity filtering
                clean_question = self._clean_question_for_similarity(question)
                retrieved_docs = self._filter_by_similarity_threshold(retrieved_docs, clean_question)
                logger.debug(f"Applied similarity threshold filtering for {intent} intent")
                
        return retrieved_docs
    
    # def isac_search(self, query: str, k: int = 10) -> List[Document]:
    #     """ISAC Agent specific search"""
    #     vector_store = self.vector_manager.get_vector_store("isac")
    #     return vector_store.similarity_search(query, k=k)
    
    