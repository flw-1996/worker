"""Prompt and response formatting utilities"""
import re
from typing import List, Dict


def format_history_text(chat_history: List[Dict], depth: int = 5) -> str:
    history_text = ""
    if chat_history:
        for msg in chat_history[-depth:]:
            msg_type = msg.get('type', '')
            if msg_type == 'human':
                content = msg.get('human', '')
                history_text += f"user: {content}\n"
            elif msg_type == 'ai':
                content = msg.get('ai', '')
                history_text += f"assistant: {content}\n"
    return history_text


def format_templates_to_markdown(templates: dict) -> str:
    if not templates:
        return ""
    
    parts = ["### Available Moshell Templates:\n"]
    for name, code in templates.items():
        parts.extend([
            f"**{name}:**",
            "```moshell",
            code.strip(),
            "```\n"
        ])
    return "\n".join(parts)

def format_answer(answer: str) -> str:
    answer = re.sub(r'^(&gt;|>|\||\u2502)\s*', '', answer, flags=re.MULTILINE)
    answer = answer.strip()
    answer = _add_markdown_format(answer)
    return answer


def format_general_answer(answer: str) -> str:
    answer = re.sub(r'^(&gt;|>|\||\u2502)\s*', '', answer, flags=re.MULTILINE)
    answer = answer.strip()
    return answer


def _add_markdown_format(text: str) -> str:
    import html
    lines = text.split('\n')
    result = []
    in_code_block = False
    has_moshell_markers = False
    
    for line in lines:
        line = html.unescape(line)
        cleaned_line = re.sub(r'^(&gt;|>|\||\u2502)\s*', '', line)
        
        if not in_code_block and '#MOSHELL_CODE_START' in cleaned_line:
            has_moshell_markers = True
            result.append('```moshell')
            result.append(cleaned_line)
            in_code_block = True
            continue
        
        if in_code_block and '#MOSHELL_CODE_STOP' in cleaned_line:
            result.append(cleaned_line)
            result.append('```')
            in_code_block = False
            continue
        
        if not has_moshell_markers and not in_code_block and ('<strong>Moshell Code Content:</strong>' in cleaned_line or re.search(r'^Moshell Code Content:', cleaned_line)):
            cleaned_line = re.sub(r'Moshell Code Content:', r'<strong>Moshell Code Content:</strong> 💻', cleaned_line)
            result.append(cleaned_line)
            result.append('```moshell')
            in_code_block = True
            continue
        
        if not has_moshell_markers and in_code_block and ('<strong>Usage:</strong>' in cleaned_line or re.search(r'^Usage:', cleaned_line)):
            result.append('```')
            in_code_block = False
            cleaned_line = re.sub(r'Usage:', r'<strong>Usage:</strong> 🔧', cleaned_line)
            result.append(cleaned_line)
            continue
        
        title_icons = {
            'Introduction': '📋',
            'Brief Name': '📝',
            'Moshell Code Content': '💻',
            'Usage': '🔧',
            'Description': '📖',
            'Note': '⚠️',
            'How to Run': '▶️',
            'Context Token Usage': '📊',
            'Token Percentage': '📈'
        }
        for title, icon in title_icons.items():
            if f'{title}:' in cleaned_line:
                cleaned_line = re.sub(rf'{title}:', rf'<strong>{title}:</strong> {icon}', cleaned_line)
                break
        
        if in_code_block:
            stripped = cleaned_line.strip()
            if stripped in ['```', '```moshell', 'moshell']:
                continue
        
        if not in_code_block and re.search(r'^\s*run\s+.*\.mos', cleaned_line):
            result.append('```')
            result.append(cleaned_line)
            result.append('```')
            continue
        
        if not in_code_block:
            if cleaned_line.strip() not in ['```', '```moshell', '```bash', '```sh']:
                cleaned_line = re.sub(r'`([^`]+)`', r'<code>\1</code>', cleaned_line)
        
        result.append(cleaned_line)
    
    if in_code_block:
        result.append('```')
    
    return '\n'.join(result)
