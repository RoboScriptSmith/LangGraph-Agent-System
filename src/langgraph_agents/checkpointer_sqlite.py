from langgraph.checkpoint.memory import MemorySaver

def create_default_checkpointer():
    return MemorySaver()
