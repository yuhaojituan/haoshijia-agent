from app.graph.state import DietAgentState


def memory_update_node(state: DietAgentState) -> DietAgentState:
    # 写入最小化短期记忆，供后续轮次使用。
    state["memory_updates"] = {
        "last_intent": state.get("intent"),
        "last_query": state.get("user_input"),
    }
    return state


def memory_update(state: DietAgentState) -> DietAgentState:
    # 别名函数：兼容不同的工作流接线方式。
    return memory_update_node(state)
