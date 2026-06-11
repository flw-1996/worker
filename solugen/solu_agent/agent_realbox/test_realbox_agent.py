#!/usr/bin/env python3
"""
Test script for agent_realbox
"""

import sys
import os

# Add paths
parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if parent_dir not in sys.path:
    sys.path.append(parent_dir)

from run import RealboxAgent
from common.logger import logger

def test_realbox_agent():
    """Test RealboxAgent vector store HTTP calls"""

    print("Initializing RealboxAgent...")
    try:
        agent = RealboxAgent()
        print(agent.introduction())
        print("✓ RealboxAgent initialized successfully")
    except Exception as e:
        print(f"✗ RealboxAgent initialization failed: {str(e)}")
        return False

    chat_history = []

    while True:
        try:
            user_input = input("\n👤 Please input your question (Input 'exit' to exit): ").strip()
            
            if user_input.lower() == 'exit':
                print("👋 BYE!")
                break
                
            if not user_input:
                continue

            result = agent.run(user_input, chat_history)

            print(f"\n🤖 {result['answer']}")
            chat_history = result['chat_history']
            
        except KeyboardInterrupt:
            print("\n👋 User Interrupt")
            break
        except Exception as e:
            print(f"\n❌ Error: {str(e)}")
            continue

    # Test queries
    # test_questions = [
    #     "list all scenarios",
    #     "replay zhangjiagang scenario",
    #     "select config 1",
    #     "check result"
    # ]

    # for question in test_questions:
    #     print(f"\nTesting query: {question}")
    #     try:
    #         result = agent.run(question, [])
    #         answer = result.get("answer", "")
    #         if answer:
    #             print(f"✓ Query successful")
    #             print(f"  Answer length: {len(answer)} characters")
    #             print(f"  Answer preview: {answer[:100]}...")
    #         else:
    #             print("✗ Query failed: No answer")
    #     except Exception as e:
    #         print(f"✗ Query exception: {str(e)}")

    return True

if __name__ == "__main__":
    success = test_realbox_agent()
    sys.exit(0 if success else 1)