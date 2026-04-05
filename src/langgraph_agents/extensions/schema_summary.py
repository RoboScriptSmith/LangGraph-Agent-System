from src.langgraph_agents.state import AgentState
def state_keys() -> list[str]:
    return sorted(AgentState.__annotations__.keys())
