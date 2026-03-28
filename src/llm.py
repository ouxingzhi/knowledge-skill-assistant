# src/llm.py
"""
千问 LLM 封装
"""

import os
from typing import List, Optional, Dict
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder


class QwenLLM:
    """千问 LLM 封装"""
    
    def __init__(
        self,
        api_key: Optional[str] = None,
        base_url: Optional[str] = None,
        model: str = "qwen3-coder-plus"
    ):
        """
        初始化千问 LLM
        
        Args:
            api_key: API 密钥（默认从环境变量读取）
            base_url: API 地址（默认从环境变量读取）
            model: 模型名称
        """
        self.api_key = api_key or os.getenv("DASHSCOPE_API_KEY")
        self.base_url = base_url or os.getenv("CODING_BASE_URL") or "https://coding.dashscope.aliyuncs.com/v1"
        self.model = model
        
        if not self.api_key:
            raise ValueError("请设置 DASHSCOPE_API_KEY 环境变量或传入 api_key 参数")
        
        # 初始化 LangChain ChatOpenAI
        self.llm = ChatOpenAI(
            model=self.model,
            openai_api_key=self.api_key,
            openai_api_base=self.base_url,
            temperature=0.7
        )
        
        # 系统提示词
        self.system_prompt = """你是一个知识助手，基于提供的知识技能回答用户问题。

请遵循以下规则：
1. 优先使用提供的知识内容回答问题
2. 如果知识中没有相关信息，可以基于常识回答，但要说明"知识库中暂无相关信息"
3. 回答要简洁、准确、有帮助
4. 如果不确定，请诚实说明

当前已加载的知识技能：
{context}
"""
    
    def chat(
        self,
        query: str,
        context: str = "",
        history: Optional[List[Dict]] = None
    ) -> str:
        """
        发送对话请求
        
        Args:
            query: 用户问题
            context: 上下文（技能内容）
            history: 对话历史
            
        Returns:
            AI 回复
        """
        # 构建消息列表
        messages = []
        
        # 系统消息
        system_content = self.system_prompt.format(context=context or "无")
        messages.append(SystemMessage(content=system_content))
        
        # 历史消息
        if history:
            for msg in history:
                if msg.get("role") == "user":
                    messages.append(HumanMessage(content=msg["content"]))
                elif msg.get("role") == "assistant":
                    messages.append(AIMessage(content=msg["content"]))
        
        # 用户消息
        messages.append(HumanMessage(content=query))
        
        # 调用 LLM
        response = self.llm.invoke(messages)
        
        return response.content
    
    def chat_stream(
        self,
        query: str,
        context: str = "",
        history: Optional[List[Dict]] = None
    ):
        """
        流式对话（用于 Web UI）
        
        Args:
            query: 用户问题
            context: 上下文
            history: 对话历史
            
        Yields:
            文本片段
        """
        # 构建消息
        messages = []
        system_content = self.system_prompt.format(context=context or "无")
        messages.append(SystemMessage(content=system_content))
        
        if history:
            for msg in history:
                if msg.get("role") == "user":
                    messages.append(HumanMessage(content=msg["content"]))
                elif msg.get("role") == "assistant":
                    messages.append(AIMessage(content=msg["content"]))
        
        messages.append(HumanMessage(content=query))
        
        # 流式调用
        for chunk in self.llm.stream(messages):
            yield chunk.content
    
    def set_system_prompt(self, prompt: str):
        """设置自定义系统提示词"""
        self.system_prompt = prompt


# 全局 LLM 实例
_llm: Optional[QwenLLM] = None


def get_llm() -> QwenLLM:
    """获取全局 LLM 实例"""
    global _llm
    if _llm is None:
        _llm = QwenLLM()
    return _llm