def should_retry_node(attempt: int, max_retries: int = 2) -> bool:
    return attempt < max_retries
