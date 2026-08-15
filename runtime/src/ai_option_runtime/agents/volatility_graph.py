"""LangGraph Studio adapter for admitted volatility calculations."""

from typing import Any, Literal, TypedDict

from langgraph.graph import END, START, StateGraph

from ai_option_runtime.agents.models import AgentTask
from ai_option_runtime.agents.volatility import VolatilityAgent


class VolatilityGraphState(TypedDict, total=False):
    """State exchanged by the governed Volatility Agent graph."""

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
    volatility_calculation_status: str
    model_status: str
    market_retrieval_status: str
    greeks_validation_status: str
    strategy_decision_status: str
    risk_validation_status: str
    trade_plan_status: str
    portfolio_validation_status: str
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


# Volatility calculates only caller-supplied, manifest-admitted measures. It
# cannot retrieve markets, validate Greeks, choose strategies, validate Risk,
# build a plan, validate a portfolio, mutate state, or execute.
volatility_agent = VolatilityAgent()


def validate_request(state: VolatilityGraphState) -> dict[str, Any]:
    """Validate and normalize the Volatility AgentTask supplied via Studio."""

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
    state: VolatilityGraphState,
) -> Literal["calculate_admitted_volatility", "format_result"]:
    """Route valid tasks to Volatility and invalid tasks to formatting."""

    if state.get("validation_status") == "VALID":
        return "calculate_admitted_volatility"

    return "format_result"


def calculate_admitted_volatility(
    state: VolatilityGraphState,
) -> dict[str, Any]:
    """Calculate admitted measures without downstream decisions."""

    try:
        task = AgentTask.model_validate(state["normalized_task"])
        result = volatility_agent.execute(task)

        return {
            "agent_result": _serialize(result),
            "status": result.status.value.upper(),
            "calculation_scope_status": "ADMITTED_VOLATILITY_CALCULATION_ONLY",
            "volatility_calculation_status": str(
                result.data.get(
                    "volatility_calculation_status",
                    "CALCULATION_ABSTENTION",
                )
            ),
            "model_status": "CALCULATED"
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
            "volatility_calculation_status": "CALCULATION_ABSTENTION",
            "model_status": "NOT_CALCULATED",
        }


def format_result(state: VolatilityGraphState) -> dict[str, Any]:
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
        volatility_calculation_status = "CALCULATION_ABSTENTION"
        model_status = "NOT_CALCULATED"
    else:
        result = state.get("agent_result", {})
        status = state.get("status", "FAILED")
        calculation_scope_status = state.get(
            "calculation_scope_status",
            "FAILED_CLOSED",
        )
        volatility_calculation_status = state.get(
            "volatility_calculation_status",
            "CALCULATION_ABSTENTION",
        )
        model_status = state.get("model_status", "NOT_CALCULATED")

    return {
        "status": status,
        "result": result,
        "calculation_scope_status": calculation_scope_status,
        "volatility_calculation_status": volatility_calculation_status,
        "model_status": model_status,
        "market_retrieval_status": "NO_MARKET_RETRIEVAL_PERFORMED",
        "greeks_validation_status": "NO_GREEKS_VALIDATION_PERFORMED",
        "strategy_decision_status": "NO_STRATEGY_DECISION_PERFORMED",
        "risk_validation_status": "NO_RISK_VALIDATION_PERFORMED",
        "trade_plan_status": "NO_TRADE_PLAN_CREATED",
        "portfolio_validation_status": "NO_PORTFOLIO_VALIDATION_PERFORMED",
        "mutation_status": "NO_MUTATION_PERFORMED",
        "execution_status": "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
    }


builder = StateGraph(VolatilityGraphState)

builder.add_node("validate_request", validate_request)
builder.add_node("calculate_admitted_volatility", calculate_admitted_volatility)
builder.add_node("format_result", format_result)

builder.add_edge(START, "validate_request")
builder.add_conditional_edges(
    "validate_request",
    route_after_validation,
    {
        "calculate_admitted_volatility": "calculate_admitted_volatility",
        "format_result": "format_result",
    },
)
builder.add_edge("calculate_admitted_volatility", "format_result")
builder.add_edge("format_result", END)

graph = builder.compile()

__all__ = ["VolatilityGraphState", "graph"]
