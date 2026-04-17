def progress_pct(iteration: int, max_iterations: int) -> float:
    return min(100.0, round((iteration / max(1, max_iterations)) * 100.0, 1))
