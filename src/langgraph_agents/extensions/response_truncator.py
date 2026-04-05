def truncate_text(text: str, max_len: int = 500) -> str:
    t = text or ''
    return t if len(t) <= max_len else t[:max_len - 3] + '...'
