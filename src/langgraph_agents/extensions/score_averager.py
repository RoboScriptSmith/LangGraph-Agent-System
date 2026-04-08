def average_quality(scores: list[float]) -> float:
    return round(sum(scores) / len(scores), 4) if scores else 0.0
