"""Deterministic schema-evaluation fixtures, not a model quality benchmark."""
import json
from triage import validate_triage

CASES = [
    ("valid", '{"category":"technical","priority":"normal","summary":"Synthetic ticket"}', True),
    ("wrong-category", '{"category":"unknown","priority":"normal","summary":"x"}', False),
    ("duplicate-key", '{"category":"technical","category":"billing","priority":"normal","summary":"x"}', False),
    ("empty-summary", '{"category":"general","priority":"low","summary":" "}', False),
    ("bad-json", "not json", False),
    ("unexpected-field", '{"category":"general","priority":"low","summary":"x","action":"send"}', False),
]

def evaluate():
    rows = []
    for name, raw, expected in CASES:
        try:
            result = validate_triage(raw)
            accepted = result["requires_human_review"] is True
        except ValueError:
            accepted = False
        rows.append({"case": name, "expected_accept": expected, "actual_accept": accepted, "passed": accepted == expected})
    return {"passed": sum(row["passed"] for row in rows), "total": len(rows), "cases": rows}

if __name__ == "__main__":
    report = evaluate()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["passed"] == report["total"] else 1)
