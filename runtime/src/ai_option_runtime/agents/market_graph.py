"""LangGraph Studio adapter for the read-only Market Agent."""

from typing import Any, Literal, TypedDict

from langgraph.graph import END, START, StateGraph

from ai_option_runtime.agents.market import MarketAgent
from ai_option_runtime.agents.models import AgentTask


class MarketGraphState(TypedDict, total=False):
    """State exchanged by the governed Market Agent graph."""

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
    data_access_status: str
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


# This adapter accepts only caller-supplied deterministic observations admitted
# by the task's Data Manifest. It does not connect to live feeds or brokers.
market_agent = MarketAgent()


def validate_request(state: MarketGraphState) -> dict[str, Any]:
    """Validate and normalize the Market AgentTask supplied through Studio."""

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
    state: MarketGraphState,
) -> Literal["observe_authorized_market_data", "format_result"]:
    """Route valid tasks to Market and invalid tasks to final formatting."""

    if state.get("validation_status") == "VALID":
        return "observe_authorized_market_data"

    return "format_result"


def observe_authorized_market_data(
    state: MarketGraphState,
) -> dict[str, Any]:
    """Run governed, read-only normalization of supplied observations."""

    try:
        task = AgentTask.model_validate(state["normalized_task"])
        result = market_agent.execute(task)

        return {
            "agent_result": _serialize(result),
            "status": result.status.value.upper(),
            "data_access_status": "CALLER_SUPPLIED_FIXTURE_ONLY",
        }

    except Exception as exc:
        return {
            "agent_result": {
                "error_type": type(exc).__name__,
                "message": str(exc),
            },
            "status": "FAILED",
            "data_access_status": "FAILED_CLOSED",
        }


def format_result(state: MarketGraphState) -> dict[str, Any]:
    """Return a stable, read-only and non-executing graph result."""

    if state.get("validation_status") == "INVALID":
        result = {
            "error_type": "INVALID_AGENT_TASK",
            "message": state.get(
                "validation_error",
                "AgentTask validation failed",
            ),
        }
        status = "REJECTED"
        data_access_status = "NOT_ACCESSED"
    else:
        result = state.get("agent_result", {})
        status = state.get("status", "FAILED")
        data_access_status = state.get(
            "data_access_status",
            "FAILED_CLOSED",
        )

    return {
        "status": status,
        "result": result,
        "data_access_status": data_access_status,
        "mutation_status": "NO_MUTATION_PERFORMED",
        "execution_status": "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
    }


builder = StateGraph(MarketGraphState)

builder.add_node("validate_request", validate_request)
builder.add_node(
    "observe_authorized_market_data",
    observe_authorized_market_data,
)
builder.add_node("format_result", format_result)

builder.add_edge(START, "validate_request")
builder.add_conditional_edges(
    "validate_request",
    route_after_validation,
    {
        "observe_authorized_market_data": "observe_authorized_market_data",
        "format_result": "format_result",
    },
)
builder.add_edge("observe_authorized_market_data", "format_result")
builder.add_edge("format_result", END)

graph = builder.compile()

__all__ = ["MarketGraphState", "graph"]
