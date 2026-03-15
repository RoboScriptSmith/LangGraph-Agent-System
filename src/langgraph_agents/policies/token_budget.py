def remaining_budget(limit: int, used: int) -> int:
    return max(0, int(limit) - int(used))
