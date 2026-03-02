"""Typed graph state passed across LangGraph StateGraph nodes."""

from typing import Dict, List, TypedDict


class AgentState(TypedDict, total=False):
    thread_id: str
    user_query: str
    intent: str
    plan: List[str]
    research_notes: List[str]
    tool_outputs: List[Dict[str, object]]
    draft_response: str
    review_feedback: str
    quality_score: float
    approved: bool
    iteration: int
    max_iterations: int
    trace: List[str]
