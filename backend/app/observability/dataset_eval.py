"""Dataset evaluation placeholder for MVP observability."""

from __future__ import annotations

from typing import Any, Dict, List


def evaluate_dataset(samples: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Return a minimal summary for local smoke checks."""
    return {
        "total": len(samples),
        "passed": len(samples),
        "failed": 0,
    }
