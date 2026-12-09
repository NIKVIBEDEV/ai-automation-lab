"""Local, human-reviewed triage workflow with an injectable model adapter.

The default demonstration uses a synthetic fixture, not a live model.
"""
from collections.abc import Callable
from triage import validate_triage


def suggest_route(message: str, model: Callable[[str], str]) -> dict:
    if not isinstance(message, str) or not 1 <= len(message.strip()) <= 2000:
        raise ValueError("Message must contain 1–2000 characters")
    result = validate_triage(model(message.strip()))
    return {"suggestion": result, "state": "awaiting_human_review"}


def demo_model(message: str) -> str:
    # Fixed synthetic fixture; no inference, credentials or network requests.
    return '{"category":"technical","priority":"normal","summary":"Synthetic test ticket"}'


if __name__ == "__main__":
    import json
    print(json.dumps(suggest_route("Example support ticket", demo_model), indent=2))
