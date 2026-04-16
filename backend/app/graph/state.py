from typing import Any, TypedDict


class DietAgentState(TypedDict, total=False):
    user_id: str
    session_id: str
    user_input: str
    intent: str
    profile: dict[str, Any]
    constraints: dict[str, Any]
    retrieved_docs: dict[str, list[dict[str, Any]]]
    nutrition_result: dict[str, Any]
    risk_result: dict[str, Any]
    meal_plan: dict[str, Any]
    final_response: str
    memory_updates: dict[str, Any]
    trace_logs: list[dict[str, Any]]
