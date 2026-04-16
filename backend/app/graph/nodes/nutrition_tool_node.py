from app.graph.state import DietAgentState


def nutrition_tool_node(state: DietAgentState) -> DietAgentState:
    # MVP 营养估算占位实现，后续替换为真实工具计算。
    docs = state.get("retrieved_docs") or {}
    recipes = docs.get("recipes", [])
    constraints = state.get("constraints") or {}

    estimated_calories = 550 if recipes else None
    calorie_target = constraints.get("calorie_target")

    status = "unknown"
    if estimated_calories is not None and calorie_target:
        status = "within_target" if estimated_calories <= calorie_target else "above_target"

    state["nutrition_result"] = {
        "estimated_calories": estimated_calories,
        "calorie_target": calorie_target,
        "status": status,
        "note": "MVP 占位逻辑，后续替换为真实营养计算。",
    }
    return state
