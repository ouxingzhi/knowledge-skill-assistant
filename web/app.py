"""
Knowledge Skill Assistant - Streamlit Web UI
"""

import os
import sys
from pathlib import Path

# 添加项目根目录到 Python 路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

import streamlit as st
from dotenv import load_dotenv

from src import ChatManager, get_loader

# 加载环境变量
load_dotenv()

# 页面配置
st.set_page_config(
    page_title="Knowledge Skill Assistant",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 自定义样式
st.markdown("""
<style>
    .main-header {
        font-size: 2rem;
        font-weight: bold;
        margin-bottom: 1rem;
    }
    .skill-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin-bottom: 0.5rem;
    }
    .skill-name {
        font-weight: bold;
        color: #1f77b4;
    }
    .matched-keyword {
        background-color: #ff7f0e;
        color: white;
        padding: 0.2rem 0.5rem;
        border-radius: 0.3rem;
        font-size: 0.8rem;
        margin-right: 0.3rem;
    }
    .chat-message {
        padding: 1rem;
        border-radius: 0.5rem;
        margin-bottom: 0.5rem;
    }
    .user-message {
        background-color: #e3f2fd;
    }
    .assistant-message {
        background-color: #f5f5f5;
    }
</style>
""", unsafe_allow_html=True)


def init_session_state():
    """初始化 session state"""
    if "chat_manager" not in st.session_state:
        st.session_state.chat_manager = ChatManager()
    
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    if "current_skills" not in st.session_state:
        st.session_state.current_skills = []
    
    if "show_skill_editor" not in st.session_state:
        st.session_state.show_skill_editor = False


def render_sidebar():
    """渲染侧边栏"""
    with st.sidebar:
        st.markdown("### 📚 已加载技能")
        
        if st.session_state.current_skills:
            for skill in st.session_state.current_skills:
                with st.expander(f"📄 {skill['name']}", expanded=False):
                    st.markdown(f"**目录:** {skill['directory']}")
                    st.markdown(f"**匹配关键词:**")
                    for kw in skill['matched_keywords']:
                        st.markdown(f"- `{kw}`")
                    st.markdown(f"**得分:** {skill['score']:.2f}")
        else:
            st.info("提问后将自动匹配相关技能")
        
        st.divider()
        
        # 技能库统计
        st.markdown("### 📊 技能库")
        loader = get_loader()
        skills = loader.scan_skills()
        
        st.metric("总技能数", len(skills))
        
        directories = loader.list_directories()
        if directories:
            st.markdown("**技能目录:**")
            for d in directories:
                count = len(loader.get_skills_by_directory(d))
                st.markdown(f"- {d}: {count} 个")
        
        st.divider()
        
        # 操作按钮
        if st.button("🔄 重新加载技能", use_container_width=True):
            loader.reload()
            st.rerun()
        
        if st.button("🗑️ 清空对话", use_container_width=True):
            st.session_state.messages = []
            st.session_state.current_skills = []
            st.session_state.chat_manager.clear_history()
            st.rerun()


def render_chat():
    """渲染聊天区域"""
    # 显示历史消息
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            
            # 显示加载的技能（仅 assistant 消息）
            if msg["role"] == "assistant" and msg.get("loaded_skills"):
                with st.expander("📎 已加载技能", expanded=False):
                    for skill in msg["loaded_skills"]:
                        st.markdown(f"- **{skill['name']}** (匹配: {', '.join(skill['matched_keywords'])})")
    
    # 用户输入
    if prompt := st.chat_input("输入你的问题..."):
        # 显示用户消息
        with st.chat_message("user"):
            st.markdown(prompt)
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # 获取匹配的技能
        loaded_skills = st.session_state.chat_manager.get_loaded_skills(prompt)
        st.session_state.current_skills = loaded_skills
        
        # 调用 LLM
        with st.chat_message("assistant"):
            response_placeholder = st.empty()
            full_response = ""
            
            for chunk in st.session_state.chat_manager.ask(prompt, stream=True):
                full_response += chunk
                response_placeholder.markdown(full_response + "▌")
            
            response_placeholder.markdown(full_response)
            
            # 显示加载的技能
            if loaded_skills:
                with st.expander("📎 已加载技能", expanded=False):
                    for skill in loaded_skills:
                        st.markdown(f"- **{skill['name']}** (匹配: {', '.join(skill['matched_keywords'])})")
        
        # 保存消息
        st.session_state.messages.append({
            "role": "assistant",
            "content": full_response,
            "loaded_skills": loaded_skills
        })


def render_skill_editor():
    """渲染技能编辑器"""
    st.markdown("### ✏️ 技能编辑器")
    
    loader = get_loader()
    skills = loader.scan_skills()
    
    # 选择技能
    skill_options = {f"{s.name} ({s.directory})": s for s in skills}
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        selected = st.selectbox("选择技能", options=list(skill_options.keys()))
    
    with col2:
        if st.button("新建技能"):
            st.session_state.show_new_skill = True
    
    if selected:
        skill = skill_options[selected]
        
        # 编辑器
        new_content = st.text_area(
            "编辑内容",
            value=skill.content,
            height=400
        )
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("保存", type="primary"):
                try:
                    with open(skill.path, 'w', encoding='utf-8') as f:
                        f.write(new_content)
                    st.success("保存成功！")
                    loader.reload()
                except Exception as e:
                    st.error(f"保存失败: {e}")
        
        with col2:
            if st.button("删除", type="secondary"):
                try:
                    os.remove(skill.path)
                    st.success("删除成功！")
                    loader.reload()
                    st.rerun()
                except Exception as e:
                    st.error(f"删除失败: {e}")


def main():
    """主函数"""
    init_session_state()
    
    # 标题
    st.markdown('<p class="main-header">📚 Knowledge Skill Assistant</p>', unsafe_allow_html=True)
    st.markdown("基于技能的知识问答系统 | 自动匹配相关知识技能回答问题")
    
    # 标签页
    tab1, tab2 = st.tabs(["💬 对话", "✏️ 技能管理"])
    
    with tab1:
        render_sidebar()
        render_chat()
    
    with tab2:
        render_skill_editor()


if __name__ == "__main__":
    main()