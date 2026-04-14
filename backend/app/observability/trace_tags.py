"""Trace tag helpers for MVP observability."""

from __future__ import annotations

from typing import Dict, List


def build_trace_tags(intent: str, user_id: str, risk_level: str, model_name: str) -> List[str]:
    """Build normalized tags required by the construction blueprint."""
    return [
        f"intent:{intent}",
        f"user_id:{user_id}",
        f"risk_level:{risk_level}",
        f"model_name:{model_name}",
    ]


def build_trace_metadata(session_id: str, profile_version: str, knowledge_hits: int, tool_count: int) -> Dict[str, str | int]:
    return {
        "session_id": session_id,
        "profile_version": profile_version,
        "knowledge_hits": knowledge_hits,
        "tool_count": tool_count,
    }
