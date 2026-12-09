"""Validate structured model output before suggesting a human-reviewed route."""
import json

CATEGORIES = {"billing", "technical", "account", "general"}
PRIORITIES = {"low", "normal", "high"}

def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate JSON key")
        result[key] = value
    return result

def validate_triage(raw: str) -> dict:
    if not isinstance(raw, str) or len(raw) > 5000:
        raise ValueError("Invalid input size or type")
    data = json.loads(raw, object_pairs_hook=_unique_object)
    if not isinstance(data, dict) or set(data) != {"category", "priority", "summary"}:
        raise ValueError("Unexpected output schema")
    for key, allowed in (("category", CATEGORIES), ("priority", PRIORITIES)):
        if not isinstance(data[key], str) or data[key] not in allowed:
            raise ValueError(f"Invalid {key}")
    summary = data["summary"]
    if not isinstance(summary, str) or not 1 <= len(summary.strip()) <= 500:
        raise ValueError("Invalid summary")
    return {**data, "summary": summary.strip(), "requires_human_review": True}
