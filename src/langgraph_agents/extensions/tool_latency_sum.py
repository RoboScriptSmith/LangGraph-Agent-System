def total_tool_ms(outputs: list[dict]) -> float:
    return round(sum(float(o.get('elapsed_ms', 0.0)) for o in outputs), 3)
