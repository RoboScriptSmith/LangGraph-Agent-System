from src.langgraph_agents.tools.registry import ToolRegistry
def export_tool_manifest() -> list[dict]:
    return ToolRegistry().list_tools()
