# src/__init__.py
"""
Knowledge Skill Assistant - 源码包
"""

from .loader import Skill, SkillLoader, get_loader
from .matcher import SkillMatcher, MatchResult
from .llm import QwenLLM, get_llm
from .chat import ChatManager

__all__ = [
    "Skill",
    "SkillLoader", 
    "get_loader",
    "SkillMatcher",
    "MatchResult",
    "QwenLLM",
    "get_llm",
    "ChatManager"
]