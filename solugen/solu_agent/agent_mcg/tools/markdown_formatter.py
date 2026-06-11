import re

def add_markdown_format(text: str) -> str:
    lines = text.split('\n')
    result = []
    in_code = False
    in_l_block = False
    
    for i, line in enumerate(lines):
        stripped = line.strip()
        
        if stripped == 'moshell' and not in_code:
            if i + 1 < len(lines):
                next_stripped = lines[i + 1].strip()
                if next_stripped.startswith('func ') or next_stripped.startswith('#'):
                    continue
        
        if re.match(r'^\s*(Introduction|Moshell script|Script|Code|Usage|How to Run|Description|Token Percentage|AI Response Time|Note):', line, re.IGNORECASE):
            if in_code:
                result.append('```')
                in_code = False
                in_l_block = False
            result.append(re.sub(r'^(\s*)(.*?):(.*)', r'\1**\2:**\3', line))

        elif stripped.startswith('l+') and not in_code:
            result.append('```')
            result.append(line)
            in_code = True
            in_l_block = True

        elif stripped == 'l-':
            if in_l_block:
                result.append(line)
                result.append('```')
                in_code = False
                in_l_block = False
            else:
                result.append('```')
                result.append(line)
                result.append('```')

        elif stripped.startswith('func ') and not in_code:
            result.append('```moshell')
            result.append(line)
            in_code = True

        elif stripped == 'endfunc' and in_code and not in_l_block:
            result.append(line)
            result.append('```')
            in_code = False

        elif stripped.startswith('#') and not in_code:
            if i + 1 < len(lines) and lines[i + 1].strip().startswith('#'):
                result.append('```moshell')
                result.append(line)
                in_code = True
            else:
                result.append(line)

        elif in_code:
            result.append(line)

        else:
            result.append(line)
    
    if in_code:
        result.append('```')
    
    return '\n'.join(result)
