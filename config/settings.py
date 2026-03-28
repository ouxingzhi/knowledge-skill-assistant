# config/settings.py
"""
配置管理
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()


class Settings:
    """应用配置"""
    
    # 项目根目录
    BASE_DIR: Path = Path(__file__).parent.parent
    
    # API 配置
    DASHSCOPE_API_KEY: str = os.getenv("DASHSCOPE_API_KEY", "")
    DASHSCOPE_BASE_URL: str = os.getenv("DASHSCOPE_BASE_URL", "https://dashscope.aliyuncs.com/compatible-mode/v1")
    CODING_BASE_URL: str = os.getenv("CODING_BASE_URL", "https://coding.dashscope.aliyuncs.com/v1")
    
    # 模型配置
    LLM_MODEL: str = os.getenv("LLM_MODEL", "qwen3-coder-plus")
    EMBEDDING_MODEL: str = os.getenv("EMBEDDING_MODEL", "text-embedding-v3")
    
    # 技能目录
    SKILLS_DIR: Path = Path(os.getenv("SKILLS_DIR", "skills"))
    
    # 历史记录目录
    HISTORY_DIR: Path = BASE_DIR / "data" / "history"
    
    def __post_init__(self):
        """初始化后检查"""
        if not self.DASHSCOPE_API_KEY:
            print("⚠️ 警告: DASHSCOPE_API_KEY 未设置，请检查 .env 文件")
        
        # 确保目录存在
        self.HISTORY_DIR.mkdir(parents=True, exist_ok=True)


settings = Settings()