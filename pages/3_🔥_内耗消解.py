"""内耗消解工具"""
import streamlit as st
from api_client import resolve_inner_conflict

st.set_page_config(page_title="内耗消解", page_icon="🔥", layout="wide")

st.markdown("""
<style>
    .stApp { background: #0d0d0d; color: #e0e0e0; }
    h1, h2, h3 { color: #e0e0e0 !important; }
    .stCaption, .stMarkdown, p, span, label { color: #e0e0e0 !important; }
    .stButton > button { background: transparent; border: 1px solid rgba(212,165,116,0.3);
        color: #d4a574 !important; border-radius: 10px; }
    .stButton > button:hover { background: rgba(212,165,116,0.1); border-color: #d4a574; }
    .stTextArea > div > div > textarea { background: rgba(255,255,255,0.03) !important;
        border-color: rgba(255,255,255,0.08) !important; color: #e0e0e0 !important; border-radius: 10px !important; }
    .stSelectbox > div > div > select { background: rgba(255,255,255,0.03) !important; color: #e0e0e0 !important; }
    #MainMenu, footer, header { visibility: hidden; }
    hr { border-color: rgba(255,255,255,0.06) !important; }
    .resolve-box { background:rgba(255,255,255,0.02); border:1px solid rgba(255,255,255,0.06);
                   border-radius:14px; padding:2rem; margin-top:1rem; line-height:1.8; }
</style>
""", unsafe_allow_html=True)

st.title("🔥 内耗消解")
st.caption("把内耗拆成「事实」和「想象」，看见即解脱。")

if st.button("🏠 返回首页"):
    st.switch_page("🏠_知锚.py")

# ---- 预设场景 ----
PRESETS = [
    ("📌 选择一个常见内耗场景", ""),
    ("工作选择：该留下还是离开？", "我现在的工作让我很纠结，想离开但怕后悔，留下又觉得在浪费生命，每天都在犹豫不决。"),
    ("人际关系：为什么总是我在付出？", "我觉得在关系中总是我在主动、我在付出，对方似乎不在意，但我又不敢说，怕说了就失去。"),
    ("自我怀疑：我不够好", "总觉得别人都比我厉害，我做什么都不够好，但又不想承认自己在嫉妒，很矛盾。"),
    ("拖延焦虑：知道该做但做不了", "我很清楚该做什么，但就是启动不了，然后一边拖延一边焦虑，陷入恶性循环。"),
    ("完美主义：不完美就不开始", "我想做很多事情，但总觉得准备不够，不够完美，结果什么都没开始。"),
]

preset_labels = [p[0] for p in PRESETS]
selected_preset = st.selectbox(" ", preset_labels, label_visibility="collapsed")

default_text = ""
for label, text in PRESETS:
    if label == selected_preset:
        default_text = text
        break

# ---- 输入区 ----
user_input = st.text_area(
    "描述你的内耗",
    value=default_text,
    placeholder="描述你正在纠结的事情，越具体越好...",
    height=160,
)

if st.button("⚡ 拆解内耗", use_container_width=True):
    if not user_input.strip():
        st.warning("请先描述你的内耗。")
    else:
        with st.spinner("拆解中..."):
            result = resolve_inner_conflict(user_input)
        st.session_state.resolve_result = result
        st.rerun()

# ---- 结果 ----
if "resolve_result" in st.session_state:
    st.markdown(f'<div class="resolve-box">{st.session_state.resolve_result}</div>', unsafe_allow_html=True)

# ---- 纳瓦尔内耗小贴士 ----
st.divider()
st.subheader("💡 内耗速查")
tips = [
    ("你在想象中受苦", "大部分内耗来自对未来的想象，而非当下的现实。回到此刻。"),
    ("放下控制欲", "你只能控制自己的行动，不能控制他人的反应或结果。"),
    ("做 vs 想", "行动治愈焦虑。想得太多是因为做得太少。"),
    ("接受不完美", "完成 > 完美。60%的行动胜过100%的犹豫。"),
    ("问自己：5年后这事还重要吗？", "如果不重要，现在就不值得内耗。如果重要，现在就该行动。"),
]

for title, desc in tips:
    st.markdown(f"""
    <div style='padding:0.8rem 0; border-bottom:1px solid rgba(255,255,255,0.05);'>
        <span style='color:#d4a574; font-weight:600;'>{title}</span><br>
        <span style='color:#888; font-size:0.9rem;'>{desc}</span>
    </div>
    """, unsafe_allow_html=True)
