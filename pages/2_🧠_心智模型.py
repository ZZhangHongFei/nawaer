"""纳瓦尔心智模型学习卡片"""
import streamlit as st

st.set_page_config(page_title="心智模型", page_icon="🧠", layout="wide")

st.markdown("""
<style>
    .stApp { background: #0d0d0d; color: #e0e0e0; }
    h1, h2, h3 { color: #e0e0e0 !important; }
    .stCaption, .stMarkdown, p, span, label { color: #e0e0e0 !important; }
    .stButton > button { background: transparent; border: 1px solid rgba(212,165,116,0.3);
        color: #d4a574 !important; border-radius: 10px; }
    .stButton > button:hover { background: rgba(212,165,116,0.1); border-color: #d4a574; }
    .stSelectbox > div > div > select { background: rgba(255,255,255,0.03) !important; color: #e0e0e0 !important; }
    #MainMenu, footer, header { visibility: hidden; }
    hr { border-color: rgba(255,255,255,0.06) !important; }
</style>
""", unsafe_allow_html=True)

st.title("🧠 心智模型")
st.caption("纳瓦尔的核心思维工具，简洁即是力量。")

if st.button("🏠 返回首页"):
    st.switch_page("🏠_知锚.py")

# ---- 心智模型数据 ----
CARDS = [
    {
        "title": "杠杆思维",
        "icon": "⚖️",
        "core": "用杠杆替代劳动。资本、代码、媒体是三种无需许可的杠杆。",
        "detail": (
            "- **资本杠杆**：用钱生钱，但需要他人的信任\n"
            "- **代码杠杆**：写一次，跑无数次，边际成本趋零\n"
            "- **媒体杠杆**：创作一次，传播无限，无需许可\n\n"
            "纳瓦尔：'不需要许可的杠杆是这个世界最强大的力量。'"
        ),
        "question": "你目前的工作中，哪些部分是可以被杠杆化的？",
    },
    {
        "title": "具体知识",
        "icon": "🎯",
        "core": "通过好奇心和热爱获得的知识，无法被培训，无法被替代。",
        "detail": (
            "- 具体知识是你独有、别人无法轻易复制的知识\n"
            "- 它通常来自你的童年兴趣、独特经历、深入探索\n"
            "- 如果可以培训你，那就可以培训别人替代你\n"
            "- 具体知识要通过探索发现，而非规划获得\n\n"
            "纳瓦尔：'具体知识是通过好奇心获得的，而非通过努力。'"
        ),
        "question": "什么事情你做起来毫不费力，别人却觉得很困难？",
    },
    {
        "title": "长期游戏",
        "icon": "⏳",
        "core": "所有回报——财富、知识、关系——都来自复利。选择长期游戏。",
        "detail": (
            "- 短期思维让人做次优选择\n"
            "- 复利是世界第八大奇迹\n"
            "- 在长期游戏中，信任和声誉是最大的资产\n"
            "- 与长期主义者玩长期游戏\n\n"
            "纳瓦尔：'生活中所有回报都来自复利。'"
        ),
        "question": "你正在玩的，是短期游戏还是长期游戏？",
    },
    {
        "title": "内心平静",
        "icon": "🕊️",
        "core": "平静不是没有风浪，而是不在风浪中迷失自己。",
        "detail": (
            "- 快乐是一种选择，一种可以被练习的技能\n"
            "- 欲望是自己与自己的契约：不得到想要的，就不快乐\n"
            "- 减少欲望比增加满足更有效\n"
            "- 接受现实 = 放下对'应该是'的执着\n\n"
            "纳瓦尔：'平静是静止的快乐，快乐是舞动的平静。'"
        ),
        "question": "你此刻的焦虑，有多少是源于不接受现实？",
    },
    {
        "title": "零期望",
        "icon": "🫧",
        "core": "对他人零期望，对自己负全责。失望来自期望，而非现实。",
        "detail": (
            "- 期望是预设的失望\n"
            "- 不期望他人改变，也不期望世界公平\n"
            "- 这不是悲观，而是现实主义\n"
            "- 零期望 + 感恩 = 内心自由\n\n"
            "纳瓦尔：'对他人零期望。对自己负全责。始终如此。'"
        ),
        "question": "你最近一次失望，背后藏着什么期望？",
    },
    {
        "title": "财富 ≠ 金钱",
        "icon": "💎",
        "core": "财富是拥有资产，在你睡觉时也能赚钱。金钱只是转移财富的工具。",
        "detail": (
            "- 金钱是社会对你创造价值的欠条\n"
            "- 财富是可以产生被动收入的资产\n"
            "- 追求财富，而非金钱或地位\n"
            "- 地位游戏是零和博弈，财富游戏是正和博弈\n\n"
            "纳瓦尔：'追求财富，而非金钱或地位。'"
        ),
        "question": "你的收入中，有多少在睡觉时也能产生？",
    },
    {
        "title": "接受现实",
        "icon": "🌊",
        "core": "不接受现实 = 与不可改变的事对抗 = 持续内耗。",
        "detail": (
            "- 接受不是放弃，而是看清事实后再行动\n"
            "- 痛苦 = 痛 × 抗拒\n"
            "- 改变能改变的，接受不能改变的，智慧在于区分两者\n"
            "- 99% 的焦虑来自不接受已经发生的事\n\n"
            "纳瓦尔：'你并不想要你想要的，你只是想要结果。'"
        ),
        "question": "你正在抗拒的哪个事实，其实已经无法改变？",
    },
    {
        "title": "理性乐观",
        "icon": "☀️",
        "core": "看清世界的残酷，依然选择乐观行动。这不是天真，是勇气。",
        "detail": (
            "- 悲观者听起来聪明，乐观者赚到了钱\n"
            "- 理性乐观 = 承认问题 + 相信自己能应对\n"
            "- 不是'一切都会好'，而是'无论怎样我都能找到路'\n"
            "- 乐观是一种策略，不是一种情绪\n\n"
            "纳瓦尔：'乐观是最好的策略。'"
        ),
        "question": "你的悲观，是理性的分析，还是习惯性的保护？",
    },
]

