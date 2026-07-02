"""Helpers for converting analysis results into JSON-serializable values."""

from pathlib import Path
from typing import Any

import numpy as np


def to_json_serializable(value: Any) -> Any:
    """Recursively convert numpy and pathlib values to JSON-safe Python types."""
    if isinstance(value, dict):
        return {str(key): to_json_serializable(item) for key, item in value.items()}

    if isinstance(value, (list, tuple, set)):
        return [to_json_serializable(item) for item in value]

    if isinstance(value, np.ndarray):
        return [to_json_serializable(item) for item in value.tolist()]

    if isinstance(value, np.generic):
        return value.item()

    if isinstance(value, Path):
        return str(value)

    if isinstance(value, (str, int, float, bool)) or value is None:
        return value

    return str(value)
