from app.graph.state import DietAgentState


def risk_check_node(state: DietAgentState) -> DietAgentState:
    # MVP 规则化风险扫描。
    text = (state.get("user_input") or "").lower()
    rules = (state.get("retrieved_docs") or {}).get("rules", [])
    constraints = state.get("constraints") or {}

    warnings: list[str] = []
    risk_level = "low"

    # 若检测到宠物语境且命中规则，提升风险等级。
    if "宠物" in text and rules:
        warnings.append("检测到宠物相关请求，已应用禁忌规则。")
        risk_level = "medium"

    # 应用画像/约束中提取出的规避列表。
    avoid_list = constraints.get("avoid", [])
    if avoid_list:
        warnings.append(f"已应用规避列表: {', '.join(str(x) for x in avoid_list)}")
        if risk_level == "low":
            risk_level = "medium"

    state["risk_result"] = {
        "risk_level": risk_level,
        "warnings": warnings,
    }
    return state
