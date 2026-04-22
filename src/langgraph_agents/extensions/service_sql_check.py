from src.langgraph_agents.config import AgentSettings
from src.langgraph_agents.memory import AgentRunStore
from src.langgraph_agents.service import LangGraphAgentService
def make_mem_service(): return LangGraphAgentService(AgentSettings(run_db_path=':memory:'), AgentRunStore(':memory:'))
