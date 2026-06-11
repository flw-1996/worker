import os
import importlib
from pathlib import Path
from backend.settings import solu_gen_controller_settings

def load_embedding_preload_modules():
    current_dir = Path(__file__).parent
    preload_dir = current_dir / 'preload'
    
    if not preload_dir.exists():
        if solu_gen_controller_settings.debug_print:
            print("[ALLMINILML6V2 PRELOAD] No preload directory found")
        return
    
    if solu_gen_controller_settings.debug_print:
        print(f"[ALLMINILML6V2 PRELOAD] Scanning {preload_dir}")
    
    for py_file in preload_dir.glob('*.py'):
        if py_file.name.startswith('_'):
            continue
        
        module_name = py_file.stem
        try:
            importlib.import_module(f"backend.miniLlm.preload.{module_name}")
            if solu_gen_controller_settings.debug_print:
                print(f"[ALLMINILML6V2 PRELOAD] ✓ Loaded {module_name}")
        except Exception as e:
            if solu_gen_controller_settings.debug_print:
                print(f"[ALLMINILML6V2 PRELOAD] ✗ Failed to load {module_name}: {e}")
