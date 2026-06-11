#!/usr/bin/env python3
"""
Test script for agent_3gpp
"""

import sys
import os

# Add paths
parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if parent_dir not in sys.path:
    sys.path.append(parent_dir)

from run import Agent3GPP
from common.logger import logger

def test_3gpp_agent():
    """Test Agent3GPP vector store HTTP calls"""
    
    print("Initializing Agent3GPP...")
    try:
        agent = Agent3GPP()
        print("✓ Agent3GPP initialized successfully")
    except Exception as e:
        print(f"✗ Agent3GPP initialization failed: {str(e)}")
        return False
    
    # Test queries
    test_questions = [
        "what is 3GPP TS 38.401",
        "differences between R15 and R16",
        "NR architecture overview"
    ]
    
    for question in test_questions:
        print(f"\nTesting query: {question}")
        try:
            result = agent.run(question, [])
            answer = result.get("answer", "")
            if answer:
                print(f"✓ Query successful")
                print(f"  Answer length: {len(answer)} characters")
                print(f"  Answer preview: {answer[:100]}...")
            else:
                print("✗ Query failed: No answer")
        except Exception as e:
            print(f"✗ Query exception: {str(e)}")
    
    return True

if __name__ == "__main__":
    success = test_3gpp_agent()
    sys.exit(0 if success else 1)