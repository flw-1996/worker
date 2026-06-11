import re
from typing import Tuple, List

def validate_moshell_syntax(code: str) -> Tuple[bool, List[str]]:
    """Validate Moshell syntax, return (is_valid, error_list)"""
    errors = []
    
    # Check func/endfunc pairing
    func_count = len(re.findall(r'\bfunc\b', code))
    endfunc_count = len(re.findall(r'\bendfunc\b', code))
    if func_count != endfunc_count:
        errors.append(f"func/endfunc mismatch: {func_count} func vs {endfunc_count} endfunc")
    
    # Check for/done pairing
    for_count = len(re.findall(r'\bfor\b', code))
    done_count = len(re.findall(r'\bdone\b', code))
    if for_count != done_count:
        errors.append(f"for/done mismatch: {for_count} for vs {done_count} done")
    
    # Check if/fi pairing
    if_count = len(re.findall(r'\bif\b', code))
    fi_count = len(re.findall(r'\bfi\b', code))
    if if_count != fi_count:
        errors.append(f"if/fi mismatch: {if_count} if vs {fi_count} fi")
    
    # Check forbidden syntax
    if re.search(r'\bloop\b', code):
        errors.append("Forbidden: 'loop', use 'for' instead")
    if re.search(r'\bendloop\b', code):
        errors.append("Forbidden: 'endloop', use 'done' instead")
    if re.search(r'\bthen\b', code):
        errors.append("Forbidden: 'then', Moshell if syntax is: if $var ~ pattern ... else ... fi")
    if re.search(r'\bendif\b', code):
        errors.append("Forbidden: 'endif', use 'fi' instead")
    if re.search(r'\belif\b', code):
        errors.append("Forbidden: 'elif', Moshell does not support elif, use nested if or multiple if blocks")
    if re.search(r'\becho\b', code):
        errors.append("Forbidden: 'echo', use 'print' instead")
    if re.search(r'\bpr\b', code):
        errors.append("Forbidden: 'pr', use 'print' instead")
    if re.search(r'\bsleep\b', code):
        errors.append("Forbidden: 'sleep', use 'wait' instead")
    if re.search(r'==', code):
        errors.append("Forbidden: '==', use '~' for pattern matching")
    if re.search(r'\$\{', code):
        errors.append("Forbidden: '${var}' format, use '$var' instead")
    
    # Check variable format
    invalid_vars = re.findall(r'\$[^a-zA-Z_]', code)
    if invalid_vars:
        errors.append(f"Invalid variable format: {set(invalid_vars)}")
    
    return len(errors) == 0, errors

def extract_moshell_code(text: str) -> str:
    """Extract Moshell code block from LLM response"""
    match = re.search(r'```(?:moshell)?\n(.*?)\n```', text, re.DOTALL)
    return match.group(1).strip() if match else text.strip()

def format_validation_result(is_valid: bool, errors: List[str]) -> str:
    """Format validation result"""
    if is_valid:
        return "✅ Syntax validation passed"
    return f"❌ Syntax errors:\n" + "\n".join(f"  - {e}" for e in errors)
