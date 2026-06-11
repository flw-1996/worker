import re
import sys

if len(sys.argv) < 2:
    print("Usage: python convert_final.py <input_file.py>")
    sys.exit(1)

input_file = sys.argv[1]

with open(input_file, 'r', encoding='utf-8') as f:
    content = f.read()

output_lines = []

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

with open(input_file, 'w', encoding='utf-8') as f:
    f.writelines(output_lines)

print(f'Converted {len(output_lines)//5} items in {input_file}')
