# tests/test_loader.py
"""
测试技能加载器
"""

import sys
from pathlib import Path

# 添加项目根目录到路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src.loader import SkillLoader, Skill


def test_scan_skills():
    """测试扫描技能"""
    loader = SkillLoader("skills")
    skills = loader.scan_skills()
    
    print(f"扫描到 {len(skills)} 个技能:")
    for skill in skills:
        print(f"  - {skill.name} ({skill.directory})")
    
    assert len(skills) > 0, "应该找到至少一个技能"


def test_load_skill():
    """测试加载单个技能"""
    loader = SkillLoader("skills")
    skills = loader.scan_skills()
    
    if skills:
        skill = skills[0]
        print(f"\n技能详情:")
        print(f"  名称: {skill.name}")
        print(f"  描述: {skill.description}")
        print(f"  关键词: {skill.keywords}")
        print(f"  文件名: {skill.filename}")
        print(f"  目录: {skill.directory}")
        print(f"  内容预览: {skill.content[:100]}...")


def test_get_skill_by_name():
    """测试按名称获取技能"""
    loader = SkillLoader("skills")
    loader.scan_skills()
    
    # 尝试获取 Python 技能
    skill = loader.get_skill_by_name("basics")
    
    if skill:
        print(f"\n找到技能: {skill.name}")
        assert "python" in skill.content.lower() or "Python" in skill.content
    else:
        print("未找到 basics 技能")


if __name__ == "__main__":
    test_scan_skills()
    test_load_skill()
    test_get_skill_by_name()
    print("\n✅ 测试通过！")