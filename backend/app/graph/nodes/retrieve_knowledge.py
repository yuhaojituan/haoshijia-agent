from app.graph.state import DietAgentState
from app.services.retrieval_service import retrieve_knowledge


def retrieve_knowledge_node(state: DietAgentState) -> DietAgentState:
    # 执行 RAG 检索，并将标准化结果写回状态。
    user_input = (state.get("user_input") or "").strip()
    if not user_input:
        state["retrieved_docs"] = {"ingredients": [], "recipes": [], "rules": []}
        return state

    try:
        state["retrieved_docs"] = retrieve_knowledge(user_input, top_k=3)
    except Exception as exc:
        # 检索失败时不中断整条链路，记录错误用于排查。
        state["retrieved_docs"] = {"ingredients": [], "recipes": [], "rules": []}
        logs = state.get("trace_logs") or []
        logs.append({"node": "retrieve_knowledge", "error": str(exc)})
        state["trace_logs"] = logs
    return state


def retrieve_knowledge_step(state: DietAgentState) -> DietAgentState:
    # 别名函数：兼容不同的工作流接线方式。
    return retrieve_knowledge_node(state)
