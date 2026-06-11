from fastapi import APIRouter, Query
import os
import glob
import re
from backend.common.handle_exceptions_decorator import handle_exceptions
from backend.entity.base.Log import log
from backend.entity.base.Result import Result

router = APIRouter(prefix="/markdown", tags=["Markdown"])

@router.get('/files', response_model=Result)
@handle_exceptions
def get_markdown_files():
    try:
        current_dir = os.path.dirname(os.path.abspath(__file__))
        project_root = os.path.join(current_dir, "..", "..", "..")
        posts_path = os.path.join(project_root, "solu_docs", "_posts")
        posts_path = os.path.abspath(posts_path)
        
        def is_valid_name(name):
            return re.match(r'^\d+_', name) is not None
        
        def get_sort_key(name):
            match = re.match(r'^(\d+)_', name)
            return int(match.group(1)) if match else float('inf')
        
        def get_display_name(name):
            return re.sub(r'^\d+_', '', name)
        
        files = []
        if os.path.exists(posts_path):
            for ext in ['*.md', '*.markdown']:
                pattern = os.path.join(posts_path, "**", ext)
                for file_path in glob.glob(pattern, recursive=True):
                    relative_path = os.path.relpath(file_path, posts_path)
                    directory = os.path.dirname(relative_path) if os.path.dirname(relative_path) else ""
                    filename = os.path.splitext(os.path.basename(file_path))[0]
                    
                    if not is_valid_name(filename):
                        continue
                    
                    if directory and not is_valid_name(os.path.basename(directory)):
                        continue
                    
                    dir_parts = directory.replace('\\', '/').split('/') if directory else []
                    parent_dir = get_display_name(dir_parts[0]) if len(dir_parts) > 1 else ""
                    files.append({
                        "name": get_display_name(filename),
                        "path": relative_path,
                        "directory": get_display_name(os.path.basename(directory)) if directory else "",
                        "parent_directory": parent_dir,
                        "depth": len(dir_parts),
                        "sort_key": get_sort_key(filename)
                    })
        
        # 按数字排序
        files.sort(key=lambda x: x['sort_key'])
        
        # 移除排序键
        for file in files:
            del file['sort_key']
        
        print("=== get_markdown_files ===")
        for f in files:
            print(f)
        
        return Result.ok(files)
    except Exception as e:
        log.error(f"Error in get_markdown_files: {e}")
        return Result.error(f"Error getting files: {str(e)}")

@router.get('/content')
@handle_exceptions
def get_markdown_content(file: str = Query(..., description="Markdown file path")):
    try:
        current_dir = os.path.dirname(os.path.abspath(__file__))
        project_root = os.path.join(current_dir, "..", "..", "..")
        posts_path = os.path.join(project_root, "solu_docs", "_posts")
        posts_path = os.path.abspath(posts_path)
        
        file_path = os.path.join(posts_path, file)
        if not os.path.exists(file_path):
            return Result.error("File not found")
        
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        content = content.replace('\\n', '\n')
        
        return Result.ok(content)
    except Exception as e:
        log.error(f"Error reading file {file}: {e}")
        return Result.error(f"Error reading file: {str(e)}")