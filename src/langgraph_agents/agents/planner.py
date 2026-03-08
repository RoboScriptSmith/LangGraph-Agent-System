"""Planner node decomposing goals into ordered sub-tasks."""

from src.langgraph_agents.state import AgentState


def planner_node(state: AgentState) -> AgentState:
    intent = state.get("intent", "general")
    if intent == "compute":
        plan = ["Extract arithmetic expression", "Run safe AST calculator tool", "Synthesize verified result"]
    elif intent == "sql_audit":
        plan = ["Inspect SQL query", "Verify read-only SELECT compliance", "Report safety verdict"]
    else:
        plan = ["Search indexed technical references", "Draft structured response", "Verify completeness via critic"]
    trace = list(state.get("trace", [])) + ["planner"]
    return {"plan": plan, "trace": trace}
