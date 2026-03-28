# Knowledge Skill Assistant

基于 LangChain + 千问的知识技能问答系统。

## 特性

- 🎯 **关键词匹配** - 自动根据问题加载相关技能
- 📚 **Markdown 存储** - 知识以 Markdown 文件形式存储
- 🤖 **千问 API** - 使用阿里云千问大模型
- 💻 **Web UI** - Streamlit 构建的友好界面
- 📝 **技能编辑器** - 在线编辑技能文件

## 快速开始

### 1. 安装依赖

```bash
cd knowledge-skill-assistant
pip install -r requirements.txt
```

### 2. 配置环境变量

```bash
cp .env.example .env
# 编辑 .env 文件，填入你的千问 API Key
```

### 3. 运行

**Web UI 模式:**

```bash
streamlit run web/app.py
```

**CLI 模式:**

```bash
python main.py
```

## 项目结构

```
knowledge-skill-assistant/
├── skills/           # 知识技能库（Markdown 文件）
│   ├── python/       # Python 相关知识
│   ├── api/          # API 相关知识
│   └── database/     # 数据库相关知识
├── src/              # 源码
│   ├── loader.py     # 技能加载器
│   ├── matcher.py    # 关键词匹配
│   ├── llm.py        # LLM 封装
│   └── chat.py       # 对话管理
├── web/              # Web UI
├── data/             # 数据存储
└── main.py           # 入口文件
```

## 添加新技能

在 `skills/` 目录下创建新的 Markdown 文件：

```markdown
---
name: 技能名称
description: 技能描述
keywords: [关键词1, 关键词2]
---

# 技能内容

这里写你的知识内容...
```

## 匹配规则

当用户问题包含以下内容时，会自动加载对应的技能：

- 文件名包含关键词
- 目录名包含关键词
- YAML 中定义的 keywords

## 技术栈

- Python 3.10+
- LangChain
- 千问 API (DashScope)
- Streamlit