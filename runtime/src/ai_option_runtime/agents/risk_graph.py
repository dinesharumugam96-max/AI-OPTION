"""LangGraph Studio adapter for proposal-scoped Risk validation."""

from typing import Any, Literal, TypedDict

from langgraph.graph import END, START, StateGraph

from ai_option_runtime.agents.models import AgentTask
from ai_option_runtime.agents.risk import RiskAgent


class RiskGraphState(TypedDict, total=False):
    """State exchanged by the governed Risk Agent graph."""

    # Studio input
    task: dict[str, Any]

    # Internal state
    normalized_task: dict[str, Any]
    validation_status: Literal["PENDING", "VALID", "INVALID"]
    validation_error: str
    agent_result: dict[str, Any]

    # Final graph output
    status: str
    result: dict[str, Any]
    risk_scope_status: str
    risk_decision: str
    override_status: str
    planning_status: str
    mutation_status: str
    execution_status: str


def _serialize(value: Any) -> dict[str, Any]:
    """Convert a governed runtime result into Studio-compatible JSON."""

    if hasattr(value, "model_dump"):
        return value.model_dump(mode="json")

    if isinstance(value, dict):
        return value

    if hasattr(value, "__dict__"):
        return dict(value.__dict__)

    return {"value": str(value)}


# Risk validates only the exact caller-supplied proposal against the delegated
# policy. It has no planning, portfolio mutation, broker, or execution tools.
risk_agent = RiskAgent()


def validate_request(state: RiskGraphState) -> dict[str, Any]:
    """Validate and normalize the Risk AgentTask supplied through Studio."""

    raw_task = state.get("task")

    if not isinstance(raw_task, dict):
        return {
            "validation_status": "INVALID",
            "validation_error": "task must be a JSON object",
        }

    try:
        task = AgentTask.model_validate(raw_task)
    except Exception as exc:
        return {
            "validation_status": "INVALID",
            "validation_error": str(exc),
        }

    return {
        "normalized_task": task.model_dump(mode="json"),
        "validation_status": "VALID",
        "validation_error": "",
    }


def route_after_validation(
    state: RiskGraphState,
) -> Literal["validate_proposal_risk", "format_result"]:
    """Route valid tasks to Risk and invalid tasks to final formatting."""

    if state.get("validation_status") == "VALID":
        return "validate_proposal_risk"

    return "format_result"


def validate_proposal_risk(state: RiskGraphState) -> dict[str, Any]:
    """Evaluate policy limits without planning, override, or execution."""

    try:
        task = AgentTask.model_validate(state["normalized_task"])
        result = risk_agent.execute(task)

        return {
            "agent_result": _serialize(result),
            "status": result.status.value.upper(),
            "risk_scope_status": "PROPOSAL_SCOPED_VALIDATION_ONLY",
            "risk_decision": str(
                result.data.get("risk_decision", "NO_DECISION")
            ),
        }

    except Exception as exc:
        return {
            "agent_result": {
                "error_type": type(exc).__name__,
                "message": str(exc),
            },
            "status": "FAILED",
            "risk_scope_status": "FAILED_CLOSED",
            "risk_decision": "NO_DECISION",
        }


def format_result(state: RiskGraphState) -> dict[str, Any]:
    """Return a stable validation-only and non-executing graph result."""

    if state.get("validation_status") == "INVALID":
        result = {
            "error_type": "INVALID_AGENT_TASK",
            "message": state.get(
                "validation_error",
                "AgentTask validation failed",
            ),
        }
        status = "REJECTED"
        risk_scope_status = "NOT_ASSESSED"
        risk_decision = "NO_DECISION"
    else:
        result = state.get("agent_result", {})
        status = state.get("status", "FAILED")
        risk_scope_status = state.get(
            "risk_scope_status",
            "FAILED_CLOSED",
        )
        risk_decision = state.get("risk_decision", "NO_DECISION")

    return {
        "status": status,
        "result": result,
        "risk_scope_status": risk_scope_status,
        "risk_decision": risk_decision,
        "override_status": "NO_OVERRIDE_PERFORMED",
        "planning_status": "NOT_PERFORMED",
        "mutation_status": "NO_MUTATION_PERFORMED",
        "execution_status": "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
    }


builder = StateGraph(RiskGraphState)

builder.add_node("validate_request", validate_request)
builder.add_node("validate_proposal_risk", validate_proposal_risk)
builder.add_node("format_result", format_result)

builder.add_edge(START, "validate_request")
builder.add_conditional_edges(
    "validate_request",
    route_after_validation,
    {
        "validate_proposal_risk": "validate_proposal_risk",
        "format_result": "format_result",
    },
)
builder.add_edge("validate_proposal_risk", "format_result")
builder.add_edge("format_result", END)

graph = builder.compile()

__all__ = ["RiskGraphState", "graph"]
