import os
import sys
import json
import argparse
from pathlib import Path
from collections import defaultdict
import chardet
import faiss
from tqdm import tqdm
from langchain_community.document_loaders import (
    TextLoader, PyPDFLoader, PyMuPDFLoader, UnstructuredHTMLLoader,
    UnstructuredPowerPointLoader, UnstructuredExcelLoader,
    UnstructuredWordDocumentLoader,JSONLoader
)
from langchain_community.embeddings import OllamaEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from langchain_community.vectorstores import FAISS
from langchain_community.vectorstores.faiss import FAISS
from langchain_community.docstore.in_memory import InMemoryDocstore
from typing import List, Dict, Any, Optional, Type
from langchain_community.document_loaders.base import BaseLoader

# Add parent directory to path for ericai_chat import
parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if parent_dir not in sys.path:
    sys.path.append(parent_dir)

class JSONLoader(BaseLoader):
    """支持JSON文件的文档加载器"""

    def __init__(self, file_path: str, jq_schema: str = None):
        """
        初始化JSON加载器

        Args:
            file_path: JSON文件路径
            jq_schema: 可选，用于提取内容的jq查询模式
        """
        self.file_path = file_path
        self.jq_schema = jq_schema or "."

    def load(self) -> List[Document]:
        """加载并解析JSON文件"""
        docs = []
        with open(self.file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

            if self.jq_schema == ".":
                # 简单模式：将整个JSON转为字符串
                content = json.dumps(data, ensure_ascii=False)
                docs.append(Document(
                    page_content=content,
                    metadata={"source": os.path.basename(self.file_path)}
                ))
            else:
                # 使用jq模式提取特定内容
                try:
                    import jq
                    results = jq.compile(self.jq_schema).input(data).all()
                    for i, result in enumerate(results):
                        content = json.dumps(result, ensure_ascii=False)
                        docs.append(Document(
                            page_content=content,
                            metadata={
                                "source": os.path.basename(self.file_path),
                                "seq_num": i
                            }
                        ))
                except ImportError:
                    raise ImportError("使用jq模式需要安装jq包: pip install jq")

        return docs

class JSONLoaderForSc(BaseLoader):
    """支持JSON文件的文档加载器"""

    def __init__(self, file_path: str, jq_schema: str = None, json_lines: bool = False):
        self.file_path = file_path
        self.jq_schema = jq_schema or "."
        self.json_lines = json_lines

    def load(self) -> List[Document]:
        """加载并解析JSON文件"""
        docs = []

        if self.json_lines:
            # 处理JSONL格式
            with open(self.file_path, 'r', encoding='utf-8') as f:
                for i, line in enumerate(f):
                    if line.strip():
                        data = json.loads(line)
                        content = json.dumps(data, ensure_ascii=False, indent=2)
                        docs.append(Document(
                            page_content=content,
                            metadata={"source": os.path.basename(self.file_path), "line": i}
                        ))
        else:
            # 处理标准JSON
            with open(self.file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)

                if isinstance(data, list):
                    # 如果是数组，为每个元素创建文档
                    for i, item in enumerate(data):
                        content = json.dumps(item, ensure_ascii=False, indent=2)
                        docs.append(Document(
                            page_content=content,
                            metadata={"source": os.path.basename(self.file_path), "index": i}
                        ))
                else:
                    # 单个JSON对象
                    content = json.dumps(data, ensure_ascii=False, indent=2)
                    docs.append(Document(
                        page_content=content,
                        metadata={"source": os.path.basename(self.file_path)}
                    ))

        return docs

class EnhancedTextLoader(TextLoader):
    """Text loader that detects and handles different file encodings."""

    def __init__(self, file_path: str):
        super().__init__(file_path)

    def detect_file_encoding(self) -> str:
        """Detect file encoding using chardet."""
        with open(self.file_path, 'rb') as file:
            raw_data = file.read()
            result = chardet.detect(raw_data)
            return result['encoding'] or 'utf-8'

    def load(self) -> List[Document]:
        """Load text with detected encoding."""
        try:
            # First try UTF-8
            with open(self.file_path, encoding='utf-8') as f:
                text = f.read()
        except UnicodeDecodeError:
            # If UTF-8 fails, try detected encoding
            encoding = self.detect_file_encoding()
            try:
                with open(self.file_path, encoding=encoding) as f:
                    text = f.read()
            except UnicodeDecodeError:
                # If still fails, try with errors='ignore'
                with open(self.file_path, encoding=encoding, errors='ignore') as f:
                    text = f.read()

        metadata = {"source": os.path.basename(self.file_path)}
        return [Document(page_content=text, metadata=metadata)]

class BaseEmbedder:
    """Base class for embedding resources into vector stores."""

    DEFAULT_PROMPT = "Extract the main topics, concepts, and key information from this text for semantic search. Make this file into LLM searchable"

    def __init__(
        self,
        agent_name: str,
        agent_config: Dict[str, Any]
    ):
        self.agent_name = agent_name
        self.config = agent_config
        self.ollama_base_url = self.config["embedding_url"]
        self.embedding_model = self.config["embedding_model"]
        self.material_path = self.config["local_embedding_material_path"]
        self.vector_path = self.config["local_embedding_vector_path"]

        # Initialize embeddings - support EricAI
        try:
            from solu_agent.ericai_chat.ericai_config import USE_ERICAI, ERICAI_EMBEDDING_MODEL

            if USE_ERICAI:
                import litellm

                from langchain_core.embeddings import Embeddings

                class EricAIEmbeddingsWrapper(Embeddings):
                    def __init__(self, model_name):
                        self.model_name = f"EricAI/{model_name}"

                    def embed_query(self, text: str) -> list[float]:
                        response = litellm.embedding(
                            model=self.model_name,
                            input=[text]
                        )
                        return response.data[0].embedding

                    def embed_documents(self, texts: list[str]) -> list[list[float]]:
                        response = litellm.embedding(
                            model=self.model_name,
                            input=texts
                        )
                        return [item.embedding for item in response.data]

                self.embeddings = EricAIEmbeddingsWrapper(ERICAI_EMBEDDING_MODEL)
                print(f"Using EricAI embedding model: {ERICAI_EMBEDDING_MODEL}")
            else:
                self.embeddings = OllamaEmbeddings(
                    model=self.embedding_model,
                    base_url=self.ollama_base_url
                )
                print(f"Using Ollama embedding model: {self.embedding_model}")
        except ImportError:
            # Fallback to Ollama if ericai_config not available
            self.embeddings = OllamaEmbeddings(
                model=self.embedding_model,
                base_url=self.ollama_base_url
            )
            print(f"Using Ollama embedding model (fallback): {self.embedding_model}")

        # Print initialization info
        print(f"\n{'='*50}")
        print(f"Initializing agent: {self.agent_name}")
        print(f"material path: {self.material_path}")
        print(f"Vector store path: {self.vector_path}")
        print(f"{'='*50}")

    def get_loader_mapping(self) -> Dict[str, Dict[str, Any]]:
        """Define file extension to loader mapping."""
        return {
            '.md': {
                'loader_cls': EnhancedTextLoader,
                'init_kwargs': {}
            },
            '.pdf': {
                'loader_cls': PyPDFLoader,
                'init_kwargs': {}
            },
            '.html': {
                'loader_cls': UnstructuredHTMLLoader,
                'init_kwargs': {
                    'encoding': 'utf-8',
                    'errors': 'ignore',
                    'mode': 'single'
                }
            },
            '.pptx': {
                'loader_cls': UnstructuredPowerPointLoader,
                'init_kwargs': {
                    'encoding': 'utf-8',
                    'errors': 'ignore',
                    'mode': 'single'
                }
            },
            '.xlsx': {
                'loader_cls': UnstructuredExcelLoader,
                'init_kwargs': {
                    'encoding': 'utf-8',
                    'errors': 'ignore',
                    'mode': 'single'
                }
            },
            '.docx': {
                'loader_cls': UnstructuredWordDocumentLoader,
                'init_kwargs': {
                    'encoding': 'utf-8',
                    'errors': 'ignore',
                    'mode': 'single'
                }
            },
            '.json': {
                'loader_cls': JSONLoader,
                'init_kwargs': {
                    # 'encoding': 'utf-8',
                    # 'errors': 'ignore',
                    # 'mode': 'single'
                }
            },
            '.xml': {
                'loader_cls': EnhancedTextLoader,
                'init_kwargs': {}
            }

        }

    def get_loader_mapping_moshell(self) -> Dict[str, Dict[str, Any]]:
        """Define file extension to loader mapping."""
        return {
            '.md': {
                'loader_cls': EnhancedTextLoader,
                'init_kwargs': {}
            },
            '.pdf': {
                'loader_cls': PyMuPDFLoader,
                'init_kwargs': {}
            },
            '.pptx': {
                'loader_cls': UnstructuredPowerPointLoader,
                'init_kwargs': {
                    'encoding': 'utf-8',
                    'errors': 'ignore',
                    'mode': 'single'
                }
            },
            '.docx': {
                'loader_cls': UnstructuredWordDocumentLoader,
                'init_kwargs': {
                    'encoding': 'utf-8',
                    'errors': 'ignore',
                    'mode': 'single'
                }
            },
            '.json': {
                'loader_cls': JSONLoaderForSc,
                'init_kwargs': {
                    # 'encoding': 'utf-8',
                    # 'errors': 'ignore',
                    # 'mode': 'single'
                }
            },
            '.xml': {
                'loader_cls': EnhancedTextLoader,
                'init_kwargs': {}
            }

        }

    def validate_paths(self):
        """Validate material and vector paths."""
        if not self.material_path or not os.path.exists(self.material_path):
            raise ValueError(f"Material path '{self.material_path}' is invalid or does not exist")

        if not self.vector_path:
            raise ValueError("Vector store path is not specified")

        # Create vector path if it doesn't exist
        os.makedirs(self.vector_path, exist_ok=True)
        print(f"Created vector store directory: {self.vector_path}")

    def load_documents(self) -> List[Document]:
        """Load documents from the material path."""
        # Validate paths first
        self.validate_paths()

        loader_mapping = self.get_loader_mapping()
        all_docs = []
        file_groups = defaultdict(list)

        # Collect all supported files
        for file_path in Path(self.material_path).rglob('*'):
            if file_path.is_file():
                file_ext = file_path.suffix.lower()
                if file_ext in loader_mapping:
                    file_groups[file_ext].append(file_path)

        if not file_groups:
            print(f"[{self.agent_name}] No supported files found in {self.material_path}")
            return []

        # file_ext=".docx"
        # print(f"start to load files{self.material_path}")
        # print(f"file_ext{file_ext}")
        # #print(f"config{config}")
        # print(f"loader_mapping.items():{loader_mapping.items()}")
        # Process each file type
        for file_ext, config in loader_mapping.items():
            if file_ext not in file_groups:
                print(f"[{self.agent_name}] No {file_ext} files found")
                continue

            loader_cls = config['loader_cls']
            init_kwargs = config['init_kwargs']
            files = file_groups[file_ext]
            success_count = 0

            # print(f"file path:{file_path}")
            # progress_desc = f"[{self.agent_name}] Loading {file_ext} files"
            # print(f"tqdm:{tqdm(files, desc=progress_desc)}")
            for file_path in tqdm(files, desc=f"[{self.agent_name}] Loading {file_ext} files"):

                # print(f"tqdm:{tqdm(files, desc=f"[{self.agent_name}] Loading {file_ext} files")}")
                try:
                    loader = loader_cls(str(file_path), **init_kwargs)
                    docs = loader.load()
                    # 修改metadata中的source为只包含文件名
                    for doc in docs:
                        if "source" in doc.metadata:
                            doc.metadata["source"] = os.path.basename(doc.metadata["source"])
                    all_docs.extend(docs)
                    success_count += 1
                    print(f"Successfully loaded {file_path}")
                except Exception as e:
                    print(f"[{self.agent_name}] Error processing {file_path}: {str(e)}")
                    continue

            print(f"[{self.agent_name}] Loaded {success_count}/{len(files)} {file_ext} files")

        return all_docs

    def enhance_pdf_documents(self, documents: List[Document], file_path: str) -> List[Document]:
        """Optional PDF enhancement hook (to be overridden by subclasses)."""
        # Base implementation does nothing
        return documents

    def split_documents(self, documents: List[Document]) -> List[Document]:
        """Split documents into chunks."""
        # Get chunking parameters from config with defaults
        chunk_size = self.config.get("chunk_size", 1000)
        chunk_overlap = self.config.get("chunk_overlap", 300)

        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            keep_separator=True
        )
        return text_splitter.split_documents(documents)

    def create_vector_store(self, split_documents: List[Document]) -> FAISS:
        """Create and populate FAISS vector store."""
        embedding_dim = len(self.embeddings.embed_query("test"))
        index = faiss.IndexFlatIP(embedding_dim)
        print(f"[{self.agent_name}] Using standard index")

        vector_store = FAISS(
            embedding_function=self.embeddings,
            index=index,
            docstore=InMemoryDocstore(),
            index_to_docstore_id={},
            normalize_L2=True
        )

        # Add documents in batches
        for i in range(0, len(split_documents), 100):
            batch = split_documents[i:i+100]
            vector_store.add_documents(batch)

        return vector_store

    def save_vector_store(self, vector_store: FAISS) -> None:
        """Save vector store to disk."""
        vector_store.save_local(self.vector_path)
        print(f"[{self.agent_name}] Vector store saved to {self.vector_path}")

    def process(self) -> FAISS:
        """Main processing pipeline."""
        print(f"[{self.agent_name}] Starting embedding process")

        # Load documents
        documents = self.load_documents()

        if not documents:
            print(f"[{self.agent_name}] No documents to process")
            return None

        print(f"[{self.agent_name}] Loaded {len(documents)} documents")

        # Split documents
        splits = self.split_documents(documents)
        print(f"[{self.agent_name}] Created {len(splits)} document splits")

        # Create and save vector store
        vector_store = self.create_vector_store(splits)
        self.save_vector_store(vector_store)

        print(f"[{self.agent_name}] Embedding process completed successfully")
        return vector_store

