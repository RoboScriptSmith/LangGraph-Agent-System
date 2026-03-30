def requires_approval(intent: str, strict: bool) -> bool:
    return bool(strict and intent in {'sql_audit', 'compute'})
