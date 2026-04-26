def within_payload_bytes(text: str, max_bytes: int = 16384) -> bool:
    return len((text or '').encode('utf-8')) <= max_bytes