class MumEmbedder(BaseEmbedder):
    """Specialized embedder for Mum agent with HTML focus."""

    def get_loader_mapping(self) -> Dict[str, Dict[str, Any]]:
        """Custom loader mapping for Mum agent."""
        mapping = super().get_loader_mapping()

        # Enhanced HTML handling
        mapping['.html'] = {
            'loader_cls': UnstructuredHTMLLoader,
            'init_kwargs': {
                'encoding': 'utf-8',
                'errors': 'ignore',
                'mode': 'elements'  # Extract individual elements
            }
        }

        # Remove unsupported file types
        for ext in ['.pptx', '.xlsx', '.docx']:
            if ext in mapping:
                del mapping[ext]

        return mapping

    def load_documents(self) -> List[Document]:
        """Load documents from the material path."""
        # Validate paths first
        self.validate_paths()

        loader_mapping = self.get_loader_mapping()
        all_docs = []
        file_groups = defaultdict(list)

        # Collect all supported files
        for file_path in Path(self.material_path).rglob('*'):
            if file_path.is_file():
                file_ext = file_path.suffix.lower()
                if file_ext in loader_mapping:
                    file_groups[file_ext].append(file_path)

        if not file_groups:
            print(f"[{self.agent_name}] No supported files found in {self.material_path}")
            return []

        # Process each file type
        for file_ext, config in loader_mapping.items():
            if file_ext not in file_groups:
                print(f"[{self.agent_name}] No {file_ext} files found")
                continue

            loader_cls = config['loader_cls']
            init_kwargs = config['init_kwargs']
            files = file_groups[file_ext]
            success_count = 0

            for file_path in tqdm(files, desc=f"[{self.agent_name}] Loading {file_ext} files"):
                try:
                    loader = loader_cls(str(file_path), **init_kwargs)
                    docs = loader.load()

                    for doc in docs:
                        if "source" in doc.metadata:
                            filename = os.path.basename(doc.metadata["source"])
                            # 替换文件名中的'-'为'/'，并添加URL前缀
                            modified_filename = filename.replace("-", "/")
                            url_prefix = "https://mumportaldocs.seli.wh.rnd.internal.ericsson.com/ran_sysdoc/master/latest/publish/"
                            doc.metadata["source"] = url_prefix + modified_filename
                    all_docs.extend(docs)
                    success_count += 1
                    print(f"Successfully loaded {doc.metadata['source']}")
                except Exception as e:
                    print(f"[{self.agent_name}] Error processing {file_path}: {str(e)}")
                    continue

            print(f"[{self.agent_name}] Loaded {success_count}/{len(files)} {file_ext} files")

        return all_docs

    def split_documents(self, documents: List[Document]) -> List[Document]:
        """Custom splitting strategy for HTML content."""
        # Use larger chunks for HTML content
        custom_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1500,
            chunk_overlap=500,
            keep_separator=True
        )
        return custom_splitter.split_documents(documents)

