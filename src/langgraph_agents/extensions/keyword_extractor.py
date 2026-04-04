def extract_keywords(text: str) -> list[str]:
    return sorted({w.strip('.,!?').lower() for w in (text or '').split() if len(w.strip('.,!?')) >= 4})
