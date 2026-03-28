# src/loader.py
"""
技能加载器 - 扫描和加载 skills 目录下的 Markdown 文件
"""

import os
from pathlib import Path
from typing import List, Optional
from dataclasses import dataclass
import yaml


@dataclass
class Skill:
    """技能数据类"""
    name: str
    description: str
    keywords: List[str]
    content: str
    path: str
    
    @property
    def filename(self) -> str:
        """获取文件名（不含扩展名）"""
        return Path(self.path).stem
    
    @property
    def directory(self) -> str:
        """获取所在目录名"""
        return Path(self.path).parent.name


class SkillLoader:
    """技能加载器"""
    
    def __init__(self, skills_dir: str = "skills"):
        self.skills_dir = Path(skills_dir)
        self._skills: List[Skill] = []
        self._loaded = False
    
    def scan_skills(self, force_reload: bool = False) -> List[Skill]:
        """
        扫描所有技能文件
        
        Args:
            force_reload: 是否强制重新加载
            
        Returns:
            技能列表
        """
        if self._loaded and not force_reload:
            return self._skills
        
        self._skills = []
        
        if not self.skills_dir.exists():
            return self._skills
        
        # 递归扫描所有 .md 文件
        for md_file in self.skills_dir.rglob("*.md"):
            skill = self.load_skill(str(md_file))
            if skill:
                self._skills.append(skill)
        
        self._loaded = True
        return self._skills
    
    def load_skill(self, path: str) -> Optional[Skill]:
        """
        加载单个技能文件
        
        Args:
            path: 文件路径
            
        Returns:
            Skill 对象或 None
        """
        path = Path(path)
        
        if not path.exists():
            return None
        
        try:
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # 解析 YAML frontmatter
            metadata = self._parse_frontmatter(content)
            
            # 提取正文（去掉 frontmatter）
            body = self._extract_body(content)
            
            # 使用文件名作为默认关键词
            filename = path.stem
            default_keywords = [filename.lower()]
            
            # 从目录名添加关键词
            parent_dir = path.parent.name
            if parent_dir != "skills":
                default_keywords.append(parent_dir.lower())
            
            return Skill(
                name=metadata.get('name', filename),
                description=metadata.get('description', ''),
                keywords=metadata.get('keywords', default_keywords),
                content=body,
                path=str(path)
            )
            
        except Exception as e:
            print(f"加载技能文件失败: {path}, 错误: {e}")
            return None
    
    def _parse_frontmatter(self, content: str) -> dict:
        """解析 YAML frontmatter"""
        if not content.startswith('---'):
            return {}
        
        try:
            # 找到第二个 ---
            end_idx = content.index('---', 3)
            frontmatter = content[3:end_idx].strip()
            return yaml.safe_load(frontmatter) or {}
        except (ValueError, yaml.YAMLError):
            return {}
    
    def _extract_body(self, content: str) -> str:
        """提取正文内容"""
        if not content.startswith('---'):
            return content
        
        try:
            end_idx = content.index('---', 3)
            return content[end_idx + 3:].strip()
        except ValueError:
            return content
    
    def get_skill_by_name(self, name: str) -> Optional[Skill]:
        """根据名称获取技能"""
        for skill in self._skills:
            if skill.name == name or skill.filename == name:
                return skill
        return None
    
    def get_skills_by_directory(self, directory: str) -> List[Skill]:
        """获取指定目录下的所有技能"""
        return [s for s in self._skills if s.directory == directory]
    
    def list_directories(self) -> List[str]:
        """列出所有技能目录"""
        dirs = set()
        for skill in self._skills:
            if skill.directory != "skills":
                dirs.add(skill.directory)
        return list(dirs)
    
    def reload(self) -> List[Skill]:
        """重新加载所有技能"""
        return self.scan_skills(force_reload=True)


# 全局加载器实例
_loader: Optional[SkillLoader] = None


def get_loader(skills_dir: str = "skills") -> SkillLoader:
    """获取全局加载器实例"""
    global _loader
    if _loader is None:
        _loader = SkillLoader(skills_dir)
    return _loader