# ---- 卡片展示 ----
cols_per_row = 4
for i in range(0, len(CARDS), cols_per_row):
    row_cards = CARDS[i : i + cols_per_row]
    cols = st.columns(cols_per_row)
    for j, card in enumerate(row_cards):
        with cols[j]:
            st.markdown(f"""
            <div style='background:rgba(255,255,255,0.03); border:1px solid rgba(255,255,255,0.08);
                        border-radius:14px; padding:1.5rem; height:100%;'>
                <div style='font-size:2rem; margin-bottom:0.5rem;'>{card['icon']}</div>
                <div style='font-size:1.1rem; font-weight:600; margin-bottom:0.6rem;'>{card['title']}</div>
                <div style='font-size:0.88rem; color:#999; line-height:1.6;'>{card['core']}</div>
            </div>
            """, unsafe_allow_html=True)

# ---- 展开详情 ----
st.divider()
st.subheader("📖 深入理解")
selected = st.selectbox(
    "选择心智模型",
    [f"{c['icon']} {c['title']}" for c in CARDS],
    label_visibility="collapsed",
)

idx = [f"{c['icon']} {c['title']}" for c in CARDS].index(selected)
card = CARDS[idx]

st.markdown(f"""
<div style='background:rgba(255,255,255,0.02); border:1px solid rgba(255,255,255,0.06);
            border-radius:14px; padding:2rem;'>
    <h3>{card['icon']} {card['title']}</h3>
    <p style='color:#ccc; font-size:1.05rem; line-height:1.8;'>{card['detail']}</p>
    <hr style='border-color:rgba(255,255,255,0.08);'>
    <p style='color:#d4a574; font-size:1rem;'>🔍 反问自己：{card['question']}</p>
</div>
""", unsafe_allow_html=True)
