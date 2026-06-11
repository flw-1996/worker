from pathlib import Path
from backend.settings import solu_gen_controller_settings
from ..allminilml6v2_retriever_api import load_knowledge_base

current_file = Path(__file__).resolve()
api_dir = current_file.parent.parent.parent.parent
project_root = api_dir.parent

# Add vector paths here to preload
VECTOR_PATHS = [
    ('MCG', project_root / 'solu_agent' / 'agent_mcg' / 'knowledge' / 'kiro_cli_format_json' / 'vectors'),
]

for name, path in VECTOR_PATHS:
    kb = load_knowledge_base(str(path))
    if kb:
        if solu_gen_controller_settings.debug_print:
            print(f"[ALLMINILML6V2 {name}] ✓ Loaded {len(kb)} items")
    else:
        if solu_gen_controller_settings.debug_print:
            print(f"[ALLMINILML6V2 {name}] ✗ Failed to load from {path}")
