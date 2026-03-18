def rubric_grade(score: float) -> str:
    if score >= 0.85:
        return 'A'
    if score >= 0.70:
        return 'B'
    return 'C'
