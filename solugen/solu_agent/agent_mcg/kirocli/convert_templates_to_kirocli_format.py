import os
import ast
import sys
import warnings
import json

# Add parent directory to path
parent_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, parent_dir)
warnings.filterwarnings('ignore', category=SyntaxWarning)

kirocli_dir = os.path.join('..', 'context', 'kiro_cli_format_md')
context_dir = os.path.join('..', 'context')
knowledge_dir = os.path.join('..', 'knowledge')
knowledge_kirocli_json_dir = os.path.join('..', 'knowledge', 'kiro_cli_format_json')

print("="*60)
print("Convert Context Templates to Markdown")
print("="*60)

if os.path.exists(kirocli_dir):
    for file in os.listdir(kirocli_dir):
        if file.endswith(('.md', '.json')):
            os.remove(os.path.join(kirocli_dir, file))
    print(f"🗑️  Cleaned directory: {kirocli_dir}")

os.makedirs(kirocli_dir, exist_ok=True)
print(f"✅ Created/verified directory: {kirocli_dir}")

def convert_py_to_md(filepath, filename, output_dir, source_desc=""):
    module_name = filename[:-3]
    
    with open(filepath, 'r', encoding='utf-8') as f:
        source = f.read()
    
    lines = source.split('\n')
    tree = ast.parse(source)
    
    md_content = f"# {module_name.replace('_', ' ').title()}\n\n"
    
    if lines[0].startswith('#'):
        md_content += f"{lines[0][1:].strip()}\n\n"
    
    exec_globals = {'__name__': '__main__', '__builtins__': __builtins__}
    try:
        exec(source, exec_globals)
    except Exception as e:
        print(f"⚠️  Warning: Could not execute {filename}: {e}")
        return None
    
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name):
                    var_name = target.id
                    if not var_name.startswith('_') and var_name in exec_globals:
                        var_value = exec_globals[var_name]
                        
                        if isinstance(var_value, dict):
                            md_content += f"## {var_name.replace('_', ' ').title()}\n\n"
                            
                            dict_start = node.lineno
                            for key, value in var_value.items():
                                md_content += f"### {key}\n\n"
                                
                                # Find the key line
                                key_line = -1
                                for i in range(dict_start, min(dict_start + 1000, len(lines))):
                                    line = lines[i]
                                    if f'"{key}"' in line or f"'{key}'" in line:
                                        key_line = i
                                        break
                                
                                if key_line > 0:
                                    # Collect comments after the key line until we hit triple quotes
                                    comments = []
                                    for j in range(key_line + 1, min(key_line + 20, len(lines))):
                                        line = lines[j].strip()
                                        if line.startswith('#'):
                                            comments.append(line[1:].strip())
                                        elif line.startswith('"""') or line.startswith("'''"):
                                            break
                                        elif line and not line.startswith('#'):
                                            break
                                    
                                    if comments:
                                        for comment in comments:
                                            md_content += f"**{comment}**\n\n"
                                
                                if isinstance(value, str):
                                    md_content += f"```\n{value.strip()}\n```\n\n"
                        elif isinstance(var_value, str):
                            md_content += f"## {var_name.replace('_', ' ').title()}\n\n{var_value}\n\n"
    
    output_file = os.path.join(output_dir, f'{module_name}.md')
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(md_content)
    
    desc_suffix = f" ({source_desc})" if source_desc else ""
    print(f"✅ Converted {filename} -> {module_name}.md{desc_suffix}")
    return f"{module_name}.md"

md_files = []
collect_md_files = 0

# Process context directory files - templates_ and moshell_ files and templates_ directories
if os.path.exists(context_dir):
    for filename in os.listdir(context_dir):
        if filename.endswith('.py') and (filename.startswith('templates_') or filename.startswith('moshell_')):
            filepath = os.path.join(context_dir, filename)
            result = convert_py_to_md(filepath, filename, kirocli_dir)
            if result:
                md_files.append(result)
                collect_md_files += 1

    for item in os.listdir(context_dir):
        item_path = os.path.join(context_dir, item)
        if os.path.isdir(item_path) and item.startswith('templates_'):
            print(f"\n📁 Processing context directory: {item}")
            for filename in os.listdir(item_path):
                if filename.endswith('.py') and (filename.startswith('templates_') or filename.startswith('moshell_')):
                    filepath = os.path.join(item_path, filename)
                    result = convert_py_to_md(filepath, filename, kirocli_dir, f"from {item}")
                    if result:
                        md_files.append(result)
                        collect_md_files += 1

