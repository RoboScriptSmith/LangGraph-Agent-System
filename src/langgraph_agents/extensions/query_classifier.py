def is_question(text: str) -> bool:
    t = (text or '').strip().lower()
    return t.endswith('?') or t.startswith(('what', 'how', 'why', 'explain'))
