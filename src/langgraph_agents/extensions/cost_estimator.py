def estimate_graph_cost(steps: int, rate_per_step: float = 0.0005) -> float:
    return round(max(0, steps) * rate_per_step, 6)
