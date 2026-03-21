from src.langgraph_agents.tools.knowledge_search import KnowledgeDoc

def make_doc(doc_id: str, title: str, content: str) -> KnowledgeDoc:
    return KnowledgeDoc(doc_id=doc_id.strip(), title=title.strip(), content=content.strip())
