def format_plan_bullets(steps: list[str]) -> str:
    return '\n'.join(f'{i}. {s}' for i, s in enumerate(steps, 1))