class RealboxEmbedder(BaseEmbedder):
    """Specialized embedder for realbox agent with json focus."""

    def get_loader_mapping(self) -> Dict[str, Dict[str, Any]]:
        """Focus on JSON files for Realbox agent."""
        mapping = super().get_loader_mapping()

        mapping['.json'] = {
            'loader_cls': JSONLoaderForSc,
            'init_kwargs': {
                'jq_schema': '.',
                'json_lines': False
            }
        }
        return mapping

    def create_documents(self, scenes: list) -> list:
        documents = []

        for scene in scenes:
            config_file = scene.get("file", "")
            version = scene.get("version", "")
            description = scene.get("description", "")

            metadata = {
                "config_file": config_file,
                "version": version,
                "description": description,
                "source": "scene_config"
            }

            doc = Document(
                page_content=description,
                metadata=metadata
            )
            documents.append(doc)

        print(f"Created {len(documents)} document objects")
        return documents

    def process(self) -> FAISS:
        """Main processing pipeline."""
        print(f"[{self.agent_name}] Starting embedding process")

        # Load documents
        documents  = self.load_documents()

        scenes = []
        for doc in documents:
            try:
                data = json.loads(doc.page_content)
                if isinstance(data, list):
                    scenes.extend(data)
                else:
                    scenes.append(data)
            except Exception as e:
                print(f"[{self.agent_name}] Error parsing JSON: {str(e)}")
                continue

        if not scenes:
            print(f"[{self.agent_name}] No scenes to process")
            return None

        print(f"[{self.agent_name}] Loaded {len(scenes)} scenes")

        # Create documents
        scene_documents = self.create_documents(scenes)
        if not scene_documents:
            print(f"[{self.agent_name}] No scene documents created")
            return None

        print(f"[{self.agent_name}] Created {len(scene_documents)} document objects")

        # Create and save vector store
        vector_store = FAISS.from_documents(
            documents=scene_documents,
            embedding=self.embeddings,
            distance_strategy="COSINE"
        )
        self.save_vector_store(vector_store)

        print(f"[{self.agent_name}] Embedding process completed successfully")
        return vector_store

