from __future__ import annotations

from typing import Any

from app.graph.state import DietAgentState
from app.services.llm_client import build_response_prompt, chat_once


def _build_llm_payload(state: DietAgentState) -> dict[str, Any]:
    # 仅传核心字段，控制提示词长度。
    retrieved = state.get("retrieved_docs") or {}
    return {
        "intent": state.get("intent"),
        "constraints": state.get("constraints"),
        "nutrition_result": state.get("nutrition_result"),
        "risk_result": state.get("risk_result"),
        "meal_plan": state.get("meal_plan"),
        "retrieved_docs": {
            "ingredients": retrieved.get("ingredients", [])[:2],
            "recipes": retrieved.get("recipes", [])[:2],
            "rules": retrieved.get("rules", [])[:2],
        },
    }


def response_node(state: DietAgentState) -> DietAgentState:
    # 强制使用 LLM 生成最终回复，不再模板兜底。
    try:
        payload = _build_llm_payload(state)
        messages = build_response_prompt(payload)
        content = chat_once(messages)
        if not content:
            raise RuntimeError("LLM 返回空内容。")
        state["final_response"] = content
        return state
    except Exception as exc:
        # 记录错误并向上抛出，让 API 层返回失败原因。
        logs = state.get("trace_logs") or []
        logs.append({"node": "response_node", "error": str(exc)})
        state["trace_logs"] = logs
        raise RuntimeError(f"LLM 生成失败: {exc}") from exc

