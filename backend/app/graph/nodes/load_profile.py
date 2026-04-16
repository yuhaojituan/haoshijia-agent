from app.graph.state import DietAgentState


def load_profile_node(state: DietAgentState) -> DietAgentState:
    # 从状态中读取用户画像；若缺失则填充安全默认值。
    profile = state.get("profile") or {}
    state["profile"] = {
        "goal": profile.get("goal", "balanced_diet"),
        "allergies": profile.get("allergies", []),
        "dislikes": profile.get("dislikes", []),
        "taste_preferences": profile.get("taste_preferences", []),
        "medical_conditions": profile.get("medical_conditions", []),
        "budget_level": profile.get("budget_level", "medium"),
    }
    return state


def load_profile(state: DietAgentState) -> DietAgentState:
    # 别名函数：兼容不同的工作流接线方式。
    return load_profile_node(state)
