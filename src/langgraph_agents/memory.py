"""SQLite run persistence store paired with LangGraph checkpointing."""

from contextlib import contextmanager
from datetime import datetime, timezone
import json
from pathlib import Path
import sqlite3
from typing import Dict, List, Optional


class AgentRunStore:
    def __init__(self, db_path: str = "./data/agent_runs.db"):
        self.db_path = db_path
        self._mem_conn = None
        if db_path == ":memory:":
            self._mem_conn = sqlite3.connect(":memory:", check_same_thread=False)
            self._mem_conn.row_factory = sqlite3.Row
        else:
            Path(db_path).parent.mkdir(parents=True, exist_ok=True)
        self._init_schema()

    @contextmanager
    def _connect(self):
        if self._mem_conn is not None:
            yield self._mem_conn
            self._mem_conn.commit()
            return
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        try:
            yield conn
            conn.commit()
        finally:
            conn.close()

    def _init_schema(self) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS agent_runs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    thread_id TEXT UNIQUE NOT NULL,
                    user_query TEXT NOT NULL,
                    intent TEXT NOT NULL,
                    quality_score REAL NOT NULL,
                    approved INTEGER NOT NULL,
                    draft_response TEXT NOT NULL,
                    trace_json TEXT NOT NULL,
                    created_at TEXT NOT NULL
                )
                """
            )

    def save_run(self, state: Dict) -> None:
        now = datetime.now(timezone.utc).isoformat()
        with self._connect() as conn:
            conn.execute(
                """
                INSERT INTO agent_runs (thread_id, user_query, intent, quality_score, approved, draft_response, trace_json, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(thread_id) DO UPDATE SET
                    quality_score = excluded.quality_score,
                    approved = excluded.approved,
                    draft_response = excluded.draft_response,
                    trace_json = excluded.trace_json
                """,
                (
                    state["thread_id"], state["user_query"], state.get("intent", "general"),
                    float(state.get("quality_score", 0.0)), 1 if state.get("approved") else 0,
                    state.get("draft_response", ""), json.dumps(state.get("trace", [])), now,
                ),
            )

    def get_run(self, thread_id: str) -> Optional[Dict]:
        with self._connect() as conn:
            row = conn.execute("SELECT * FROM agent_runs WHERE thread_id = ?", (thread_id,)).fetchone()
        if not row:
            return None
        d = dict(row)
        d["approved"] = bool(d["approved"])
        d["trace"] = json.loads(d.pop("trace_json"))
        return d

    def metrics_summary(self) -> Dict[str, object]:
        with self._connect() as conn:
            rows = conn.execute("SELECT intent, quality_score, approved FROM agent_runs").fetchall()
        if not rows:
            return {"total_runs": 0, "avg_quality": 0.0, "approval_rate": 0.0}
        n = len(rows)
        return {
            "total_runs": n,
            "avg_quality": round(sum(float(r["quality_score"]) for r in rows) / n, 4),
            "approval_rate": round(sum(int(r["approved"]) for r in rows) / n, 4),
        }
