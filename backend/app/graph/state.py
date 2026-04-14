from typing import TypedDict, List, Dict

class DietAgentState(TypedDict):
    user_id: str
    session_id: str
    user_input: str
    intent: str
    profile: Dict
    constraints: Dict
    retrieved_docs: List
    nutrition_result: Dict
    risk_result: Dict
    meal_plan: Dict
    final_response: str
    memory_updates: Dict
    trace_logs: List
