"""知锚 — 纳瓦尔式认知工具"""
import os
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

# 确保 .env 从项目根目录加载
load_dotenv(Path(__file__).resolve().parent / ".env")

st.set_page_config(
    page_title="知锚",
    page_icon="⚓",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ---- 全局样式 ----
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Noto+Serif+SC:wght@400;600&display=swap');

    :root {
        --bg: #0d0d0d;
        --text: #e0e0e0;
        --accent: #d4a574;
        --muted: #6c7a89;
        --card-bg: rgba(255,255,255,0.03);
    }

    .stApp {
        background: var(--bg);
        color: var(--text);
    }

    h1, h2, h3 {
        font-family: 'Noto Serif SC', serif;
        color: var(--text) !important;
        font-weight: 600 !important;
    }

    .stCaption, .stMarkdown, p, span, label {
        color: var(--text) !important;
    }

    .stButton > button {
        background: transparent;
        border: 1px solid rgba(212,165,116,0.3);
        color: var(--accent) !important;
        border-radius: 10px;
        transition: all 0.3s;
    }
    .stButton > button:hover {
        background: rgba(212,165,116,0.1);
        border-color: var(--accent);
    }

    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea {
        background: rgba(255,255,255,0.03) !important;
        border-color: rgba(255,255,255,0.08) !important;
        color: var(--text) !important;
        border-radius: 10px !important;
    }

    .stSelectbox > div > div > select {
        background: rgba(255,255,255,0.03) !important;
        color: var(--text) !important;
    }

    .stSidebar {
        background: #111 !important;
    }

    hr {
        border-color: rgba(255,255,255,0.06) !important;
    }

    /* Hide Streamlit branding */
    #MainMenu, footer, header { visibility: hidden; }
</style>

<script>
// 禁用 Streamlit 内置快捷键（C 键触发清缓存弹窗），避免与 Cmd+C 复制冲突
document.addEventListener('keydown', function(e) {
    if (e.key === 'c' && !e.ctrlKey && !e.metaKey && !e.altKey) {
        const tag = document.activeElement?.tagName?.toLowerCase();
        if (tag !== 'input' && tag !== 'textarea') {
            e.preventDefault();
        }
    }
});
</script>

<style>
    /* 导航卡片样式 */
    .nav-card {
        background: rgba(255,255,255,0.03);
        border: 1px solid rgba(255,255,255,0.08);
        border-radius: 16px;
        padding: 2rem 1.5rem;
        text-align: center;
        min-height: 200px;
        display: flex;
        flex-direction: column;
        justify-content: center;
        cursor: pointer;
        transition: all 0.3s;
    }
    .nav-card:hover {
        border-color: rgba(212,165,116,0.3);
        background: rgba(255,255,255,0.05);
    }
</style>
""", unsafe_allow_html=True)


# ---- 首页内容 ----
st.markdown("""
<div style='text-align:center; padding:4rem 0 2rem 0;'>
    <div style='font-size:3.5rem; margin-bottom:0.5rem;'>⚓</div>
    <h1 style='font-size:2.4rem; font-weight:600; margin-bottom:0.3rem;'>知 锚</h1>
    <p style='color:#6c7a89; font-size:1.1rem; letter-spacing:0.15em;'>
        以纳瓦尔之心，锚定认知
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# ---- 功能导航 ----
st.markdown("""
<div style='text-align:center; padding:1rem 0;'>
    <p style='color:#888; font-size:0.95rem;'>选择工具，开始探索</p>
</div>
""", unsafe_allow_html=True)

nav_items = [
    ("⚓", "深度问答", "纳瓦尔式追问，剥开表象，抵达本质，生成认知报告", "pages/1_⚓_深度问答.py"),
    ("🧠", "心智模型", "8 个核心思维工具，从杠杆思维到内心平静", "pages/2_🧠_心智模型.py"),
    ("🔥", "内耗消解", "拆解「事实」与「想象」，看见即解脱", "pages/3_🔥_内耗消解.py"),
    ("📝", "反思日记", "每日一记，AI 反馈，看见思维的轨迹", "pages/4_📝_反思日记.py"),
]

cols = st.columns(4)
for i, (icon, title, desc, page_path) in enumerate(nav_items):
    with cols[i]:
        st.markdown(f"""
        <div class='nav-card'>
            <div style='font-size:2rem; margin-bottom:0.8rem;'>{icon}</div>
            <div style='font-size:1.1rem; font-weight:600; margin-bottom:0.5rem; color:#e0e0e0;'>{title}</div>
            <div style='font-size:0.85rem; color:#888; line-height:1.6;'>{desc}</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button(f"进入 {title}", key=f"nav_{i}", use_container_width=True):
            st.switch_page(page_path)

# ---- API Key 检查 ----
st.markdown("---")
api_key = os.getenv("DEEPSEEK_API_KEY", "")
if not api_key:
    st.warning("⚠️ 未检测到 DEEPSEEK_API_KEY，请创建 `.env` 文件并设置 API Key。")
    with st.expander("如何配置"):
        st.markdown("""
        1. 复制 `.env.example` 为 `.env`
        2. 在 `.env` 中填入你的 DeepSeek API Key：
        ```
        DEEPSEEK_API_KEY=sk-your-key-here
        ```
        3. 重启应用
        """)
else:
    st.markdown("<p style='color:#6c7a89; font-size:0.85rem; text-align:center;'>✓ API 已连接</p>", unsafe_allow_html=True)

# ---- 底部引言 ----
st.markdown("""
<div style='text-align:center; padding:3rem 0 1rem 0;'>
    <p style='color:#6c7a89; font-size:0.9rem; font-style:italic;'>
        "追求财富，而非金钱或地位。追求健康，而非疾病。追求自由，而非他人认可。"
    </p>
    <p style='color:#555; font-size:0.8rem;'>— Naval Ravikant</p>
</div>
""", unsafe_allow_html=True)
