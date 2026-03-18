def assert_node_visited(trace: list[str], prefix: str) -> bool:
    return any(step.startswith(prefix) for step in trace)
