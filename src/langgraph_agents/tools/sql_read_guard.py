"""Read-only SQL SELECT validator preventing destructive DML/DDL queries."""

import re

FORBIDDEN_SQL_RE = re.compile(r"\b(INSERT|UPDATE|DELETE|DROP|ALTER|TRUNCATE|ATTACH|PRAGMA|CREATE)\b", re.IGNORECASE)


def validate_readonly_sql(sql: str) -> str:
    cleaned = " ".join((sql or "").strip().split())
    if not cleaned:
        raise ValueError("SQL query cannot be empty.")
    if ";" in cleaned[:-1]:
        raise ValueError("Multiple SQL statements are not allowed.")
    if not cleaned.lower().startswith("select "):
        raise ValueError("Only SELECT queries are permitted in read-only mode.")
    if FORBIDDEN_SQL_RE.search(cleaned):
        raise ValueError("Query contains forbidden write or schema keywords.")
    return cleaned.rstrip(";")
