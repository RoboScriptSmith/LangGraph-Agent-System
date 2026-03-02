"""Custom domain exceptions for LangGraph orchestration."""


class AgentSystemError(Exception):
    status_code = 400
    code = "agent_system_error"

    def __init__(self, message: str, code: str = None, status_code: int = None):
        super().__init__(message)
        self.message = message
        if code:
            self.code = code
        if status_code:
            self.status_code = status_code


class GuardrailViolationError(AgentSystemError):
    code = "guardrail_violation"
    status_code = 422


class ToolExecutionError(AgentSystemError):
    code = "tool_execution_error"
    status_code = 400
