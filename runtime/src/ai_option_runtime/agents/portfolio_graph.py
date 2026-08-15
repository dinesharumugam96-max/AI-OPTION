"""LangGraph Studio adapter for read-only portfolio compatibility checks."""

from typing import Any, Literal, TypedDict

from langgraph.graph import END, START, StateGraph

from ai_option_runtime.agents.models import AgentTask
from ai_option_runtime.agents.portfolio import PortfolioAgent


class PortfolioGraphState(TypedDict, total=False):
    """State exchanged by the governed Portfolio Agent graph."""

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
    portfolio_scope_status: str
    compatibility_decision: str
    capital_reservation_status: str
    allocation_status: str
    portfolio_mutation_status: str
    mutation_status: str
    execution_status: str


def _serialize(value: Any) -> dict[str, Any]:
    """Convert governed runtime output into Studio-compatible JSON."""

    if hasattr(value, "model_dump"):
        return value.model_dump(mode="json")

    if isinstance(value, dict):
        return value

    if hasattr(value, "__dict__"):
        return dict(value.__dict__)

    return {"value": str(value)}


# Portfolio computes only a hypothetical compatibility view. It cannot reserve
# capital, approve allocation, mutate holdings, route orders, or execute trades.
portfolio_agent = PortfolioAgent()


def validate_request(state: PortfolioGraphState) -> dict[str, Any]:
    """Validate and normalize the Portfolio AgentTask supplied via Studio."""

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
    state: PortfolioGraphState,
) -> Literal["assess_portfolio_compatibility", "format_result"]:
    """Route valid tasks to Portfolio and invalid tasks to final formatting."""

    if state.get("validation_status") == "VALID":
        return "assess_portfolio_compatibility"

    return "format_result"


def assess_portfolio_compatibility(
    state: PortfolioGraphState,
) -> dict[str, Any]:
    """Evaluate hypothetical impact without allocation or portfolio mutation."""

    try:
        task = AgentTask.model_validate(state["normalized_task"])
        result = portfolio_agent.execute(task)

        return {
            "agent_result": _serialize(result),
            "status": result.status.value.upper(),
            "portfolio_scope_status": "HYPOTHETICAL_ASSESSMENT_ONLY",
            "compatibility_decision": str(
                result.data.get("compatibility_decision", "NO_DECISION")
            ),
        }

    except Exception as exc:
        return {
            "agent_result": {
                "error_type": type(exc).__name__,
                "message": str(exc),
            },
            "status": "FAILED",
            "portfolio_scope_status": "FAILED_CLOSED",
            "compatibility_decision": "NO_DECISION",
        }


def format_result(state: PortfolioGraphState) -> dict[str, Any]:
    """Return a stable read-only, non-reserving, non-executing result."""

    if state.get("validation_status") == "INVALID":
        result = {
            "error_type": "INVALID_AGENT_TASK",
            "message": state.get(
                "validation_error",
                "AgentTask validation failed",
            ),
        }
        status = "REJECTED"
        portfolio_scope_status = "NOT_ASSESSED"
        compatibility_decision = "NO_DECISION"
    else:
        result = state.get("agent_result", {})
        status = state.get("status", "FAILED")
        portfolio_scope_status = state.get(
            "portfolio_scope_status",
            "FAILED_CLOSED",
        )
        compatibility_decision = state.get(
            "compatibility_decision",
            "NO_DECISION",
        )

    return {
        "status": status,
        "result": result,
        "portfolio_scope_status": portfolio_scope_status,
        "compatibility_decision": compatibility_decision,
        "capital_reservation_status": "NOT_PERFORMED",
        "allocation_status": "NOT_PERFORMED",
        "portfolio_mutation_status": "NOT_PERFORMED",
        "mutation_status": "NO_MUTATION_PERFORMED",
        "execution_status": "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
    }


builder = StateGraph(PortfolioGraphState)

builder.add_node("validate_request", validate_request)
builder.add_node("assess_portfolio_compatibility", assess_portfolio_compatibility)
builder.add_node("format_result", format_result)

builder.add_edge(START, "validate_request")
builder.add_conditional_edges(
    "validate_request",
    route_after_validation,
    {
        "assess_portfolio_compatibility": "assess_portfolio_compatibility",
        "format_result": "format_result",
    },
)
builder.add_edge("assess_portfolio_compatibility", "format_result")
builder.add_edge("format_result", END)

graph = builder.compile()

__all__ = ["PortfolioGraphState", "graph"]
