def format_error_payload(code: str, detail: str) -> dict:
    return {'error': code, 'detail': detail}
