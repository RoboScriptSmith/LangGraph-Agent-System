"""Central tool registry with latency timing and structured error wrapping."""

import time
from typing import Callable, Dict, List

from src.langgraph_agents.exceptions import ToolExecutionError
from src.langgraph_agents.tools.calculator import safe_eval_math
from src.langgraph_agents.tools.knowledge_search import KnowledgeIndex
from src.langgraph_agents.tools.sql_read_guard import validate_readonly_sql


class ToolRegistry:
    def __init__(self):
        self._tools: Dict[str, tuple[str, Callable[[str], object]]] = {}
        self._kb = KnowledgeIndex()
        self.register("calculator", "Evaluate safe arithmetic expressions", lambda arg: {"result": safe_eval_math(arg)})
        self.register(
            "knowledge_search",
            "Search curated LangGraph architecture notes",
            lambda arg: [{"id": d.doc_id, "title": d.title, "content": d.content} for d in self._kb.search(arg)],
        )
        self.register("sql_guard", "Validate read-only SQL SELECT statements", lambda arg: {"safe_sql": validate_readonly_sql(arg)})

    def register(self, name: str, description: str, fn: Callable[[str], object]) -> None:
        self._tools[name] = (description, fn)

    def list_tools(self) -> List[Dict[str, str]]:
        return [{"name": k, "description": desc} for k, (desc, _) in sorted(self._tools.items())]

    def execute(self, name: str, arg: str) -> Dict[str, object]:
        if name not in self._tools:
            raise ToolExecutionError(f"Unknown tool: '{name}'")
        _, fn = self._tools[name]
        start = time.perf_counter()
        try:
            output = fn(arg)
        except Exception as exc:
            raise ToolExecutionError(f"Tool '{name}' failed: {exc}") from exc
        elapsed_ms = round((time.perf_counter() - start) * 1000.0, 3)
        return {"tool": name, "arg": arg, "output": output, "elapsed_ms": elapsed_ms}
