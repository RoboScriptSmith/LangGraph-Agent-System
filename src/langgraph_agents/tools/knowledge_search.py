"""Local keyword knowledge index for deterministic researcher grounding."""

from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class KnowledgeDoc:
    doc_id: str
    title: str
    content: str


DEFAULT_DOCS = [
    KnowledgeDoc("lg-01", "LangGraph StateGraph", "LangGraph models stateful workflows as directed graphs with conditional edges and checkpointed persistence."),
    KnowledgeDoc("lg-02", "MemorySaver Checkpointer", "Checkpointers persist graph state per thread_id to enable pause, resume, and time-travel inspection."),
    KnowledgeDoc("lg-03", "Supervisor Pattern", "A supervisor node classifies intent and delegates to planner, researcher, analyst, and critic nodes."),
    KnowledgeDoc("lg-04", "Safety Guardrails", "Input validators reject prompt injection markers and output sanitizers redact emails and API keys."),
]


class KnowledgeIndex:
    def __init__(self, docs: List[KnowledgeDoc] | None = None):
        self.docs = list(docs) if docs is not None else list(DEFAULT_DOCS)

    def search(self, query: str, limit: int = 2) -> List[KnowledgeDoc]:
        tokens = {t.strip(".,!?;:").lower() for t in (query or "").split() if len(t.strip(".,!?;:")) >= 3}
        if not tokens:
            return self.docs[:limit]
        scored = []
        for doc in self.docs:
            hay = f"{doc.title} {doc.content}".lower()
            score = sum(1 for tok in tokens if tok in hay)
            if score > 0:
                scored.append((score, doc))
        scored.sort(key=lambda pair: pair[0], reverse=True)
        return [doc for _, doc in scored[:limit]] or self.docs[:1]
