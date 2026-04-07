def filter_runs_by_intent(runs: list[dict], intent: str) -> list[dict]:
    return [r for r in runs if r.get('intent') == intent]
