# src/chat.py
"""
对话管理
"""

import os
import json
from typing import List, Dict, Optional
from datetime import datetime
from pathlib import Path

from .loader import SkillLoader, get_loader
from .matcher import SkillMatcher, MatchResult
from .llm import QwenLLM, get_llm


class ChatManager:
    """对话管理器"""
    
    def __init__(
        self,
        llm: Optional[QwenLLM] = None,
        loader: Optional[SkillLoader] = None,
        history_dir: str = "data/history"
    ):
        """
        初始化对话管理器
        
        Args:
            llm: LLM 实例
            loader: 技能加载器
            history_dir: 历史记录存储目录
        """
        self.llm = llm or get_llm()
        self.loader = loader or get_loader()
        self.matcher = SkillMatcher(self.loader)
        self.history_dir = Path(history_dir)
        
        # 当前对话历史
        self.current_history: List[Dict] = []
        
        # 当前会话 ID
        self.session_id: Optional[str] = None
        
        # 确保历史目录存在
        self.history_dir.mkdir(parents=True, exist_ok=True)
    
    def ask(self, query: str, stream: bool = False):
        """
        处理用户问题
        
        Args:
            query: 用户问题
            stream: 是否流式输出
            
        Returns:
            AI 回复（字符串或生成器）
        """
        # 1. 匹配相关技能
        match_results = self.matcher.match(query)
        
        # 2. 获取匹配的上下文
        context = self.matcher.get_matched_content(match_results)
        
        # 3. 记录用户问题
        self.current_history.append({
            "role": "user",
            "content": query,
            "timestamp": datetime.now().isoformat()
        })
        
        # 4. 调用 LLM
        if stream:
            return self._stream_response(query, context, match_results)
        else:
            response = self.llm.chat(query, context, self.current_history[:-1])
            
            # 记录 AI 回复
            self.current_history.append({
                "role": "assistant",
                "content": response,
                "timestamp": datetime.now().isoformat(),
                "loaded_skills": self.matcher.get_loaded_skills_info(match_results)
            })
            
            return response
    
    def _stream_response(self, query: str, context: str, match_results: List[MatchResult]):
        """流式响应（内部方法）"""
        full_response = ""
        
        for chunk in self.llm.chat_stream(query, context, self.current_history[:-1]):
            full_response += chunk
            yield chunk
        
        # 记录完整回复
        self.current_history.append({
            "role": "assistant",
            "content": full_response,
            "timestamp": datetime.now().isoformat(),
            "loaded_skills": self.matcher.get_loaded_skills_info(match_results)
        })
    
    def get_loaded_skills(self, query: str) -> List[dict]:
        """
        获取问题匹配的技能（不调用 LLM）
        
        Args:
            query: 用户问题
            
        Returns:
            技能信息列表
        """
        match_results = self.matcher.match(query)
        return self.matcher.get_loaded_skills_info(match_results)
    
    def clear_history(self):
        """清空当前对话历史"""
        self.current_history = []
    
    def new_session(self) -> str:
        """
        开始新会话
        
        Returns:
            会话 ID
        """
        # 保存当前会话（如果有历史）
        if self.current_history:
            self.save_session()
        
        # 重置
        self.current_history = []
        self.session_id = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        return self.session_id
    
    def save_session(self, session_id: Optional[str] = None) -> str:
        """
        保存会话历史
        
        Args:
            session_id: 会话 ID（可选）
            
        Returns:
            保存的会话 ID
        """
        if not self.current_history:
            return ""
        
        sid = session_id or self.session_id or datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # 构建保存数据
        data = {
            "session_id": sid,
            "created_at": self.current_history[0].get("timestamp", datetime.now().isoformat()),
            "updated_at": datetime.now().isoformat(),
            "messages": self.current_history
        }
        
        # 保存到文件
        file_path = self.history_dir / f"{sid}.json"
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        
        self.session_id = sid
        return sid
    
    def load_session(self, session_id: str) -> bool:
        """
        加载会话历史
        
        Args:
            session_id: 会话 ID
            
        Returns:
            是否成功加载
        """
        file_path = self.history_dir / f"{session_id}.json"
        
        if not file_path.exists():
            return False
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            self.current_history = data.get("messages", [])
            self.session_id = session_id
            return True
            
        except Exception as e:
            print(f"加载会话失败: {e}")
            return False
    
    def list_sessions(self) -> List[dict]:
        """
        列出所有会话
        
        Returns:
            会话列表
        """
        sessions = []
        
        for file_path in self.history_dir.glob("*.json"):
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                
                sessions.append({
                    "session_id": data.get("session_id", file_path.stem),
                    "created_at": data.get("created_at", ""),
                    "updated_at": data.get("updated_at", ""),
                    "message_count": len(data.get("messages", []))
                })
            except:
                continue
        
        # 按更新时间排序
        sessions.sort(key=lambda x: x.get("updated_at", ""), reverse=True)
        
        return sessions
    
    def delete_session(self, session_id: str) -> bool:
        """
        删除会话
        
        Args:
            session_id: 会话 ID
            
        Returns:
            是否成功删除
        """
        file_path = self.history_dir / f"{session_id}.json"
        
        if file_path.exists():
            file_path.unlink()
            return True
        
        return False