def distinct_tools(outputs: list[dict]) -> list[str]:
    return sorted({o.get('tool', '') for o in outputs if o.get('tool')})
