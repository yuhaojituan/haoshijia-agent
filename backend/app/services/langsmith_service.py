"""LangSmith service placeholder for MVP."""

from __future__ import annotations

from typing import Any, Dict


class LangSmithService:
    """Wrapper service for reporting run traces to LangSmith."""

    def __init__(self) -> None:
        self.enabled = False

    def log_run(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        """Return payload unchanged for now; hook real client later."""
        return payload
