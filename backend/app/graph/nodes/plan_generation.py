from app.graph.state import DietAgentState


def plan_generation_node(state: DietAgentState) -> DietAgentState:
    # 基于检索到的菜谱候选构建简版餐单。
    recipes = (state.get("retrieved_docs") or {}).get("recipes", [])

    primary = recipes[0] if recipes else None
    alternatives = recipes[1:3] if len(recipes) > 1 else []

    state["meal_plan"] = {
        "primary": primary,
        "alternatives": alternatives,
    }
    return state


def plan_generation(state: DietAgentState) -> DietAgentState:
    # 别名函数：兼容不同的工作流接线方式。
    return plan_generation_node(state)
