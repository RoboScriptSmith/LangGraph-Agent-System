def changed_draft(prev: str, curr: str) -> bool:
    return (prev or '').strip() != (curr or '').strip()
