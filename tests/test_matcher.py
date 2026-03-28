# tests/test_matcher.py
"""
测试关键词匹配器
"""

import sys
from pathlib import Path

# 添加项目根目录到路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src.loader import SkillLoader
from src.matcher import SkillMatcher


def test_match():
    """测试匹配功能"""
    loader = SkillLoader("skills")
    matcher = SkillMatcher(loader)
    
    # 测试 Python 相关问题
    query = "Python 如何处理异常？"
    results = matcher.match(query)
    
    print(f"问题: {query}")
    print(f"匹配结果:")
    for r in results:
        print(f"  - {r.skill.name} (得分: {r.score:.2f})")
        print(f"    匹配关键词: {r.matched_keywords}")
    
    assert len(results) > 0, "应该匹配到技能"


def test_extract_keywords():
    """测试关键词提取"""
    loader = SkillLoader("skills")
    matcher = SkillMatcher(loader)
    
    queries = [
        "Python 如何处理异常？",
        "SQL 怎么写 JOIN 查询？",
        "RESTful API 怎么设计？"
    ]
    
    for query in queries:
        keywords = matcher.extract_keywords(query)
        print(f"\n问题: {query}")
        print(f"关键词: {keywords}")


def test_get_matched_content():
    """测试获取匹配内容"""
    loader = SkillLoader("skills")
    matcher = SkillMatcher(loader)
    
    query = "Python 装饰器怎么用？"
    results = matcher.match(query)
    
    if results:
        content = matcher.get_matched_content(results)
        print(f"\n问题: {query}")
        print(f"上下文长度: {len(content)} 字符")
        print(f"内容预览:\n{content[:200]}...")


if __name__ == "__main__":
    test_match()
    test_extract_keywords()
    test_get_matched_content()
    print("\n✅ 测试通过！")