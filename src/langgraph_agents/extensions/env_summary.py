from src.langgraph_agents.config import get_settings
def settings_dict() -> dict:
    s = get_settings()
    return {'model': s.model_name, 'max_iter': s.max_iterations}
