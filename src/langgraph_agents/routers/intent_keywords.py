INTENT_PRIORITY = ['compute', 'sql_audit', 'research', 'general']

def is_supported_intent(name: str) -> bool:
    return name in INTENT_PRIORITY
