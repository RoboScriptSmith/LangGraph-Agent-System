"""Compiled LangGraph StateGraph wiring supervisor, workers, and critic loop."""

from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import END, START, StateGraph

from src.langgraph_agents.agents.supervisor import supervisor_node
from src.langgraph_agents.agents.planner import planner_node
from src.langgraph_agents.agents.workers import analyst_node, researcher_node
from src.langgraph_agents.agents.writer_critic import critic_node, writer_node
from src.langgraph_agents.state import AgentState


def _route_after_planner(state: AgentState) -> str:
    intent = state.get("intent", "general")
    if intent in {"compute", "sql_audit"}:
        return "analyst"
    return "researcher"


def _route_after_critic(state: AgentState) -> str:
    if state.get("approved") or int(state.get("iteration", 1)) >= int(state.get("max_iterations", 3)):
        return END
    return "writer"


def build_agent_graph(checkpointer=None):
    """Construct and compile the multi-agent LangGraph StateGraph."""
    workflow = StateGraph(AgentState)
    workflow.add_node("supervisor", supervisor_node)
    workflow.add_node("planner", planner_node)
    workflow.add_node("researcher", researcher_node)
    workflow.add_node("analyst", analyst_node)
    workflow.add_node("writer", writer_node)
    workflow.add_node("critic", critic_node)

    workflow.add_edge(START, "supervisor")
    workflow.add_edge("supervisor", "planner")
    workflow.add_conditional_edges(
        "planner",
        _route_after_planner,
        {"analyst": "analyst", "researcher": "researcher"},
    )
    workflow.add_edge("researcher", "writer")
    workflow.add_edge("analyst", "writer")
    workflow.add_edge("writer", "critic")
    workflow.add_conditional_edges(
        "critic",
        _route_after_critic,
        {"writer": "writer", END: END},
    )

    saver = checkpointer or MemorySaver()
    return workflow.compile(checkpointer=saver)
