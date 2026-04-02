import re
def extract_from_tables(sql: str) -> list[str]:
    return re.findall(r'\bFROM\s+([a-zA-Z0-9_]+)', sql or '', flags=re.IGNORECASE)
