# tests/test_llm.py
"""
测试 LLM 封装
"""

import sys
import os
from pathlib import Path

# 添加项目根目录到路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from dotenv import load_dotenv
load_dotenv()

from src.llm import QwenLLM


def test_llm_init():
    """测试 LLM 初始化"""
    api_key = os.getenv("DASHSCOPE_API_KEY")
    
    if not api_key:
        print("⚠️ 跳过测试: DASHSCOPE_API_KEY 未设置")
        return
    
    llm = QwenLLM(api_key=api_key)
    print(f"✅ LLM 初始化成功")
    print(f"   模型: {llm.model}")
    print(f"   Base URL: {llm.base_url}")


def test_llm_chat():
    """测试对话功能"""
    api_key = os.getenv("DASHSCOPE_API_KEY")
    
    if not api_key:
        print("⚠️ 跳过测试: DASHSCOPE_API_KEY 未设置")
        return
    
    llm = QwenLLM(api_key=api_key)
    
    query = "1+1等于几？"
    context = "这是一个简单的数学问题"
    
    print(f"\n问题: {query}")
    print(f"上下文: {context}")
    print(f"\n回答: ", end="")
    
    response = llm.chat(query, context)
    print(response)


def test_llm_stream():
    """测试流式输出"""
    api_key = os.getenv("DASHSCOPE_API_KEY")
    
    if not api_key:
        print("⚠️ 跳过测试: DASHSCOPE_API_KEY 未设置")
        return
    
    llm = QwenLLM(api_key=api_key)
    
    query = "用一句话介绍 Python"
    
    print(f"\n问题: {query}")
    print(f"\n回答: ", end="")
    
    for chunk in llm.chat_stream(query):
        print(chunk, end="", flush=True)
    
    print()


if __name__ == "__main__":
    test_llm_init()
    test_llm_chat()
    test_llm_stream()
    print("\n✅ 测试完成！")