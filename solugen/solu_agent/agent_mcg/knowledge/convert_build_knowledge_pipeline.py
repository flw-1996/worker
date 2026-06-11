import re
import os
import sys
import glob
import ast
import json
import requests
import shutil

def extract_dict_items(file_path, output_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    output_lines = ["# ==================== 转换后的独立字典 ====================\n\n"]
    
    pattern = r'"([^"]+)":\s*\n?((?:\s*#[^\n]*\n)*)(\s*"""[\s\S]*?""")'
    
    matches = re.finditer(pattern, content)
    
    for match in matches:
        key = match.group(1)
        comments = match.group(2)
        value = match.group(3)
        
        var_name = key.replace(' ', '_').replace('(', '').replace(')', '').replace(':', '').replace('/', '_').replace('.', '_').replace('-', '_')
        if var_name and var_name[0].isdigit():
            var_name = 'T_' + var_name
        output_lines.append(f"{var_name} = {{\n")
        output_lines.append(f'    "{key}":\n')
        if comments:
            output_lines.append(f"        {comments}")
        output_lines.append(f"        {value},\n")
        output_lines.append("}\n\n")
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.writelines(output_lines)
    
    return len(list(re.finditer(pattern, content)))

def convert_py_to_json(filepath, filename, output_dir):
    module_name = filename[:-3]
    with open(filepath, 'r', encoding='utf-8') as f:
        source = f.read()
    lines = source.split('\n')
    exec_globals = {'__name__': '__main__', '__builtins__': __builtins__}
    try:
        exec(source, exec_globals)
    except Exception as e:
        print(f"Warning: Could not execute {filename}: {e}")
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
    print(f"Converted {filename} -> {module_name}.json")
    return f"{module_name}.json"

def convert_to_vectors(json_dir):
    output_dir = os.path.join(json_dir, "vectors")
    api_url = "http://localhost:5000/solu/allminilml6v2_embed_batch"
    try:
        response = requests.post(api_url, json={"json_dir": json_dir, "output_dir": output_dir})
        if response.status_code == 200:
            result = response.json()
            print(f"Vector conversion completed for {json_dir}")
            print(f"Vector files saved to: {output_dir}")
            print(f"\n[CONVERSION SUMMARY]")
            print(f"  Status: {result.get('status', 'unknown')}")
            print(f"  Source JSON files: {result.get('source_json_count', 0)}")
            print(f"  Destination vector files: {result.get('destination_vector_count', 0)}")
            print(f"  Successfully processed: {result.get('processed_files', 0)}")
            print(f"  Failed: {result.get('failed_files', 0)}")
            print(f"  Total items converted: {result.get('total_items', 0)}")
            if result.get('warning'):
                print(f"\n  ⚠️  WARNING: {result['warning']}")
            if result.get('failed_details'):
                print(f"\n  Failed files details:")
                for failed in result['failed_details']:
                    print(f"    - {failed['file']}: {failed['error']}")
            if result.get('status') == 'success':
                print(f"\n  ✅ All files converted successfully!")
        else:
            print(f"Vector conversion failed with status {response.status_code}")
            print(f"Response: {response.text}")
    except Exception as e:
        print(f"Vector conversion error: {e}")

if __name__ == "__main__":
    if sys.platform == 'linux':
        base_dir = "/mnt/c/myself/solugen_v2/solu_agent/agent_mcg/knowledge"
    else:
        base_dir = r"c:\myself\solugen_v2\solu_agent\agent_mcg\knowledge"
    
    input_dir = os.path.join(base_dir, "original_pilot_templates")
    output_dir = os.path.join(base_dir, "templates_pilot")
    json_dir = os.path.join(base_dir, "kiro_cli_format_json")
    
    os.makedirs(output_dir, exist_ok=True)
    os.makedirs(json_dir, exist_ok=True)
    
    py_files = glob.glob(os.path.join(input_dir, "*.py"))
    
    print("="*60)
    print("STEP 1: Converting templates to individual dictionaries")
    print("="*60)
    total_converted = 0
    for input_file in py_files:
        file_name = os.path.basename(input_file)
        name_without_ext = os.path.splitext(file_name)[0]
        output_file = os.path.join(output_dir, f"{name_without_ext}_converted.py")
        count = extract_dict_items(input_file, output_file)
        total_converted += count
        print(f"Converted: {file_name} -> {name_without_ext}_converted.py ({count} items)")
    print(f"Total files processed: {len(py_files)}, Total items converted: {total_converted}")
    
    print("\n" + "="*60)
    print("STEP 2: Converting to JSON format")
    print("="*60)
    if os.path.exists(json_dir):
        for file in os.listdir(json_dir):
            file_path = os.path.join(json_dir, file)
            if os.path.isfile(file_path) and file.endswith('.json'):
                os.remove(file_path)
        print(f"Cleaned JSON directory: {json_dir}")
    knowledge_py_files = []
    for filename in os.listdir(base_dir):
        if filename.endswith('.py') and filename.startswith('templates_'):
            knowledge_py_files.append(os.path.join(base_dir, filename))
    for item in os.listdir(base_dir):
        item_path = os.path.join(base_dir, item)
        if os.path.isdir(item_path) and item.startswith('templates_'):
            for filename in os.listdir(item_path):
                if filename.endswith('.py') and filename.startswith('templates_'):
                    knowledge_py_files.append(os.path.join(item_path, filename))
    for input_file in knowledge_py_files:
        file_name = os.path.basename(input_file)
        convert_py_to_json(input_file, file_name, json_dir)
    print(f"JSON files saved to: {json_dir}")
    
    print("\n" + "="*60)
    print("STEP 3: Converting to vectors")
    print("="*60)
    vector_dir = os.path.join(json_dir, "vectors")
    if os.path.exists(vector_dir):
        shutil.rmtree(vector_dir)
        print(f"Cleaned vector directory: {vector_dir}")
    convert_to_vectors(json_dir)
