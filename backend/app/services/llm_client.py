from __future__ import annotations

from typing import Any

from openai import OpenAI

from app.config import settings


def _build_client() -> OpenAI:
    # 使用 OpenAI 兼容接口连接中转站。
    return OpenAI(api_key=settings.llm_api_key, base_url=settings.llm_base_url)


def chat_once(messages: list[dict[str, str]], temperature: float = 0.3) -> str:
    """
    调用一次聊天补全并返回文本内容。

    说明：
    - 这里不做业务逻辑，只负责请求模型；
    - 业务层负责异常兜底和结果格式化。
    """
    if not settings.llm_api_key:
        raise ValueError("LLM_API_KEY 未配置，无法调用模型。")

    client = _build_client()
    resp = client.chat.completions.create(
        model=settings.llm_model,
        messages=messages,  # type: ignore[arg-type]
        temperature=temperature,
    )
    content = resp.choices[0].message.content
    return content.strip() if content else ""


def build_response_prompt(payload: dict[str, Any]) -> list[dict[str, str]]:
    # 将结构化状态压缩为可供模型生成的上下文。
    system_prompt = (
        "你是饮食健康助手。请基于给定上下文生成简洁、可执行的建议，"
        "必须包含：推荐方案、理由、风险提示、替代建议。"
    )
    user_prompt = (
        "请根据以下上下文生成最终回复：\n"
        f"{payload}"
    )
    return [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]

