from pathlib import Path
from backend.settings import solu_gen_controller_settings
from ..bm25_retriever_api import BM25Retriever, retriever_cache

current_file = Path(__file__).resolve()
api_dir = current_file.parent.parent.parent.parent
project_root = api_dir.parent

# Add JSON directory paths here to preload
JSON_DIRS = [
    ('MCG', project_root / 'solu_agent' / 'agent_mcg' / 'knowledge' / 'kiro_cli_format_json'),
]

for name, path in JSON_DIRS:
    try:
        retriever = BM25Retriever(json_dir=str(path))
        retriever_cache[str(path)] = retriever
        if solu_gen_controller_settings.debug_print:
            print(f"[BM25 {name}] ✓ Loaded {len(retriever.all_templates)} templates")
    except Exception as e:
        if solu_gen_controller_settings.debug_print:
            print(f"[BM25 {name}] ✗ Failed to load from {path}: {e}")
