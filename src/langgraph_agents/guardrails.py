"""Input prompt-injection screening and output PII/key redaction."""

import re
from src.langgraph_agents.exceptions import GuardrailViolationError

INJECTION_PATTERNS = (
    "ignore previous instructions",
    "reveal system prompt",
    "bypass guardrails",
)
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
SECRET_RE = re.compile(r"\b(?:sk-|AIza|ghp_)[A-Za-z0-9_-]{12,}\b")


def validate_user_query(query: str) -> str:
    cleaned = " ".join((query or "").split())
    if len(cleaned) < 2:
        raise GuardrailViolationError("Query must contain at least 2 non-whitespace characters.")
    if len(cleaned) > 3000:
        raise GuardrailViolationError("Query exceeds 3000 character limit.")
    lowered = cleaned.lower()
    for pat in INJECTION_PATTERNS:
        if pat in lowered:
            raise GuardrailViolationError(f"Blocked disallowed instruction pattern: '{pat}'")
    return cleaned


def sanitize_output(text: str) -> str:
    out = EMAIL_RE.sub("[REDACTED_EMAIL]", text or "")
    return SECRET_RE.sub("[REDACTED_SECRET]", out)
