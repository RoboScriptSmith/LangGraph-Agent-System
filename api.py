"""FastAPI REST server for LangGraph-Agent-System."""

from typing import Optional
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

from src.langgraph_agents.config import get_settings
from src.langgraph_agents.exceptions import AgentSystemError
from src.langgraph_agents.service import LangGraphAgentService


app = FastAPI(title="LangGraph Multi-Agent System API", version="1.0.0")
_service: Optional[LangGraphAgentService] = None


def get_service() -> LangGraphAgentService:
    global _service
    if _service is None:
        _service = LangGraphAgentService(get_settings())
    return _service


class RunRequest(BaseModel):
    query: str = Field(..., min_length=1, max_length=3000)
    thread_id: Optional[str] = None


@app.exception_handler(AgentSystemError)
async def handle_agent_error(_req, exc: AgentSystemError):
    return JSONResponse(status_code=exc.status_code, content={"error": exc.code, "detail": exc.message})


@app.get("/health")
def health():
    return {"status": "ok", "version": "1.0.0"}


@app.get("/api/v1/tools")
def list_tools():
    tools = get_service().tools.list_tools()
    return {"count": len(tools), "tools": tools}


@app.post("/api/v1/runs", status_code=201)
def create_run(payload: RunRequest):
    return get_service().run(payload.query, thread_id=payload.thread_id)


@app.get("/api/v1/runs/{thread_id}")
def get_run(thread_id: str):
    run = get_service().get_run(thread_id)
    if not run:
        raise HTTPException(status_code=404, detail="Thread run not found.")
    return run


@app.get("/api/v1/metrics")
def metrics():
    return get_service().metrics()
