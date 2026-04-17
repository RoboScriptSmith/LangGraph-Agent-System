def strip_code_fences(text: str) -> str:
    lines = [l for l in (text or '').splitlines() if not l.strip().startswith('```')]
    return '\n'.join(lines).strip()
