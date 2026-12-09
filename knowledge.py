"""Tiny lexical retrieval reference; no external vector DB or customer data."""
import re

DOCUMENTS = {
    "billing": "Invoice totals and billing questions require verification of the payment reference.",
    "technical": "For connection errors, collect app version and a reproducible description.",
    "account": "Account changes require an authorized human reviewer.",
}
def tokens(text):
    return set(re.findall(r"[a-z0-9]+", text.lower()))

def retrieve(query, limit=2):
    if not isinstance(query, str) or len(query) > 2000:
        raise ValueError("Invalid query")
    if type(limit) is not int or not 1 <= limit <= 3:
        raise ValueError("Invalid limit")
    q = tokens(query)
    ranked = sorted(((len(q & tokens(text)), key, text) for key, text in DOCUMENTS.items()), key=lambda row: (-row[0], row[1]))
    return [{"id": key, "text": text} for score, key, text in ranked[:limit] if score > 0]

def grounded_prompt(query):
    return {"question": query, "reference_context": retrieve(query), "instruction": "Use only reference context; acknowledge missing information. Human review required."}
