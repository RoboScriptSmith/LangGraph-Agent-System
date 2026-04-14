from src.langgraph_agents.guardrails import validate_user_query
def is_safe_query(q: str) -> bool:
    try:
        validate_user_query(q)
        return True
    except Exception:
        return False
