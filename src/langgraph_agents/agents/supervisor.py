"""Supervisor agent classifying intent and routing workflow branches."""

import re
from src.langgraph_agents.state import AgentState


MATH_HINT_RE = re.compile(r"\d+\s*[+\-*/]\s*\d+")


def supervisor_node(state: AgentState) -> AgentState:
    query = (state.get("user_query") or "").lower()
    if MATH_HINT_RE.search(query) or any(w in query for w in ("calculate", "compute", "math")):
        intent = "compute"
    elif "select " in query or "sql" in query:
        intent = "sql_audit"
    elif any(w in query for w in ("langgraph", "checkpoint", "agent", "supervisor", "guardrail", "architecture")):
        intent = "research"
    else:
        intent = "general"

    trace = list(state.get("trace", [])) + [f"supervisor:{intent}"]
    return {"intent": intent, "trace": trace}
