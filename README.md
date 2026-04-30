# LangGraph-Agent-System

Multi-agent orchestration platform built on **LangGraph `StateGraph`** + `MemorySaver`, featuring supervisor intent routing, planning, tool-using researcher/analyst workers, critic quality gates, safety guardrails, SQLite run persistence, FastAPI endpoints, and CLI.

## Quick Start

```bash
pip install -r requirements.txt
python cli.py run --query "Explain LangGraph checkpoint architecture"
uvicorn api:app --reload
python -m unittest discover -s tests -v
```

---
Release Version: `1.0.0`
