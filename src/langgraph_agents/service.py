"""High-level service orchestrating validated LangGraph invocations."""

from typing import Optional
import uuid

from src.langgraph_agents.config import AgentSettings, get_settings
from src.langgraph_agents.graph import build_agent_graph
from src.langgraph_agents.guardrails import validate_user_query
from src.langgraph_agents.memory import AgentRunStore
from src.langgraph_agents.tools.registry import ToolRegistry


class LangGraphAgentService:
    def __init__(self, settings: Optional[AgentSettings] = None, store: Optional[AgentRunStore] = None):
        self.settings = settings or get_settings()
        self.store = store or AgentRunStore(self.settings.run_db_path)
        self.tools = ToolRegistry()
        self.graph = build_agent_graph()

    def run(self, query: str, thread_id: Optional[str] = None) -> dict:
        clean_query = validate_user_query(query)
        tid = thread_id or f"thread-{uuid.uuid4().hex[:8]}"
        initial_state = {
            "thread_id": tid,
            "user_query": clean_query,
            "iteration": 0,
            "max_iterations": self.settings.max_iterations,
            "trace": [],
            "tool_outputs": [],
            "research_notes": [],
        }
        final_state = self.graph.invoke(initial_state, config={"configurable": {"thread_id": tid}})
        self.store.save_run(final_state)
        return dict(final_state)

    def get_run(self, thread_id: str):
        return self.store.get_run(thread_id)

    def metrics(self) -> dict:
        return self.store.metrics_summary()