class ISACEmbedder(BaseEmbedder):
    """Specialized embedder for Cat agent with doc focus."""

    def enhance_doc_documents(self, documents: List[Document], file_path: str) -> List[Document]:
        """Enhanced PDF processing for Cat agent."""
        print(f"[{self.agent_name}] Applying specialized PDF enhancement to {file_path}")

        # Add agent-specific metadata
        for doc in documents:
            doc.metadata["agent"] = self.agent_name
            doc.metadata["file_type"] = "docx"

        # Additional PDF processing logic would go here
        return documents

    def get_loader_mapping(self) -> Dict[str, Dict[str, Any]]:
        """Focus on PDF files for Cat agent."""
        mapping = super().get_loader_mapping()

        # Remove non-PDF file types
        for ext in ['.html', '.xlsx']:
            if ext in mapping:
                del mapping[ext]

        # Add more options for PDF processing
        mapping['.docx']['init_kwargs']['extract_images'] = True

        return mapping

    def split_documents(self, documents: List[Document]) -> List[Document]:
        """Custom splitting for technical documents."""
        # Use smaller chunks for technical content
        custom_splitter = RecursiveCharacterTextSplitter(
            chunk_size=800,
            chunk_overlap=200,
            keep_separator=True
        )
        return custom_splitter.split_documents(documents)

    # def process(self) -> FAISS:
    #     """Custom processing pipeline for ISAC agent."""
    #     print(f"[{self.agent_name}] Starting custom processing for ISAC agent")

    #     # Validate paths first
    #     self.validate_paths()

    #     # Load documents
    #     documents = self.load_documents()

    #     if not documents:
    #         print(f"[{self.agent_name}] No documents to process")
    #         return None

    #     print(f"[{self.agent_name}] Loaded {len(documents)} documents")

    #     # Apply special filtering
    #     filtered_docs = [
    #         doc for doc in documents
    #         if "capacity" in doc.page_content.lower() or "bandwidth" in doc.page_content.lower()
    #     ]

    #     if not filtered_docs:
    #         print(f"[{self.agent_name}] No documents passed capacity filter")
    #         return None

    #     print(f"[{self.agent_name}] Filtered {len(filtered_docs)} capacity-related documents")

    #     # Split documents
    #     splits = self.split_documents(filtered_docs)
    #     print(f"[{self.agent_name}] Created {len(splits)} document splits")

    #     # Create and save vector store
    #     vector_store = self.create_vector_store(splits)
    #     self.save_vector_store(vector_store)

    #     print(f"[{self.agent_name}] Embedding process completed successfully")
    #     return vector_store

