"""Runtime configuration for LangGraph-Agent-System."""

from dataclasses import dataclass
import os


@dataclass(frozen=True)
class AgentSettings:
    model_name: str = "gpt-4o-mini"
    max_iterations: int = 3
    quality_threshold: float = 0.70
    run_db_path: str = "./data/agent_runs.db"
    require_human_approval: bool = False
    api_port: int = 8000


def get_settings() -> AgentSettings:
    flag = os.getenv("REQUIRE_HUMAN_APPROVAL", "false").strip().lower() in {"1", "true", "yes"}
    return AgentSettings(
        model_name=os.getenv("LLM_MODEL", "gpt-4o-mini"),
        max_iterations=max(1, min(10, int(os.getenv("MAX_ITERATIONS", "3")))),
        quality_threshold=max(0.1, min(1.0, float(os.getenv("QUALITY_THRESHOLD", "0.70")))),
        run_db_path=os.getenv("RUN_DB_PATH", "./data/agent_runs.db"),
        require_human_approval=flag,
        api_port=int(os.getenv("API_PORT", "8000")),
    )
