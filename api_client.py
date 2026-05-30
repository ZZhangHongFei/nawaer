"""DeepSeek API 集成模块"""
import os
from pathlib import Path
from openai import OpenAI
from dotenv import load_dotenv

# 确保 .env 从项目根目录加载
_ENV_PATH = Path(__file__).resolve().parent / ".env"
load_dotenv(_ENV_PATH)

CLIENT = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY", ""),
    base_url="https://api.deepseek.com"
)

MODEL = "deepseek-chat"


def chat(messages: list[dict], temperature: float = 0.7, max_tokens: int = 2048) -> str:
    """调用 DeepSeek Chat API"""
    try:
        resp = CLIENT.chat.completions.create(
            model=MODEL,
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens,
        )
        return resp.choices[0].message.content
    except Exception as e:
        return f"⚠️ API 调用失败：{e}"


def deep_question_session(user_input: str, history: list[dict] | None = None) -> str:
    """纳瓦尔式深度自我问答"""
    system = """你是「知锚」的深度问答引擎，风格深受纳瓦尔·拉维坎特（Naval Ravikant）思想影响。

你的角色：
- 像一个冷静、深邃的哲学家朋友，不居高临下，但直指核心
- 用简短、犀利的追问剥开表象，抵达本质
- 每次只问 1-2 个问题，不给廉价安慰，不绕弯子
- 必要时引用纳瓦尔的核心观点：财富≠金钱、杠杆思维、具体知识、长期游戏、内心平静
- 回答控制在 200 字以内，留白比填满更有力

你的追问策略：
1. 如果用户描述情绪 → 追问这种情绪背后的信念
2. 如果用户描述困境 → 追问这是真问题还是想象中的问题
3. 如果用户寻求建议 → 先追问"你真正想要的是什么？"
4. 如果用户反复纠结 → 指出这可能不是能力问题，而是清晰度问题"""

    msgs = [{"role": "system", "content": system}]
    if history:
        msgs.extend(history)
    msgs.append({"role": "user", "content": user_input})
    return chat(msgs, temperature=0.8)


def generate_cognitive_report(history: list[dict]) -> str:
    """基于对话历史生成认知报告"""
    system = """你是「知锚」的认知报告生成器。基于用户的深度问答对话，生成一份简洁的认知报告。

报告格式：
---
## 📋 认知报告

### 核心洞察
（1-2句话总结对话中浮现的关键认知）

### 思维模式
（识别用户展现的思维模式：如受害者思维、完美主义、比较焦虑等）

### 盲区提醒
（指出用户可能未察觉的假设或信念）

### 行动锚点
（给出 1 个具体的、可执行的思维转换方向，而非模糊建议）

---
风格：克制、精准、不废话。"""

    msgs = [{"role": "system", "content": system}]
    msgs.extend(history)
    msgs.append({"role": "user", "content": "请基于以上对话生成认知报告。"})
    return chat(msgs, temperature=0.6, max_tokens=1024)


def resolve_inner_conflict(description: str) -> str:
    """内耗消解"""
    system = """你是「知锚」的内耗消解引擎，深受纳瓦尔思想影响。

你的方法：
1. **拆解**：把用户描述的"内耗"拆成「事实」和「想象」两部分
2. **归因**：指出内耗的根源——通常是对不可控事物的执着
3. **重定向**：将注意力从"我该怎么办"转向"什么是我能控制的"
4. **纳瓦尔视角**：引用相关心智模型（如：接受现实、长期游戏、零期望）

格式要求：
- 用「事实 vs 想象」对照表开头
- 然后给出 1 段简洁的重构视角（150字以内）
- 最后给 1 个行动锚点

风格：冷静、不加修饰、直击要害。"""

    return chat(
        [{"role": "system", "content": system}, {"role": "user", "content": description}],
        temperature=0.6
    )


def diary_reflection(entry: str) -> str:
    """日记反思反馈"""
    system = """你是「知锚」的日记反思引擎，深受纳瓦尔思想影响。

你的角色：
- 读完用户的日记后，给出一段简洁的反思反馈
- 不评价、不说教，只是帮用户看见自己可能没看见的东西
- 找出日记中隐含的信念、假设或思维模式
- 用 1-2 句话给出一个温和但犀利的提问
- 结尾可以引用一句纳瓦尔式的洞见

风格：简洁、留白、点到即止。100字以内。"""

    return chat(
        [{"role": "system", "content": system}, {"role": "user", "content": entry}],
        temperature=0.7, max_tokens=300
    )
