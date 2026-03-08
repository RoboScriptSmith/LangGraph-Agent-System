"""Researcher and Analyst worker nodes calling registered tools."""

import re
from src.langgraph_agents.state import AgentState
from src.langgraph_agents.tools.registry import ToolRegistry


_DEFAULT_REGISTRY = ToolRegistry()


def researcher_node(state: AgentState, registry: ToolRegistry = _DEFAULT_REGISTRY) -> AgentState:
    res = registry.execute("knowledge_search", state.get("user_query", ""))
    docs = res["output"]
    notes = [f"[{d['id']}] {d['title']}: {d['content']}" for d in docs]
    tool_outputs = list(state.get("tool_outputs", [])) + [res]
    trace = list(state.get("trace", [])) + ["researcher"]
    return {"research_notes": notes, "tool_outputs": tool_outputs, "trace": trace}


def analyst_node(state: AgentState, registry: ToolRegistry = _DEFAULT_REGISTRY) -> AgentState:
    query = state.get("user_query", "")
    intent = state.get("intent", "compute")
    if intent == "sql_audit":
        m = re.search(r"(select\s+.+)", query, flags=re.IGNORECASE)
        arg = m.group(1) if m else query
        res = registry.execute("sql_guard", arg)
        note = f"Verified read-only SQL: {res['output']['safe_sql']}"
    else:
        m = re.search(r"([0-9.+\-*/()%\s]+)", query)
        expr = m.group(1).strip() if m else "0"
        res = registry.execute("calculator", expr)
        note = f"Computed arithmetic expression `{expr}` = {res['output']['result']}"

    notes = list(state.get("research_notes", [])) + [note]
    tool_outputs = list(state.get("tool_outputs", [])) + [res]
    trace = list(state.get("trace", [])) + ["analyst"]
    return {"research_notes": notes, "tool_outputs": tool_outputs, "trace": trace}
