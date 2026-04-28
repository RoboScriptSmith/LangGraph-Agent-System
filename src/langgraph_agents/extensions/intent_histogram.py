from collections import Counter
def count_intents(runs: list[dict]) -> dict: return dict(Counter(r.get('intent') for r in runs))