class CatEmbedder(BaseEmbedder):
    """Specialized embedder for Cat agent with PDF focus."""

    def enhance_pdf_documents(self, documents: List[Document], file_path: str) -> List[Document]:
        """Enhanced PDF processing for Cat agent."""
        print(f"[{self.agent_name}] Applying specialized PDF enhancement to {file_path}")

        # Add agent-specific metadata
        for doc in documents:
            doc.metadata["agent"] = self.agent_name
            doc.metadata["file_type"] = "pdf"

        # Additional PDF processing logic would go here
        return documents

    def get_loader_mapping(self) -> Dict[str, Dict[str, Any]]:
        """Focus on PDF files for Cat agent."""
        mapping = super().get_loader_mapping()

        # Remove non-PDF file types
        for ext in ['.html', '.pptx', '.xlsx', '.docx', '.md']:
            if ext in mapping:
                del mapping[ext]

        # Add more options for PDF processing
        mapping['.pdf']['init_kwargs']['extract_images'] = True

        return mapping

    def split_documents(self, documents: List[Document]) -> List[Document]:
        """Custom splitting for technical documents."""
        # Use smaller chunks for technical content
        custom_splitter = RecursiveCharacterTextSplitter(
            chunk_size=800,
            chunk_overlap=200,
            keep_separator=True
        )
        return custom_splitter.split_documents(documents)

    def process(self) -> FAISS:
        """Custom processing pipeline for Cat agent."""
        print(f"[{self.agent_name}] Starting custom processing for Cat agent")

        # Validate paths first
        self.validate_paths()

        # Load documents
        documents = self.load_documents()

        if not documents:
            print(f"[{self.agent_name}] No documents to process")
            return None

        print(f"[{self.agent_name}] Loaded {len(documents)} documents")

        # Apply special filtering
        filtered_docs = [
            doc for doc in documents
            if "capacity" in doc.page_content.lower() or "bandwidth" in doc.page_content.lower()
        ]

        if not filtered_docs:
            print(f"[{self.agent_name}] No documents passed capacity filter")
            return None

        print(f"[{self.agent_name}] Filtered {len(filtered_docs)} capacity-related documents")

        # Split documents
        splits = self.split_documents(filtered_docs)
        print(f"[{self.agent_name}] Created {len(splits)} document splits")

        # Create and save vector store
        vector_store = self.create_vector_store(splits)
        self.save_vector_store(vector_store)

        print(f"[{self.agent_name}] Embedding process completed successfully")
        return vector_store

