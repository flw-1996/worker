import sys
import os

current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
root_dir = os.path.dirname(os.path.dirname(parent_dir))

for path in [current_dir, parent_dir, root_dir]:
    if path not in sys.path:
        sys.path.insert(0, path)

from solu_agent.agent_mcg.llm.kiro_llm import KiroLLM
from solu_agent.agent_mcg.tools.question_analyzer import is_moshell_coding_question
from solu_agent.agent_mcg.tools.prompt_formatter import format_history_text
from solu_agent.agent_mcg.tools.token_calculator import calculate_token_percentage, format_token_info, estimate_tokens
import solu_agent.agent_mcg.prompt.template_prompt_bak1205 as pt

def test_kirocli_agent():
    print("Testing Kirocli Agent...")
    print("=" * 60)
    
    llm = KiroLLM(
        base_url="http://localhost:5000/solu",
        model="claude-sonnet-4.5",
        agent="mcg",
        timeout=120,
        stream=True
    )
    
    question = "How to check NR cell status"
    chat_history = []
    
    is_coding = is_moshell_coding_question(question)
    recent_history = chat_history[-4:] if len(chat_history) > 4 else chat_history
    chat_history_text = format_history_text(recent_history)
    prompt = question + chat_history_text
    
    context_dir = os.path.join(parent_dir, 'context', 'q_cli_format')
    context_tokens = 0
    if os.path.exists(context_dir):
        for filename in os.listdir(context_dir):
            if filename.endswith('.md'):
                filepath = os.path.join(context_dir, filename)
                with open(filepath, 'r', encoding='utf-8') as f:
                    context_tokens += estimate_tokens(f.read())
    
    user_tokens = calculate_token_percentage(prompt)
    estimated_total = user_tokens['token_count'] + context_tokens
    
    token_info = calculate_token_percentage(prompt)
    token_info['token_count'] = estimated_total
    token_info['percentage'] = round((estimated_total / token_info['max_tokens']) * 100, 1)
    token_info['remaining'] = token_info['max_tokens'] - estimated_total
    token_text = format_token_info(token_info)
    
    prompt = prompt.replace("{token_percentage}", token_text)
    
    print(f"Question: {question}")
    print(f"Question type: {'coding' if is_coding else 'general'}")
    print(f"Estimated tokens: {estimated_total:,}\n")
    print("Response:")
    print("-" * 60)
    
    try:
        for chunk in llm._invoke_stream(prompt):
            print(chunk, end='', flush=True)
        print("\n" + "=" * 60)
        print("✅ Test completed")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_kirocli_agent()
