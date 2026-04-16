from app.graph.state import DietAgentState


def route_intent_node(state: DietAgentState) -> DietAgentState:
    # 识别用户输入的意图，供后续节点分流使用。
    text = (state.get("user_input") or "").lower()

    if any(k in text for k in ["一周", "7天", "weekly", "week"]):
        state["intent"] = "weekly_plan"
    elif any(k in text for k in ["风险", "过敏", "禁忌", "risk"]):
        state["intent"] = "risk_consult"
    elif any(k in text for k in ["热量", "卡路里", "calorie", "kcal"]):
        state["intent"] = "calorie_estimation"
    else:
        state["intent"] = "meal_recommendation"
    return state


def route_intent(state: DietAgentState) -> DietAgentState:
    # 别名函数：兼容不同的工作流接线方式。
    return route_intent_node(state)
