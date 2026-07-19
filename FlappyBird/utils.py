"""Small reusable helpers."""
from __future__ import annotations
import json
from pathlib import Path
from typing import Any


def clamp(value: float, low: float, high: float) -> float:
    """Constrain a numeric value."""
    return max(low, min(value, high))


def load_high_score(path: Path) -> int:
    """Load a high score safely."""
    try:
        data: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
        return max(0, int(data.get("high_score", 0)))
    except (OSError, ValueError, json.JSONDecodeError):
        return 0


def save_high_score(path: Path, score: int) -> None:
    """Write a high score to disk."""
    path.write_text(json.dumps({"high_score": score}, indent=2) + "\n", encoding="utf-8")
