# src/matcher.py
"""
关键词匹配器 - 根据用户问题匹配相关技能
匹配逻辑：文件名包含关键词
"""

import re
from typing import List, Set
from dataclasses import dataclass

from .loader import Skill, SkillLoader


@dataclass
class MatchResult:
    """匹配结果"""
    skill: Skill
    matched_keywords: List[str]
    score: float


class SkillMatcher:
    """技能匹配器"""
    
    def __init__(self, loader: SkillLoader):
        self.loader = loader
        
        # 停用词（不需要匹配的词）
        self.stopwords = {
            '的', '是', '在', '有', '和', '了', '我', '你', '他', '她',
            '这', '那', '什么', '怎么', '如何', '为什么', '哪个', '哪些',
            '一个', '一些', '可以', '能', '会', '要', '想', '请', '帮',
            '告诉我', '解释', '说明', '介绍', '问', '答', '吗', '呢'
        }
    
    def match(self, query: str, max_results: int = 5) -> List[MatchResult]:
        """
        匹配相关技能
        
        Args:
            query: 用户问题
            max_results: 最大返回数量
            
        Returns:
            匹配结果列表
        """
        # 确保技能已加载
        skills = self.loader.scan_skills()
        
        if not skills:
            return []
        
        # 提取关键词
        keywords = self.extract_keywords(query)
        
        if not keywords:
            return []
        
        # 匹配技能
        results = []
        for skill in skills:
            matched = self._match_skill(skill, keywords)
            if matched:
                # 计算得分：匹配关键词数量
                score = len(matched) / len(keywords)
                results.append(MatchResult(
                    skill=skill,
                    matched_keywords=matched,
                    score=score
                ))
        
        # 按得分排序
        results.sort(key=lambda x: x.score, reverse=True)
        
        return results[:max_results]
    
    def _match_skill(self, skill: Skill, keywords: List[str]) -> List[str]:
        """
        匹配单个技能
        
        匹配规则：文件名包含关键词
        
        Args:
            skill: 技能对象
            keywords: 关键词列表
            
        Returns:
            匹配的关键词列表
        """
        matched = []
        
        # 获取文件名（小写）
        filename = skill.filename.lower()
        
        # 获取目录名（小写）
        directory = skill.directory.lower() if skill.directory != "skills" else ""
        
        # 获取技能定义的关键词（小写）
        skill_keywords = [k.lower() for k in skill.keywords]
        
        for keyword in keywords:
            keyword_lower = keyword.lower()
            
            # 检查文件名是否包含关键词
            if keyword_lower in filename:
                matched.append(keyword)
                continue
            
            # 检查目录名是否包含关键词
            if directory and keyword_lower in directory:
                matched.append(keyword)
                continue
            
            # 检查关键词列表
            for sk in skill_keywords:
                if keyword_lower in sk or sk in keyword_lower:
                    matched.append(keyword)
                    break
        
        return matched
    
    def extract_keywords(self, query: str) -> List[str]:
        """
        从问题中提取关键词
        
        Args:
            query: 用户问题
            
        Returns:
            关键词列表
        """
        # 分词（简单实现：按空格和标点分割）
        # 移除标点
        query = re.sub(r'[，。！？、；：""''（）【】《》]', ' ', query)
        
        # 分割
        words = query.split()
        
        # 中文分词（简单实现：提取有意义的词）
        # 对于中文，尝试提取 2-4 字的词
        chinese_pattern = re.compile(r'[\u4e00-\u9fa5]+')
        chinese_matches = chinese_pattern.findall(query)
        
        # 合并所有词
        all_words = words + chinese_matches
        
        # 过滤停用词和短词
        keywords = []
        for word in all_words:
            word = word.strip()
            if len(word) >= 2 and word.lower() not in self.stopwords:
                keywords.append(word)
        
        return list(set(keywords))  # 去重
    
    def get_matched_content(self, results: List[MatchResult]) -> str:
        """
        获取匹配技能的内容（用于构建上下文）
        
        Args:
            results: 匹配结果列表
            
        Returns:
            合并后的内容
        """
        if not results:
            return ""
        
        contents = []
        for result in results:
            skill = result.skill
            content = f"## {skill.name}\n\n{skill.content}"
            contents.append(content)
        
        return "\n\n---\n\n".join(contents)
    
    def get_loaded_skills_info(self, results: List[MatchResult]) -> List[dict]:
        """
        获取已加载技能的信息（用于 UI 显示）
        
        Args:
            results: 匹配结果列表
            
        Returns:
            技能信息列表
        """
        return [
            {
                "name": r.skill.name,
                "filename": r.skill.filename,
                "directory": r.skill.directory,
                "description": r.skill.description,
                "matched_keywords": r.matched_keywords,
                "score": r.score,
                "path": r.skill.path
            }
            for r in results
        ]