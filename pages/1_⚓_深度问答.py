"""纳瓦尔式深度自我问答 — 认知报告生成器"""
import streamlit as st
from api_client import deep_question_session, generate_cognitive_report

st.set_page_config(page_title="深度问答", page_icon="⚓", layout="wide")

# ---- 样式 ----
st.markdown("""
<style>
    .stApp { background: #0d0d0d; color: #e0e0e0; }
    h1, h2, h3 { color: #e0e0e0 !important; }
    .stCaption, .stMarkdown, p, span, label { color: #e0e0e0 !important; }
    .stButton > button { background: transparent; border: 1px solid rgba(212,165,116,0.3);
        color: #d4a574 !important; border-radius: 10px; }
    .stButton > button:hover { background: rgba(212,165,116,0.1); border-color: #d4a574; }
    .stTextInput > div > div > input, .stTextArea > div > div > textarea {
        background: rgba(255,255,255,0.03) !important; border-color: rgba(255,255,255,0.08) !important;
        color: #e0e0e0 !important; border-radius: 10px !important; }
    #MainMenu, footer, header { visibility: hidden; }
    hr { border-color: rgba(255,255,255,0.06) !important; }
    .chat-msg { padding: 1rem 1.2rem; border-radius: 12px; margin-bottom: 0.6rem; line-height: 1.7; }
    .user-msg { background: rgba(255,255,255,0.04); border-left: 3px solid #6c7a89; }
    .ai-msg { background: rgba(255,255,255,0.02); border-left: 3px solid #d4a574; }
    .report-box { background: rgba(212,165,116,0.06); border: 1px solid rgba(212,165,116,0.2);
                  border-radius: 12px; padding: 2rem; margin-top: 1.5rem; }
</style>
""", unsafe_allow_html=True)

st.title("⚓ 深度问答")
st.caption("像纳瓦尔一样追问本质。不绕弯子，直指核心。")

if st.button("🏠 返回首页"):
    st.switch_page("🏠_知锚.py")

# ---- 会话状态 ----
if "qa_history" not in st.session_state:
    st.session_state.qa_history = []
if "qa_chat" not in st.session_state:
    st.session_state.qa_chat = []

# ---- 显示历史 ----
for msg in st.session_state.qa_chat:
    role, content = msg["role"], msg["content"]
    if role == "user":
        st.markdown(f'<div class="chat-msg user-msg">💬 {content}</div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="chat-msg ai-msg">⚓ {content}</div>', unsafe_allow_html=True)

# ---- 输入区 ----
col_input, col_btn = st.columns([5, 1])
with col_input:
    user_input = st.text_input(" ", placeholder="说出你正在思考的问题或困扰...", label_visibility="collapsed")
with col_btn:
    send_clicked = st.button("追问", use_container_width=True)

if send_clicked and user_input.strip():
    with st.spinner("思考中..."):
        reply = deep_question_session(user_input, st.session_state.qa_history)
    st.session_state.qa_history.append({"role": "user", "content": user_input})
    st.session_state.qa_history.append({"role": "assistant", "content": reply})
    st.session_state.qa_chat.append({"role": "user", "content": user_input})
    st.session_state.qa_chat.append({"role": "assistant", "content": reply})
    st.rerun()

# ---- 生成报告 ----
st.divider()
if len(st.session_state.qa_history) >= 4:
    if st.button("📋 生成认知报告", use_container_width=True):
        with st.spinner("生成认知报告中..."):
            report = generate_cognitive_report(st.session_state.qa_history)
        st.session_state.cognitive_report = report
        st.rerun()

if "cognitive_report" in st.session_state:
    st.markdown(f'<div class="report-box">{st.session_state.cognitive_report}</div>', unsafe_allow_html=True)

# ---- 重置 ----
if st.session_state.qa_history:
    if st.button("🔄 开始新对话", use_container_width=True):
        for key in ["qa_history", "qa_chat", "cognitive_report"]:
            st.session_state.pop(key, None)
        st.rerun()
