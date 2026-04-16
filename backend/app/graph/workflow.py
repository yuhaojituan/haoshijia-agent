from __future__ import annotations

from typing import Callable

from app.graph.nodes.extract_constraints import extract_constraints_node
from app.graph.nodes.load_profile import load_profile_node
from app.graph.nodes.memory_update import memory_update_node
from app.graph.nodes.nutrition_tool_node import nutrition_tool_node
from app.graph.nodes.plan_generation import plan_generation_node
from app.graph.nodes.response_node import response_node
from app.graph.nodes.retrieve_knowledge import retrieve_knowledge_node
from app.graph.nodes.risk_check_node import risk_check_node
from app.graph.nodes.route_intent import route_intent_node
from app.graph.state import DietAgentState

from langgraph.graph import END, StateGraph  # type: ignore

_compiled_app = None
# --- 条件路由逻辑 1：意图分发 ---
def route_after_intent(state: DietAgentState):
    """根据识别出的意图，决定下一步去哪"""
    intent = state.get("intent", "meal_recommendation")
    
    if intent == "calorie_evaluation":  
        # 简单热量查询，直接去调用算热量工具，跳过画像加载和检索
        return "nutrition_tool_node"
    elif intent == "risk_consultation": 
        # 纯风险咨询（比如“狗能吃葡萄吗”），直接去查风险规则
        return "risk_check_node"
    else:
        # 正常的做饭/饮食计划需求，走完整的主干链路
        return "load_profile"

# --- 条件路由逻辑 2：风控熔断 ---
def route_after_risk_check(state: DietAgentState):
    """根据风险校验结果，决定是继续生成菜谱，还是直接警告用户"""
    risk_result = state.get("risk_result", {})
    
    # 假设你的风险校验节点会输出 has_risk 和 severity 字段
    is_high_risk = risk_result.get("has_risk", False) and risk_result.get("severity") in ["致命", "高风险致敏"]
    
    if is_high_risk:
        # 触发红线！直接跳过 plan_generation，去 response_node 组织警告回复
        return "response_node"
    else:
        # 风险校验通过，或者只是轻微提示，正常去生成食谱
        return "plan_generation"
def build_workflow():
    """
    构建好食家 V1.0 多智能体工作流 (带条件路由版)
    """
    graph = StateGraph(DietAgentState)
    
    # 1. 注册所有节点 (保持不变)
    graph.add_node("route_intent", route_intent_node)
    graph.add_node("load_profile", load_profile_node)
    graph.add_node("extract_constraints", extract_constraints_node)
    graph.add_node("retrieve_knowledge", retrieve_knowledge_node)
    graph.add_node("nutrition_tool_node", nutrition_tool_node)
    graph.add_node("risk_check_node", risk_check_node)
    graph.add_node("plan_generation", plan_generation_node)
    graph.add_node("response_node", response_node)
    graph.add_node("memory_update", memory_update_node)

    # 2. 设置入口
    graph.set_entry_point("route_intent")

    # 3. 编排边 (Edges) - 注意这里的魔法
    
    # 【改造1】用条件边替代原来的单线流程
    graph.add_conditional_edges(
        "route_intent",
        route_after_intent,
        {
            "nutrition_tool_node": "nutrition_tool_node",
            "risk_check_node": "risk_check_node",
            "load_profile": "load_profile"
        }
    )

    # 主干链路
    graph.add_edge("load_profile", "extract_constraints")
    graph.add_edge("extract_constraints", "retrieve_knowledge")
    
    # 不管是主链路过来的，还是单独查热量的，算完后都过一下风控
    graph.add_edge("retrieve_knowledge", "nutrition_tool_node")
    graph.add_edge("nutrition_tool_node", "risk_check_node")

    # 【改造2】在风险校验后加入风控熔断边
    graph.add_conditional_edges(
        "risk_check_node",
        route_after_risk_check,
        {
            "response_node": "response_node",   # 熔断路线
            "plan_generation": "plan_generation" # 正常路线
        }
    )

    graph.add_edge("plan_generation", "response_node")
    graph.add_edge("response_node", "memory_update")
    graph.add_edge("memory_update", END)

    return graph.compile()


def get_workflow():
    """懒加载并缓存工作流实例。"""
    global _compiled_app
    if _compiled_app is None:
        _compiled_app = build_workflow()
    return _compiled_app


def run_workflow(initial_state: DietAgentState) -> DietAgentState:
    """
    统一工作流调用入口。
使用 LangGraph 应用 invoke；
    """
    app = get_workflow()
    return app.invoke(initial_state)

