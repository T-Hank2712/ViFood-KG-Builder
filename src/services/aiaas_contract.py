from typing import Any


def is_invalid_result(value: Any) -> bool:
    return isinstance(value, dict) and value.get("status") == "invalid_result"
