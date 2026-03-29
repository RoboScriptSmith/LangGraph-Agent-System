def format_citations(notes: list[str]) -> str:
    return '; '.join(n.split(':', 1)[0] for n in notes)
