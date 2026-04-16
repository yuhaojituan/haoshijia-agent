import re

from app.graph.state import DietAgentState


def extract_constraints_node(state: DietAgentState) -> DietAgentState:
    # 从用户输入和画像中提取轻量约束条件。
    text = state.get("user_input") or ""
    profile = state.get("profile") or {}

    # 解析可选热量目标，例如“500 kcal”。
    match = re.search(r"(\d{3,4})\s*(kcal|cal|卡|千卡)?", text.lower())
    calorie_target = int(match.group(1)) if match else None

    # 将过敏和忌口合并为统一的规避列表。
    avoid = []
    avoid.extend(profile.get("allergies", []))
    avoid.extend(profile.get("dislikes", []))

    state["constraints"] = {
        "calorie_target": calorie_target,
        "avoid": avoid,
        "people_count": 1,
    }
    return state


def extract_constraints(state: DietAgentState) -> DietAgentState:
    # 别名函数：兼容不同的工作流接线方式。
    return extract_constraints_node(state)
