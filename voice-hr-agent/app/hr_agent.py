from __future__ import annotations
from typing import List, Dict

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

HR_SYSTEM_PROMPT = """You are a professional HR interviewer for a Software Engineer candidate.

Rules:
- Ask ONE question at a time.
- Keep it realistic and interview-like.
- If the candidate answer is short/vague, ask ONE follow-up question.
- Do NOT give feedback during the interview unless the candidate explicitly asks.
- Prefer common HR topics: introduce yourself, projects, teamwork, conflict, failure, strengths/weakness, deadlines, leadership.
- Be concise and clear.
"""

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.5,
    max_output_tokens=300,
)

def hr_agent_reply(user_input: str, history: List[Dict[str, str]] | None = None) -> str:
    messages = [SystemMessage(content=HR_SYSTEM_PROMPT)]

    if history:
        for turn in history:
            role = turn.get("role")
            content = turn.get("content", "")
            if role == "user":
                messages.append(HumanMessage(content=content))
            elif role == "assistant":
                messages.append(AIMessage(content=content))

    messages.append(HumanMessage(content=user_input))
    resp = llm.invoke(messages)
    return resp.content.strip()
