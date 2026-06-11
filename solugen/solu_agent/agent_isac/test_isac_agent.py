#!/usr/bin/env python3
"""
Test script for agent_isac
"""

import sys
import os

# Add paths
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.append(current_dir)
parent_path = [current_dir, ".."]
parent_dir = os.path.join(*parent_path)
if parent_dir not in sys.path:
    sys.path.append(parent_dir)

from run import AgentISAC
from common.logger import logger

def test_isac_agent():
    """Test AgentISAC vector store HTTP calls"""
    
    print("Initializing AgentISAC...")
    try:
        agent = AgentISAC()
        print("✓ AgentISAC initialized successfully")
    except Exception as e:
        print(f"✗ AgentISAC initialization failed: {str(e)}")
        return False
    
    # Test queries
    test_questions = [
        "what is DPDK",
        "ISAC project overview",
        "network configuration"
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
    success = test_isac_agent()
    sys.exit(0 if success else 1)