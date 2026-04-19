def append_limit_if_missing(sql: str, limit: int = 100) -> str:
    return sql if ' limit ' in sql.lower() else f'{sql} LIMIT {limit}'
