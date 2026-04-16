from typing import Any

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.graph.state import DietAgentState
from app.graph.workflow import run_workflow

router = APIRouter(prefix="/api", tags=["chat"])


class ChatRequest(BaseModel):
    user_id: str = Field(..., description="用户 ID")
    session_id: str = Field(..., description="会话 ID")
    message: str = Field(..., min_length=1, description="用户输入")


class ChatResponse(BaseModel):
    intent: str | None = None
    meal_plan: dict[str, Any] | None = None
    risk_result: dict[str, Any] | None = None
    nutrition_result: dict[str, Any] | None = None
    final_response: str | None = None
    retrieved_docs: dict[str, list[dict[str, Any]]] | None = None
    memory_updates: dict[str, Any] | None = None
    trace_logs: list[dict[str, Any]] | None = None


@router.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest) -> ChatResponse:
    # 构造工作流初始状态。
    initial_state: DietAgentState = {
        "user_id": req.user_id,
        "session_id": req.session_id,
        "user_input": req.message,
    }

    try:
        # 通过统一入口执行完整 Agent 工作流。
        result = run_workflow(initial_state)
    except Exception as exc:
        # 不做模板兜底，直接返回失败原因。
        raise HTTPException(
            status_code=500,
            detail={
                "error": "chat workflow failed",
                "reason": str(exc),
            },
        ) from exc

    return ChatResponse(
        intent=result.get("intent"),
        meal_plan=result.get("meal_plan"),
        risk_result=result.get("risk_result"),
        nutrition_result=result.get("nutrition_result"),
        final_response=result.get("final_response"),
        retrieved_docs=result.get("retrieved_docs"),
        memory_updates=result.get("memory_updates"),
        trace_logs=result.get("trace_logs"),
    )