class CapacityEmbedder(BaseEmbedder):
    """Specialized embedder for Capacity agent."""
    # Inherits all base functionality

class CapwsEmbedder(BaseEmbedder):
    """Specialized embedder for Capws agent."""
    # Inherits all base functionality

class CocoEmbedder(BaseEmbedder):
    """Specialized embedder for Coco agent."""
    # Inherits all base functionality

class ThreeGppEmbedder(BaseEmbedder):
    """Specialized embedder for 3GPP agent with document type detection."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    def load_documents(self) -> List[Document]:
        """Load 3GPP JSON documents with enhanced metadata."""
        self.validate_paths()
        all_docs = []

        # Process spec documents
        file_path = Path(self.material_path)
        for json_file in file_path.rglob("*.json"):
            try:
                with open(json_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                docs = self._process_version_file(data, json_file)
                all_docs.extend(docs)
                print(f"[{self.agent_name}] Processed spec: {json_file} ({len(docs)} documents)")
            except Exception as e:
                print(f"[{self.agent_name}] Error processing {json_file}: {e}")
                continue

        return all_docs

    def _extract_spec_info(self, doc_id: str) -> Dict[str, str]:
        """Extract spec_number from doc_id"""
        # e.g. "21101-i10" -> "21.101"；"22104-f00" -> "22.104"
        if len(doc_id) >= 5:
            spec_number = f"{doc_id[:2]}.{doc_id[2:5]}"
            return {"spec_number": spec_number}
        return {"spec_number": doc_id}  # Exception case

    def _process_version_file(self, data: List[Dict], file_path: Path) -> List[Document]:
        documents = []
        for section in data:
            doc_id = section["doc_id"]
            spec_info = self._extract_spec_info(doc_id)
            content = section.get("content", "")

            metadata = {
                "doc_id": doc_id,
                "series": section["series"],
                "release": section["release"],
                "version": section["version"],
                "section": section["section"],
                "start_page": section["start_page"],
                "source": os.path.basename(section["source"]) if section.get("source") else "",
                "spec_number": spec_info["spec_number"]
            }
            documents.append(Document(
                page_content=content,
                metadata=metadata
            ))
        return documents

    def split_documents(self, documents: List[Document]) -> List[Document]:
        """Split documents"""
        spec_splitter = RecursiveCharacterTextSplitter(
            chunk_size=3000,
            chunk_overlap=150,
            keep_separator=True
        )

        return spec_splitter.split_documents(documents)
class MoshellEmbedder(BaseEmbedder):
    """专门用于Moshell agent的嵌入器，支持所有文件类型"""

    def load_documents(self) -> List[Document]:
        """加载所有文件类型，JSON文件特殊处理"""
        self.validate_paths()

        loader_mapping = self.get_loader_mapping_moshell()
        all_docs = []
        file_groups = defaultdict(list)

        # 收集所有支持的文件
        for file_path in Path(self.material_path).rglob('*'):
            if file_path.is_file():
                file_ext = file_path.suffix.lower()
                if file_ext in loader_mapping:
                    file_groups[file_ext].append(file_path)

        if not file_groups:
            print(f"[{self.agent_name}] No supported files found in {self.material_path}")
            return []

        # 处理每种文件类型
        for file_ext, config in loader_mapping.items():
            if file_ext not in file_groups:
                continue

            loader_cls = config['loader_cls']
            init_kwargs = config['init_kwargs']
            files = file_groups[file_ext]
            success_count = 0

            for file_path in tqdm(files, desc=f"[{self.agent_name}] Loading {file_ext} files"):
                try:
                    if file_ext == '.json':
                        # JSON文件特殊处理：为每个参数创建独立文档
                        docs = self._load_json_with_mapping(file_path)
                    else:
                        # 其他文件类型使用默认加载器
                        loader = loader_cls(str(file_path), **init_kwargs)
                        docs = loader.load()
                        # 修改metadata中的source为只包含文件名
                        for doc in docs:
                            if "source" in doc.metadata:
                                doc.metadata["source"] = os.path.basename(doc.metadata["source"])

                    all_docs.extend(docs)
                    success_count += 1
                    print(f"Successfully loaded {file_path}")
                except Exception as e:
                    print(f"[{self.agent_name}] Error processing {file_path}: {str(e)}")
                    continue

            print(f"[{self.agent_name}] Loaded {success_count}/{len(files)} {file_ext} files")

        return all_docs

    def _load_json_with_mapping(self, file_path: Path) -> List[Document]:
        """JSON文件的特殊处理，保持参数映射功能"""
        docs = []
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)

            if isinstance(data, list):
                # Detect tree structure: list of objects with MoClassName + attributes array
                if data and isinstance(data[0], dict) and 'MoClassName' in data[0] and 'attributes' in data[0]:
                    for param in data:
                        if not isinstance(param, dict):
                            continue
                        content = json.dumps(param, ensure_ascii=False, indent=2)
                        metadata = {
                            "source": os.path.basename(str(file_path)),
                            "MoClassName": param['MoClassName']
                        }
                        docs.append(Document(page_content=content, metadata=metadata))
                else:
                    # Flat list: one record per doc
                    for param in data:
                        if isinstance(param, dict):
                            # 创建包含所有字段的完整内容
                            content = json.dumps(param, ensure_ascii=False, indent=2)
                            metadata = {"source": os.path.basename(str(file_path))}

                        # # 只在字段有实际值时才添加到metadata
                            if param.get('system_constant'):
                                metadata["system_constant"] = param['system_constant']
                            if param.get('parameter_name'):
                                metadata["parameter_name"] = param['parameter_name']
                            if param.get('license_name'):
                                metadata["license_name"] = param['license_name']
                            if param.get('FeatureKey'):
                                metadata["CXC"] = param['FeatureKey']
                            if param.get('MoClassName'):
                                metadata["MoClassName"] = param['MoClassName']
                            if param.get('AttributeName'):
                                metadata["AttributeName"] = param['AttributeName']
                            # derivedDataType records use 'name' field
                            if param.get('type') == 'derivedDataType' and param.get('name'):
                                metadata["AttributeName"] = param['name']

                            doc = Document(page_content=content, metadata=metadata)
                            docs.append(doc)
            else:
                # 单个JSON对象，使用默认处理
                content = json.dumps(data, ensure_ascii=False, indent=2)
                docs.append(Document(
                    page_content=content,
                    metadata={"source": os.path.basename(str(file_path))}
                ))
        except Exception as e:
            print(f"Error processing JSON file {file_path}: {str(e)}")

        return docs

    def split_documents(self, documents: List[Document]) -> List[Document]:
        """JSON文档不分割，其他文档使用默认分割"""
        json_docs = []
        other_docs = []

        # 分离JSON文档和其他文档
        for doc in documents:
            if 'system_constant' in doc.metadata or 'CXC' in doc.metadata or 'MoClassName' in doc.metadata or 'AttributeName' in doc.metadata:
                found_keys = []
                if 'system_constant' in doc.metadata:
                    found_keys.append('system_constant')
                if 'CXC' in doc.metadata:
                    found_keys.append('CXC')
                if 'MoClassName' in doc.metadata:
                    found_keys.append('MoClassName')
                if 'AttributeName' in doc.metadata:
                    found_keys.append('AttributeName')
                json_docs.append(doc)  # JSON参数文档保持完整
            else:
                other_docs.append(doc)

        # JSON文档不分割
        final_docs = json_docs.copy()

        # 其他文档使用默认分割
        if other_docs:
            final_docs.extend(super().split_documents(other_docs))
        return final_docs

    def process(self) -> FAISS:
        """带调试输出的处理流程"""
        print(f"[{self.agent_name}] Starting embedding process")
        print(f"[{self.agent_name}] Vector store path: {self.vector_path}")

        # Load documents
        documents = self.load_documents()

        if not documents:
            print(f"[{self.agent_name}] No documents to process")
            return None

        print(f"[{self.agent_name}] Loaded {len(documents)} documents")

        # Split documents
        splits = self.split_documents(documents)
        print(f"[{self.agent_name}] Created {len(splits)} document splits")

        # Create and save vector store
        vector_store = self.create_vector_store(splits)

        self.save_vector_store(vector_store)

        print(f"[{self.agent_name}] Embedding process completed successfully")
        return vector_store

class EmbedderFactory:
    """Factory for creating agent-specific embedders."""

    AGENT_CLASS_MAP = {
        "mum": MumEmbedder,
        "cat": CatEmbedder,
        "capacity": CapacityEmbedder,
        "capws": CapwsEmbedder,
        "coco": CocoEmbedder,
        "3gpp": ThreeGppEmbedder,
        "isac":ISACEmbedder,
        "moshell": MoshellEmbedder,
        "realbox": RealboxEmbedder
    }

    @classmethod
    def create_embedder(
        cls,
        agent_name: str,
        agent_config: Dict[str, Any]
    ) -> BaseEmbedder:
        """Create an embedder instance based on agent name."""
        # Get the appropriate class from the mapping
        embedder_class = cls.AGENT_CLASS_MAP.get(agent_name, BaseEmbedder)

        # Create and return the embedder instance
        return embedder_class(agent_name, agent_config)

def load_config(config_file_path: str) -> Dict[str, Any]:
    """Load configuration from JSON file."""
    with open(config_file_path, "r") as config_file:
        return json.load(config_file)

def setup_ericai():
    """Setup EricAI if enabled"""
    try:
        from solu_agent.ericai_chat.ericai_config import USE_ERICAI
        if USE_ERICAI:
            from solu_agent.ericai_chat.ericai_setup import setup_ericai as setup
            setup()
    except ImportError:
        pass

def main(agent_name: str = None):
    """Main execution function with agent filtering"""
    # Setup EricAI if enabled
    setup_ericai()

    config_file_path = os.path.abspath(
        os.path.join(__file__, "..", "..", "solu_agent", "conf", "solugen.json")
    )

    try:
        config = load_config(config_file_path)
        print(f"Loaded configuration from {config_file_path}")

        agents_to_process = {}
        if agent_name:
            if agent_name in config:
                agents_to_process = {agent_name: config[agent_name]}
            else:
                print(f"Error: Agent '{agent_name}' not found in config")
                return
        else:
            agents_to_process = config

        for agent_name, agent_config in agents_to_process.items():
            print(f"\n{'='*50}")
            print(f"Processing agent: {agent_name}")
            print(f"{'='*50}")

            # Create agent-specific embedder
            embedder = EmbedderFactory.create_embedder(agent_name, agent_config)

            # Run the embedding process
            try:
                result = embedder.process()
                if result:
                    print(f"[{agent_name}] Successfully created vector store")
                else:
                    print(f"[{agent_name}] No vector store created")
            except Exception as e:
                print(f"[{agent_name}] Error during processing: {str(e)}")

    except Exception as e:
        print(f"Error in main process: {str(e)}")
        raise

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("agent", nargs="?", help="Name of agent to process")
    args = parser.parse_args()

    main(agent_name=args.agent)