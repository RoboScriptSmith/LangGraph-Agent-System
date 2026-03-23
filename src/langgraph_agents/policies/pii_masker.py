from src.langgraph_agents.guardrails import sanitize_output

def sanitize_state_fields(state: dict) -> dict:
    copy = dict(state)
    if 'draft_response' in copy:
        copy['draft_response'] = sanitize_output(copy['draft_response'])
    return copy
