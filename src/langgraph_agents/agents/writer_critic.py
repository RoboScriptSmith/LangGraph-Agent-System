"""Writer and Critic nodes implementing iterative draft-and-review loops."""

from src.langgraph_agents.guardrails import sanitize_output
from src.langgraph_agents.state import AgentState


def writer_node(state: AgentState) -> AgentState:
    iteration = int(state.get("iteration", 0)) + 1
    plan = state.get("plan", [])
    notes = state.get("research_notes", [])
    feedback = state.get("review_feedback", "")

    lines = [
        f"Intent: {state.get('intent', 'general')}",
        "Plan: " + " -> ".join(plan) if plan else "Plan: Direct answer",
    ]
    if notes:
        lines.append("Findings:\n" + "\n".join(f"- {n}" for n in notes))
    else:
        lines.append(f"Findings:\n- Addressed user query: {state.get('user_query', '')}")
    if feedback:
        lines.append(f"Revision Notes Applied: {feedback}")

    draft = sanitize_output("\n\n".join(lines))
    trace = list(state.get("trace", [])) + [f"writer:iter_{iteration}"]
    return {"draft_response": draft, "iteration": iteration, "trace": trace}


def critic_node(state: AgentState) -> AgentState:
    draft = state.get("draft_response", "")
    notes = state.get("research_notes", [])
    score = 0.45
    if "Findings:" in draft:
        score += 0.25
    if notes:
        score += 0.20
    if len(draft) >= 60:
        score += 0.10
    score = round(min(1.0, score), 2)

    approved = score >= 0.70 or int(state.get("iteration", 1)) >= int(state.get("max_iterations", 3))
    feedback = "Approved cleanly." if approved else "Include structured plan and verified tool findings."
    trace = list(state.get("trace", [])) + [f"critic:{score}"]
    return {"quality_score": score, "approved": approved, "review_feedback": feedback, "trace": trace}
