"""LangGraph Studio adapter for Chief-owned Knowledge delegation."""

from typing import Any, Literal, TypedDict

from langgraph.graph import END, START, StateGraph

from ai_option_runtime.retrieval_factory import build_retrieval_pipeline

from ai_option_runtime.agents.models import AgentTask
from ai_option_runtime.agents.registry import build_agent_registry


class ChiefGraphState(TypedDict, total=False):
    """State exchanged by the governed Chief Agent graph."""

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
    routing_status: str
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


# The Chief owns routing and the join. Knowledge receives only its delegated
# AgentTask and remains a read-only, non-user-facing specialist.
retrieval_pipeline = build_retrieval_pipeline(tenant_id="tenant-a")
agent_registry = build_agent_registry(retrieval=retrieval_pipeline)
chief_agent = agent_registry["AGT-CHIEF-001"]


def validate_request(state: ChiefGraphState) -> dict[str, Any]:
    """Validate and normalize the Chief AgentTask supplied through Studio."""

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
    state: ChiefGraphState,
) -> Literal["execute_chief_orchestration", "format_result"]:
    """Route valid tasks to Chief and invalid tasks to final formatting."""

    if state.get("validation_status") == "VALID":
        return "execute_chief_orchestration"

    return "format_result"


def execute_chief_orchestration(state: ChiefGraphState) -> dict[str, Any]:
    """Execute Chief-owned delegation, specialist work, and result joining."""

    try:
        task = AgentTask.model_validate(state["normalized_task"])
        result = chief_agent.execute(task)

        return {
            "agent_result": _serialize(result),
            "status": result.status.value.upper(),
            "routing_status": "CHIEF_OWNED",
        }

    except Exception as exc:
        return {
            "agent_result": {
                "error_type": type(exc).__name__,
                "message": str(exc),
            },
            "status": "FAILED",
            "routing_status": "CHIEF_FAILED_CLOSED",
        }


def format_result(state: ChiefGraphState) -> dict[str, Any]:
    """Return a stable, non-mutating and non-executing graph result."""

    if state.get("validation_status") == "INVALID":
        result = {
            "error_type": "INVALID_AGENT_TASK",
            "message": state.get(
                "validation_error",
                "AgentTask validation failed",
            ),
        }
        status = "REJECTED"
        routing_status = "NOT_ROUTED"
    else:
        result = state.get("agent_result", {})
        status = state.get("status", "FAILED")
        routing_status = state.get(
            "routing_status",
            "CHIEF_FAILED_CLOSED",
        )

    return {
        "status": status,
        "result": result,
        "routing_status": routing_status,
        "mutation_status": "NO_MUTATION_PERFORMED",
        "execution_status": "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
    }


builder = StateGraph(ChiefGraphState)

builder.add_node("validate_request", validate_request)
builder.add_node("execute_chief_orchestration", execute_chief_orchestration)
builder.add_node("format_result", format_result)

builder.add_edge(START, "validate_request")
builder.add_conditional_edges(
    "validate_request",
    route_after_validation,
    {
        "execute_chief_orchestration": "execute_chief_orchestration",
        "format_result": "format_result",
    },
)
builder.add_edge("execute_chief_orchestration", "format_result")
builder.add_edge("format_result", END)

graph = builder.compile()

__all__ = ["ChiefGraphState", "graph"]
