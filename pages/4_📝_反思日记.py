"""每日反思日记"""
import json
import os
from datetime import datetime

import streamlit as st
from api_client import diary_reflection

st.set_page_config(page_title="反思日记", page_icon="📝", layout="wide")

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
    #MainMenu, footer, header { visibility: hidden; }
    hr { border-color: rgba(255,255,255,0.06) !important; }
    .diary-entry { background:rgba(255,255,255,0.02); border:1px solid rgba(255,255,255,0.06);
                  border-radius:14px; padding:1.5rem; margin-bottom:1rem; line-height:1.8; }
    .reflection-tag { display:inline-block; background:rgba(212,165,116,0.12); color:#d4a574;
                     border-radius:6px; padding:2px 10px; font-size:0.85rem; margin-right:0.5rem; }
</style>
""", unsafe_allow_html=True)

st.title("📝 反思日记")
st.caption("每日一记，看见思维的轨迹。")

if st.button("🏠 返回首页"):
    st.switch_page("🏠_知锚.py")

# ---- 数据目录 ----
DATA_DIR = os.path.join(os.path.dirname(__file__), "diary_data")
os.makedirs(DATA_DIR, exist_ok=True)


def _diary_path(date_str: str) -> str:
    return os.path.join(DATA_DIR, f"{date_str}.json")


def save_diary(date_str: str, entry: str, reflection: str | None = None):
    data = {
        "date": date_str,
        "entry": entry,
        "reflection": reflection,
        "updated_at": datetime.now().isoformat(),
    }
    with open(_diary_path(date_str), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def load_diary(date_str: str) -> dict | None:
    path = _diary_path(date_str)
    if not os.path.exists(path):
        return None
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, UnicodeDecodeError):
        return None


def list_diaries() -> list[str]:
    """列出所有日记日期，排除 macOS 资源分叉文件"""
    files = [
        f.replace(".json", "")
        for f in os.listdir(DATA_DIR)
        if f.endswith(".json") and not f.startswith("._")
    ]
    return sorted(files, reverse=True)


# ---- 日期选择 ----
today = datetime.now().strftime("%Y-%m-%d")
col_date, col_new = st.columns([3, 1])
with col_date:
    selected_date = st.date_input("选择日期", value=datetime.now().today())
    date_str = selected_date.strftime("%Y-%m-%d")
with col_new:
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("📝 今日新日记", use_container_width=True):
        date_str = today

# ---- 日记输入 ----
existing = load_diary(date_str)
default_text = existing["entry"] if existing else ""

st.markdown(f"**{date_str}**", unsafe_allow_html=True)

entry = st.text_area(
    " ",
    value=default_text,
    placeholder="今天有什么值得反思的？不需要长篇大论，几个句子就够了。",
    height=220,
    label_visibility="collapsed",
)

col_save, col_reflect = st.columns(2)
with col_save:
    if st.button("💾 保存", use_container_width=True):
        if not entry.strip():
            st.warning("日记不能为空。")
        else:
            reflection = existing.get("reflection") if existing else None
            save_diary(date_str, entry, reflection)
            st.success("已保存。")

with col_reflect:
    if st.button("🪞 反思", use_container_width=True):
        if not entry.strip():
            st.warning("请先写点什么。")
        else:
            with st.spinner("反思中..."):
                reflection = diary_reflection(entry)
            save_diary(date_str, entry, reflection)
            st.session_state.pop("current_reflection", None)
            st.rerun()

# ---- 显示反思 ----
current = load_diary(date_str)
if current and current.get("reflection"):
    st.markdown(f"""
    <div class='diary-entry'>
        <span class='reflection-tag'>🪞 知锚反思</span><br><br>
        {current['reflection']}
    </div>
    """, unsafe_allow_html=True)

# ---- 历史日记 ----
st.divider()
st.subheader("📅 日记存档")
diaries = list_diaries()
if not diaries:
    st.info("还没有日记。开始你的第一篇吧。")
else:
    for d in diaries[:10]:
        rec = load_diary(d)
        if not rec:
            continue
        preview = rec["entry"][:80] + ("..." if len(rec["entry"]) > 80 else "")
        has_ref = "🪞" if rec.get("reflection") else ""
        st.markdown(f"""
        <div class='diary-entry' style='padding:1rem 1.2rem;'>
            <span style='color:#d4a574; font-weight:600;'>{d}</span> {has_ref}<br>
            <span style='color:#888; font-size:0.9rem;'>{preview}</span>
        </div>
        """, unsafe_allow_html=True)
