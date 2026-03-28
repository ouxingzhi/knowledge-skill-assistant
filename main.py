#!/usr/bin/env python3
"""
Knowledge Skill Assistant - 入口文件
"""

import os
import sys
from pathlib import Path

# 添加项目根目录到 Python 路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from dotenv import load_dotenv
from src import ChatManager, get_loader

# 加载环境变量
load_dotenv()


def main():
    """主函数 - CLI 模式"""
    print("=" * 50)
    print("📚 Knowledge Skill Assistant")
    print("=" * 50)
    print()
    
    # 初始化
    loader = get_loader()
    skills = loader.scan_skills()
    print(f"✅ 已加载 {len(skills)} 个技能")
    print()
    
    chat_manager = ChatManager()
    
    print("输入 'quit' 退出, 'skills' 查看技能列表")
    print("-" * 50)
    
    while True:
        try:
            query = input("\n👤 你: ").strip()
            
            if not query:
                continue
            
            if query.lower() == 'quit':
                print("再见！👋")
                break
            
            if query.lower() == 'skills':
                print("\n📚 技能列表:")
                for skill in skills:
                    print(f"  - {skill.name} ({skill.directory})")
                continue
            
            # 获取匹配的技能
            loaded_skills = chat_manager.get_loaded_skills(query)
            
            if loaded_skills:
                print("\n📎 已加载技能:")
                for s in loaded_skills:
                    print(f"  - {s['name']} (匹配: {', '.join(s['matched_keywords'])})")
            
            # 调用 LLM
            print("\n🤖 助手: ", end="")
            response = chat_manager.ask(query)
            print(response)
            
        except KeyboardInterrupt:
            print("\n\n再见！👋")
            break
        except Exception as e:
            print(f"\n❌ 错误: {e}")


if __name__ == "__main__":
    main()