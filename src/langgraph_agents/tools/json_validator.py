"""JSON compliance helper for structured agent outputs."""

import json
from typing import Dict, Iterable


def validate_json_keys(raw_json: str, required_keys: Iterable[str]) -> Dict[str, object]:
    parsed = json.loads(raw_json)
    if not isinstance(parsed, dict):
        raise ValueError("JSON payload must decode to an object.")
    missing = [k for k in required_keys if k not in parsed]
    if missing:
        raise ValueError(f"Missing required JSON keys: {', '.join(missing)}")
    return parsed
