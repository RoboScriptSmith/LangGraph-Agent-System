from src.langgraph_agents.extensions.service_sql_check import make_mem_service
def check_research(): return make_mem_service().run('How does Supervisor Pattern work?')
