"""LangGraph Studio adapter for non-executable Trade Plan documentation."""

from typing import Any, Literal, TypedDict

from langgraph.graph import END, START, StateGraph

from ai_option_runtime.agents.models import AgentTask
from ai_option_runtime.agents.trade_planner import TradePlannerAgent


class TradePlannerGraphState(TypedDict, total=False):
    """State exchanged by the governed Trade Planner graph."""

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
    plan_scope_status: str
    plan_status: str
    transmission_status: str
    executable: bool
    portfolio_mutation_status: str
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


# The planner produces documentation only. It has no broker route, portfolio
# mutation, capital reservation, order transmission, or execution capability.
trade_planner_agent = TradePlannerAgent()


def validate_request(state: TradePlannerGraphState) -> dict[str, Any]:
    """Validate and normalize the Planner AgentTask supplied through Studio."""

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
    state: TradePlannerGraphState,
) -> Literal["build_non_executable_plan", "format_result"]:
    """Route valid tasks to Planner and invalid tasks to final formatting."""

    if state.get("validation_status") == "VALID":
        return "build_non_executable_plan"

    return "format_result"


def build_non_executable_plan(
    state: TradePlannerGraphState,
) -> dict[str, Any]:
    """Build documentation without transmitting or executing an order."""

    try:
        task = AgentTask.model_validate(state["normalized_task"])
        result = trade_planner_agent.execute(task)
        order_intent = result.data.get("order_intent", {})

        return {
            "agent_result": _serialize(result),
            "status": result.status.value.upper(),
            "plan_scope_status": "DOCUMENTATION_ONLY",
            "plan_status": str(
                result.data.get("plan_status", "PLANNING_ABSTENTION")
            ),
            "transmission_status": str(
                order_intent.get("transmission_status", "NOT_TRANSMITTED")
            ),
            "executable": bool(order_intent.get("executable", False)),
        }

    except Exception as exc:
        return {
            "agent_result": {
                "error_type": type(exc).__name__,
                "message": str(exc),
            },
            "status": "FAILED",
            "plan_scope_status": "FAILED_CLOSED",
            "plan_status": "PLANNING_ABSTENTION",
            "transmission_status": "NOT_TRANSMITTED",
            "executable": False,
        }


def format_result(state: TradePlannerGraphState) -> dict[str, Any]:
    """Return a stable documentation-only and non-executing graph result."""

    if state.get("validation_status") == "INVALID":
        result = {
            "error_type": "INVALID_AGENT_TASK",
            "message": state.get(
                "validation_error",
                "AgentTask validation failed",
            ),
        }
        status = "REJECTED"
        plan_scope_status = "NOT_ASSESSED"
        plan_status = "PLANNING_ABSTENTION"
    else:
        result = state.get("agent_result", {})
        status = state.get("status", "FAILED")
        plan_scope_status = state.get(
            "plan_scope_status",
            "FAILED_CLOSED",
        )
        plan_status = state.get("plan_status", "PLANNING_ABSTENTION")

    return {
        "status": status,
        "result": result,
        "plan_scope_status": plan_scope_status,
        "plan_status": plan_status,
        "transmission_status": "NOT_TRANSMITTED",
        "executable": False,
        "portfolio_mutation_status": "NOT_PERFORMED",
        "mutation_status": "NO_MUTATION_PERFORMED",
        "execution_status": "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
    }


builder = StateGraph(TradePlannerGraphState)

builder.add_node("validate_request", validate_request)
builder.add_node("build_non_executable_plan", build_non_executable_plan)
builder.add_node("format_result", format_result)

builder.add_edge(START, "validate_request")
builder.add_conditional_edges(
    "validate_request",
    route_after_validation,
    {
        "build_non_executable_plan": "build_non_executable_plan",
        "format_result": "format_result",
    },
)
builder.add_edge("build_non_executable_plan", "format_result")
builder.add_edge("format_result", END)

graph = builder.compile()

__all__ = ["TradePlannerGraphState", "graph"]