print(f"\n📂 All markdown files saved to: {os.path.abspath(kirocli_dir)}")

print(f"\n{'='*60}")
print("Convert Knowledge Templates to JSON")
print("="*60)

if os.path.exists(knowledge_kirocli_json_dir):
    for file in os.listdir(knowledge_kirocli_json_dir):
        if file.endswith(('.md', '.json')):
            os.remove(os.path.join(knowledge_kirocli_json_dir, file))
    print(f"🗑️  Cleaned directory: {knowledge_kirocli_json_dir}")

os.makedirs(knowledge_kirocli_json_dir, exist_ok=True)
print(f"✅ Created/verified directory: {knowledge_kirocli_json_dir}")

collect_json_files = 0

def convert_py_to_json(filepath, filename, output_dir, source_desc=""):
    """Convert Python template file to JSON"""
    module_name = filename[:-3]
    
    with open(filepath, 'r', encoding='utf-8') as f:
        source = f.read()
    
    lines = source.split('\n')
    exec_globals = {'__name__': '__main__', '__builtins__': __builtins__}
    try:
        exec(source, exec_globals)
    except Exception as e:
        print(f"⚠️  Warning: Could not execute {filename}: {e}")
        return None
    
    json_data = {}
    tree = ast.parse(source)
    
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name):
                    var_name = target.id
                    if not var_name.startswith('_') and var_name in exec_globals:
                        var_value = exec_globals[var_name]
                        
                        if isinstance(var_value, dict):
                            dict_with_comments = {}
                            dict_start = node.lineno
                            
                            for key, value in var_value.items():
                                key_line = -1
                                for i in range(dict_start, min(dict_start + 1000, len(lines))):
                                    line = lines[i]
                                    if f'"{key}"' in line or f"'{key}'" in line:
                                        key_line = i
                                        break

                                comments = []
                                if key_line > 0:
                                    for j in range(key_line + 1, min(key_line + 20, len(lines))):
                                        line = lines[j].strip()
                                        if line.startswith('#'):
                                            comments.append(line)
                                        elif line.startswith('"""') or line.startswith("'''"):
                                            break
                                        elif line and not line.startswith('#'):
                                            break

                                if isinstance(value, str) and comments:
                                    merged_content = '\n'.join(comments) + '\n' + value
                                    dict_with_comments[key] = merged_content
                                else:
                                    dict_with_comments[key] = value
                            
                            json_data[var_name] = dict_with_comments
                        else:
                            json_data[var_name] = var_value
    
    output_file = os.path.join(output_dir, f'{module_name}.json')
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(json_data, f, indent=2, ensure_ascii=False)
    
    desc_suffix = f" ({source_desc})" if source_desc else ""
    print(f"✅ Converted {filename} -> {module_name}.json{desc_suffix}")
    return f"{module_name}.json"

knowledge_json_files = []

# Process knowledge directory files - templates_ files and templates_ directories
if os.path.exists(knowledge_dir):
    for filename in os.listdir(knowledge_dir):
        if filename.endswith('.py') and filename.startswith('templates_'):
            filepath = os.path.join(knowledge_dir, filename)
            result = convert_py_to_json(filepath, filename, knowledge_kirocli_json_dir)
            if result:
                knowledge_json_files.append(result)
                collect_json_files += 1

    for item in os.listdir(knowledge_dir):
        item_path = os.path.join(knowledge_dir, item)
        if os.path.isdir(item_path) and item.startswith('templates_'):
            print(f"\n📁 Processing knowledge directory: {item}")
            for filename in os.listdir(item_path):
                if filename.endswith('.py') and filename.startswith('templates_'):
                    filepath = os.path.join(item_path, filename)
                    result = convert_py_to_json(filepath, filename, knowledge_kirocli_json_dir, f"from {item}")
                    if result:
                        knowledge_json_files.append(result)
                        collect_json_files += 1

print(f"\n📂 All JSON files saved to: {os.path.abspath(knowledge_kirocli_json_dir)}")
print(f"\n✅ Conversion completed! Generated {collect_md_files} markdown files from context templates and {collect_json_files} JSON files from knowledge templates.")