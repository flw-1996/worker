#!/usr/bin/env python3
import os
import sys
from pathlib import Path

def check_model_exists(model_dir):
    if not model_dir.exists():
        return False
    required_files = ['config.json', 'pytorch_model.bin', 'tokenizer.json']
    return any((model_dir / f).exists() for f in required_files)

def download_model():
    model_dir = Path(__file__).parent / 'all-MiniLM-L6-v2'
    
    if check_model_exists(model_dir):
        print(f"[MODEL ALLMINILML6V2 PROCESS] ✓ Model already exists at {model_dir}")
        return True
    
    print("="*70)
    print("[MODEL ALLMINILML6V2 PROCESS] Model not found, starting download...")
    print("="*70)
    
    sources = [
        ('HuggingFace', 'sentence-transformers/all-MiniLM-L6-v2'),
        ('ModelScope', 'iic/nlp_corom_sentence-embedding_english-base'),
    ]
    
    for source_name, model_id in sources:
        try:
            print(f"[MODEL ALLMINILML6V2 PROCESS] Trying {source_name}...")
            
            if source_name == 'HuggingFace':
                from sentence_transformers import SentenceTransformer
                SentenceTransformer(model_id, cache_folder=str(model_dir.parent))
            elif source_name == 'ModelScope':
                try:
                    from modelscope import snapshot_download
                    snapshot_download(model_id, cache_dir=str(model_dir))
                except ImportError:
                    print(f"[MODEL ALLMINILML6V2 PROCESS] ModelScope not installed, skipping...")
                    continue
            
            if check_model_exists(model_dir):
                print(f"[MODEL ALLMINILML6V2 PROCESS] ✓ Successfully downloaded from {source_name}")
                return True
            
        except Exception as e:
            print(f"[MODEL ALLMINILML6V2 PROCESS] ✗ {source_name} failed: {e}")
            continue
    
    print("\n" + "="*70)
    print("\u2717\u2717\u2717 CRITICAL ERROR: MODEL DOWNLOAD FAILED \u2717\u2717\u2717")
    print("="*70)
    print("Please manually copy the model to:")
    print("")
    print(f"  TARGET: {model_dir.absolute()}")
    print("")
    print("Steps:")
    print("  1. Download model from another machine or source")
    print("  2. Copy entire 'all-MiniLM-L6-v2' folder to above path")
    print("  3. Verify files exist: config.json, pytorch_model.bin, tokenizer.json")
    print("")
    print("Example commands:")
    print(f"  scp -r user@host:/path/to/all-MiniLM-L6-v2 {model_dir.absolute()}")
    print("  OR")
    print(f"  cp -r /path/to/all-MiniLM-L6-v2 {model_dir.absolute()}")
    print("="*70)
    sys.exit(1)

if __name__ == "__main__":
    download_model()
