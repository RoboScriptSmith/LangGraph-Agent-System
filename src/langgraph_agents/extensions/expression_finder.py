import re
def extract_expressions(text: str) -> list[str]:
    return re.findall(r'\b\d+\s*[+\-*/]\s*\d+\b', text or '')
