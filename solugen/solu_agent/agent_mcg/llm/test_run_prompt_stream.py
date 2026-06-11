#!/usr/bin/env python3
import sys
import os

current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

from run_prompt import AgentMCG

question = """
1. How to check NR cell status
"""

print("Testing AgentMCG with stream=True...")
print("=" * 60)

agent = AgentMCG(
    llm_url="http://localhost:5000/solu",
    model="claude-sonnet-4.5",
    stream=True
)

print(f"Question: {question}\n")
print("Streaming response:")
print("-" * 60)

for chunk in agent.run(question):
    print(chunk, end='', flush=True)

print("\n" + "=" * 60)
print("Stream completed.")
