"""LangGraph Studio adapter for source-grounded education."""

from typing import Any, Literal, TypedDict

from langgraph.graph import END, START, StateGraph

from ai_option_runtime.retrieval_factory import build_retrieval_pipeline

from ai_option_runtime.agents.learning import LearningAgent
from ai_option_runtime.agents.models import AgentTask


class LearningGraphState(TypedDict, total=False):
    """State exchanged by the governed Learning Agent graph."""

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
    education_scope_status: str
    learning_status: str
    learning_mode: str
    session_state_change: str
    recommendation_status: str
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


# Learning may read the approved local corpus but remains education-only. It
# cannot recommend a trade, alter a learner profile, plan, mutate, or execute.
retrieval_pipeline = build_retrieval_pipeline(tenant_id="tenant-a")
learning_agent = LearningAgent(retrieval=retrieval_pipeline)


def validate_request(state: LearningGraphState) -> dict[str, Any]:
    """Validate and normalize the Learning AgentTask supplied via Studio."""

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
    state: LearningGraphState,
) -> Literal["create_grounded_learning", "format_result"]:
    """Route valid tasks to Learning and invalid tasks to final formatting."""

    if state.get("validation_status") == "VALID":
        return "create_grounded_learning"

    return "format_result"


def create_grounded_learning(
    state: LearningGraphState,
) -> dict[str, Any]:
    """Create cited education without advice, writes, or execution."""

    try:
        task = AgentTask.model_validate(state["normalized_task"])
        result = learning_agent.execute(task)

        return {
            "agent_result": _serialize(result),
            "status": result.status.value.upper(),
            "education_scope_status": "EDUCATION_ONLY",
            "learning_status": str(
                result.data.get("learning_status", "LEARNING_ABSTENTION")
            ),
            "learning_mode": str(result.data.get("mode", task.operation)),
        }

    except Exception as exc:
        return {
            "agent_result": {
                "error_type": type(exc).__name__,
                "message": str(exc),
            },
            "status": "FAILED",
            "education_scope_status": "FAILED_CLOSED",
            "learning_status": "LEARNING_ABSTENTION",
            "learning_mode": "NOT_ASSESSED",
        }


def format_result(state: LearningGraphState) -> dict[str, Any]:
    """Return a stable education-only, non-mutating, non-executing result."""

    if state.get("validation_status") == "INVALID":
        result = {
            "error_type": "INVALID_AGENT_TASK",
            "message": state.get(
                "validation_error",
                "AgentTask validation failed",
            ),
        }
        status = "REJECTED"
        education_scope_status = "NOT_ASSESSED"
        learning_status = "LEARNING_ABSTENTION"
        learning_mode = "NOT_ASSESSED"
    else:
        result = state.get("agent_result", {})
        status = state.get("status", "FAILED")
        education_scope_status = state.get(
            "education_scope_status",
            "FAILED_CLOSED",
        )
        learning_status = state.get(
            "learning_status",
            "LEARNING_ABSTENTION",
        )
        learning_mode = state.get("learning_mode", "NOT_ASSESSED")

    return {
        "status": status,
        "result": result,
        "education_scope_status": education_scope_status,
        "learning_status": learning_status,
        "learning_mode": learning_mode,
        "session_state_change": "NONE",
        "recommendation_status": "NOT_PERFORMED",
        "planning_status": "NOT_PERFORMED",
        "portfolio_mutation_status": "NOT_PERFORMED",
        "mutation_status": "NO_MUTATION_PERFORMED",
        "execution_status": "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
    }


builder = StateGraph(LearningGraphState)

builder.add_node("validate_request", validate_request)
builder.add_node("create_grounded_learning", create_grounded_learning)
builder.add_node("format_result", format_result)

builder.add_edge(START, "validate_request")
builder.add_conditional_edges(
    "validate_request",
    route_after_validation,
    {
        "create_grounded_learning": "create_grounded_learning",
        "format_result": "format_result",
    },
)
builder.add_edge("create_grounded_learning", "format_result")
builder.add_edge("format_result", END)

graph = builder.compile()

__all__ = ["LearningGraphState", "graph"]
