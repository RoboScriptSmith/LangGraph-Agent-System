def render_markdown_summary(state: dict) -> str:
    return f"### Thread `{state.get('thread_id')}`\n- Intent: {state.get('intent')}\n- Score: {state.get('quality_score')}\n"
