#!/usr/bin/env python3
"""
测试改造后的MumAgent
"""

import sys
import os

# 添加路径
parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if parent_dir not in sys.path:
    sys.path.append(parent_dir)

from run import MumAgent
from common.logger import logger

def test_mum_agent():
    """测试MumAgent的向量库REST调用"""
    
    print("初始化MumAgent...")
    try:
        agent = MumAgent()
        print("✓ MumAgent初始化成功")
    except Exception as e:
        print(f"✗ MumAgent初始化失败: {str(e)}")
        return False
    
    # 测试查询
    test_questions = [
        "what is 5G",
        "network architecture",
        "what is RAN"
    ]
    
    for question in test_questions:
        print(f"\n测试查询: {question}")
        try:
            result = agent.run(question, [])
            answer = result.get("answer", "")
            if answer:
                print(f"✓ 查询成功")
                print(f"  回答长度: {len(answer)} 字符")
                print(f"  回答预览: {answer[:100]}...")
            else:
                print("✗ 查询失败: 无回答")
        except Exception as e:
            print(f"✗ 查询异常: {str(e)}")
    
    return True

if __name__ == "__main__":
    success = test_mum_agent()
    sys.exit(0 if success else 1)