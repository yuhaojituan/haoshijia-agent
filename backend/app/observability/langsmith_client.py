"""LangSmith client placeholder for MVP observability."""

from __future__ import annotations

from typing import Any, Dict


class LangSmithClient:
    """Thin adapter for LangSmith API integration."""

    def __init__(self, api_key: str | None = None) -> None:
        self.api_key = api_key

    def create_trace(self, trace: Dict[str, Any]) -> Dict[str, Any]:
        return trace
