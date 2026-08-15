"""LangGraph Studio adapter for model-qualified Greeks calculations."""

from typing import Any, Literal, TypedDict

from langgraph.graph import END, START, StateGraph

from ai_option_runtime.agents.greeks import GreeksAgent
from ai_option_runtime.agents.models import AgentTask


class GreeksGraphState(TypedDict, total=False):
    """State exchanged by the governed Greeks Agent graph."""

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
    calculation_scope_status: str
    calculation_status: str
    model_status: str
    market_retrieval_status: str
    strategy_status: str
    risk_status: str
    hedge_status: str
    planning_status: str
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


# Greeks performs caller-supplied, manifest-admitted sensitivity calculations
# only. It cannot retrieve markets, choose a strategy or hedge, validate Risk,
# create a plan, alter a portfolio, or execute.
greeks_agent = GreeksAgent()


def validate_request(state: GreeksGraphState) -> dict[str, Any]:
    """Validate and normalize the Greeks AgentTask supplied through Studio."""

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
    state: GreeksGraphState,
) -> Literal["calculate_model_greeks", "format_result"]:
    """Route valid tasks to Greeks and invalid tasks to final formatting."""

    if state.get("validation_status") == "VALID":
        return "calculate_model_greeks"

    return "format_result"


def calculate_model_greeks(state: GreeksGraphState) -> dict[str, Any]:
    """Calculate qualified sensitivities without downstream decisions."""

    try:
        task = AgentTask.model_validate(state["normalized_task"])
        result = greeks_agent.execute(task)

        return {
            "agent_result": _serialize(result),
            "status": result.status.value.upper(),
            "calculation_scope_status": "MODEL_QUALIFIED_CALCULATION_ONLY",
            "calculation_status": str(
                result.data.get("calculation_status", "CALCULATION_ABSTENTION")
            ),
            "model_status": "BSM_ADMITTED"
            if result.data.get("records")
            else "NOT_CALCULATED",
        }

    except Exception as exc:
        return {
            "agent_result": {
                "error_type": type(exc).__name__,
                "message": str(exc),
            },
            "status": "FAILED",
            "calculation_scope_status": "FAILED_CLOSED",
            "calculation_status": "CALCULATION_ABSTENTION",
            "model_status": "NOT_CALCULATED",
        }


def format_result(state: GreeksGraphState) -> dict[str, Any]:
    """Return a stable calculation-only and non-executing graph result."""

    if state.get("validation_status") == "INVALID":
        result = {
            "error_type": "INVALID_AGENT_TASK",
            "message": state.get(
                "validation_error",
                "AgentTask validation failed",
            ),
        }
        status = "REJECTED"
        calculation_scope_status = "NOT_ASSESSED"
        calculation_status = "CALCULATION_ABSTENTION"
        model_status = "NOT_CALCULATED"
    else:
        result = state.get("agent_result", {})
        status = state.get("status", "FAILED")
        calculation_scope_status = state.get(
            "calculation_scope_status",
            "FAILED_CLOSED",
        )
        calculation_status = state.get(
            "calculation_status",
            "CALCULATION_ABSTENTION",
        )
        model_status = state.get("model_status", "NOT_CALCULATED")

    return {
        "status": status,
        "result": result,
        "calculation_scope_status": calculation_scope_status,
        "calculation_status": calculation_status,
        "model_status": model_status,
        "market_retrieval_status": "NOT_PERFORMED",
        "strategy_status": "NOT_EVALUATED",
        "risk_status": "NOT_VALIDATED",
        "hedge_status": "NOT_PERFORMED",
        "planning_status": "NOT_PERFORMED",
        "portfolio_mutation_status": "NOT_PERFORMED",
        "mutation_status": "NO_MUTATION_PERFORMED",
        "execution_status": "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
    }


builder = StateGraph(GreeksGraphState)

builder.add_node("validate_request", validate_request)
builder.add_node("calculate_model_greeks", calculate_model_greeks)
builder.add_node("format_result", format_result)

builder.add_edge(START, "validate_request")
builder.add_conditional_edges(
    "validate_request",
    route_after_validation,
    {
        "calculate_model_greeks": "calculate_model_greeks",
        "format_result": "format_result",
    },
)
builder.add_edge("calculate_model_greeks", "format_result")
builder.add_edge("format_result", END)

graph = builder.compile()

__all__ = ["GreeksGraphState", "graph"]
