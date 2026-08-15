"""LangGraph Studio adapter for manifest-bound Strategy advice."""

from typing import Any, Literal, TypedDict

from langgraph.graph import END, START, StateGraph

from ai_option_runtime.agents.models import AgentTask
from ai_option_runtime.agents.strategy import StrategyAgent


class StrategyGraphState(TypedDict, total=False):
    """State exchanged by the governed Strategy Agent graph."""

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
    advisory_scope_status: str
    risk_validation_status: str
    trade_plan_status: str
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


# Strategy compares only caller-supplied candidates admitted by the delegated
# Strategy Manifest. It has no market, portfolio, broker, or execution tools.
strategy_agent = StrategyAgent()


def validate_request(state: StrategyGraphState) -> dict[str, Any]:
    """Validate and normalize the Strategy AgentTask supplied through Studio."""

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
    state: StrategyGraphState,
) -> Literal["compare_manifest_candidates", "format_result"]:
    """Route valid tasks to Strategy and invalid tasks to final formatting."""

    if state.get("validation_status") == "VALID":
        return "compare_manifest_candidates"

    return "format_result"


def compare_manifest_candidates(
    state: StrategyGraphState,
) -> dict[str, Any]:
    """Run governed advisory comparison without Risk, planning, or execution."""

    try:
        task = AgentTask.model_validate(state["normalized_task"])
        result = strategy_agent.execute(task)

        return {
            "agent_result": _serialize(result),
            "status": result.status.value.upper(),
            "advisory_scope_status": "MANIFEST_BOUND_ADVISORY_ONLY",
        }

    except Exception as exc:
        return {
            "agent_result": {
                "error_type": type(exc).__name__,
                "message": str(exc),
            },
            "status": "FAILED",
            "advisory_scope_status": "FAILED_CLOSED",
        }


def format_result(state: StrategyGraphState) -> dict[str, Any]:
    """Return a stable advisory-only and non-executing graph result."""

    if state.get("validation_status") == "INVALID":
        result = {
            "error_type": "INVALID_AGENT_TASK",
            "message": state.get(
                "validation_error",
                "AgentTask validation failed",
            ),
        }
        status = "REJECTED"
        advisory_scope_status = "NOT_ASSESSED"
    else:
        result = state.get("agent_result", {})
        status = state.get("status", "FAILED")
        advisory_scope_status = state.get(
            "advisory_scope_status",
            "FAILED_CLOSED",
        )

    return {
        "status": status,
        "result": result,
        "advisory_scope_status": advisory_scope_status,
        "risk_validation_status": "NOT_PERFORMED",
        "trade_plan_status": "NOT_CREATED",
        "mutation_status": "NO_MUTATION_PERFORMED",
        "execution_status": "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
    }


builder = StateGraph(StrategyGraphState)

builder.add_node("validate_request", validate_request)
builder.add_node("compare_manifest_candidates", compare_manifest_candidates)
builder.add_node("format_result", format_result)

builder.add_edge(START, "validate_request")
builder.add_conditional_edges(
    "validate_request",
    route_after_validation,
    {
        "compare_manifest_candidates": "compare_manifest_candidates",
        "format_result": "format_result",
    },
)
builder.add_edge("compare_manifest_candidates", "format_result")
builder.add_edge("format_result", END)

graph = builder.compile()

__all__ = ["StrategyGraphState", "graph"]
