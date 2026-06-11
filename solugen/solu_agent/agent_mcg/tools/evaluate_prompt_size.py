"""Evaluate prompt size for Amazon Q context limit"""
import sys
import os

current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
root_dir = os.path.dirname(parent_dir)

for path in [current_dir, parent_dir, root_dir]:
    if path not in sys.path:
        sys.path.insert(0, path)

import solu_agent.agent_mcg.prompt.template_prompt_bak1205 as pt
import solu_agent.agent_mcg.template_moshell_code as ct
import solu_agent.agent_mcg.tools.code_templates.moshell_grammar as mg
from token_calculator import estimate_tokens, TIKTOKEN_AVAILABLE


def format_templates(templates: dict) -> str:
    result = ["### Available Moshell Templates:\n"]
    for name, code in templates.items():
        result.append(f"**{name}:**")
        result.append("```moshell")
        result.append(code.strip())
        result.append("```\n")
    return "\n".join(result)


def evaluate_prompt_size():
    
    AMAZON_Q_MAX_TOKENS = 200000
    
    print("=" * 80)
    print("AMAZON Q PROMPT SIZE EVALUATION")
    print("=" * 80)
    method = "tiktoken (accurate)" if TIKTOKEN_AVAILABLE else "estimate (char/4)"
    print(f"\nAmazon Q Max Context: {AMAZON_Q_MAX_TOKENS:,} tokens")
    print(f"Token Calculation Method: {method}\n")
    print("-" * 80)
    print("1. GENERATE CODE PROMPT (for coding questions)")
    print("-" * 80)
    
    grammar_text = mg.get_syntax_guide()
    templates_text = format_templates(ct.ALL_TEMPLATES)

    sample_history = "user: previous question\nassistant: previous answer\n" * 3
    sample_question = "Generate a script to check cell status"
    
    code_prompt = pt.generate_code_prompt.format(
        moshell_grammar=grammar_text,
        templates="",
        context=templates_text,
        chat_history=sample_history,
        question=sample_question,
        token_percentage="0.00%"
    )
    
    code_prompt_chars = len(code_prompt)
    code_prompt_tokens = estimate_tokens(code_prompt)
    
    print(f"Base Prompt Template: {len(pt.generate_code_prompt):,} chars")
    print(f"Moshell Grammar: {len(grammar_text):,} chars (~{estimate_tokens(grammar_text):,} tokens)")
    print(f"Code Templates: {len(templates_text):,} chars (~{estimate_tokens(templates_text):,} tokens)")
    print(f"Sample History: {len(sample_history):,} chars (~{estimate_tokens(sample_history):,} tokens)")
    print(f"Sample Question: {len(sample_question):,} chars (~{estimate_tokens(sample_question):,} tokens)")
    print(f"\nTotal Prompt Size: {code_prompt_chars:,} chars (~{code_prompt_tokens:,} tokens)")
    print(f"Percentage of Max: {(code_prompt_tokens / AMAZON_Q_MAX_TOKENS * 100):.2f}%")
    
    if code_prompt_tokens > AMAZON_Q_MAX_TOKENS:
        print("WARNING: Prompt exceeds Amazon Q context limit!")
    else:
        print(f"OK: {AMAZON_Q_MAX_TOKENS - code_prompt_tokens:,} tokens remaining")
    
    print("\n" + "-" * 80)
    print("2. GENERAL QA PROMPT (for non-coding questions)")
    print("-" * 80)
    
    qa_prompt = pt.general_qa_prompt.format(
        chat_history=sample_history,
        question=sample_question
    )
    
    qa_prompt_chars = len(qa_prompt)
    qa_prompt_tokens = estimate_tokens(qa_prompt)
    
    print(f"Total Prompt Size: {qa_prompt_chars:,} chars (~{qa_prompt_tokens:,} tokens)")
    print(f"Percentage of Max: {(qa_prompt_tokens / AMAZON_Q_MAX_TOKENS * 100):.2f}%")
    
    if qa_prompt_tokens > AMAZON_Q_MAX_TOKENS:
        print("WARNING: Prompt exceeds Amazon Q context limit!")
    else:
        print(f"OK: {AMAZON_Q_MAX_TOKENS - qa_prompt_tokens:,} tokens remaining")
    
    print("\n" + "-" * 80)
    print("3. COMPONENT SIZE BREAKDOWN")
    print("-" * 80)
    
    components = {
        "Base Prompt Template": len(pt.generate_code_prompt),
        "Moshell Grammar": len(grammar_text),
        "Code Templates": len(templates_text),
        "General QA Template": len(pt.general_qa_prompt)
    }
    
    for name, size in sorted(components.items(), key=lambda x: x[1], reverse=True):
        tokens = estimate_tokens(str(size))
        print(f"{name:.<40} {size:>8,} chars (~{tokens:>6,} tokens)")
    
    print("\n" + "=" * 80)
    print("RECOMMENDATIONS")
    print("=" * 80)
    
    if code_prompt_tokens < AMAZON_Q_MAX_TOKENS * 0.5:
        print("[OK] Prompt size is healthy (< 50% of max context)")
    elif code_prompt_tokens < AMAZON_Q_MAX_TOKENS * 0.7:
        print("[WARNING] Prompt size is moderate (50-70% of max context)")
        print("   Consider optimizing if adding more content")
    elif code_prompt_tokens < AMAZON_Q_MAX_TOKENS:
        print("[WARNING] Prompt size is high (70-100% of max context)")
        print("   Recommend optimization:")
        print("   - Reduce template examples")
        print("   - Shorten grammar guide")
        print("   - Limit chat history to 3 messages")
    else:
        print("[CRITICAL] Prompt exceeds context limit!")
        print("   MUST optimize:")
        print("   - Remove redundant templates")
        print("   - Compress grammar guide")
        print("   - Reduce chat history to 2 messages")
    
    print("\n" + "=" * 80)


if __name__ == "__main__":
    evaluate_prompt_size()
