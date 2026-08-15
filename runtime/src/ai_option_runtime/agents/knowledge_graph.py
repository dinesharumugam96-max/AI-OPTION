"""LangGraph Studio adapter for AGT-KNW-001."""

from typing import Any, Literal, TypedDict

from langgraph.graph import END, START, StateGraph

from ai_option_runtime.retrieval_factory import build_retrieval_pipeline

from ai_option_runtime.agents.knowledge import KnowledgeAgent
from ai_option_runtime.agents.models import AgentTask


class KnowledgeGraphState(TypedDict, total=False):
    """State exchanged by the Knowledge Agent Studio graph."""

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
    mutation_status: str
    execution_status: str


def _serialize(value: Any) -> dict[str, Any]:
    """Convert an AgentRuntime output into Studio-compatible JSON."""

    if hasattr(value, "model_dump"):
        return value.model_dump(mode="json")

    if isinstance(value, dict):
        return value

    if hasattr(value, "__dict__"):
        return dict(value.__dict__)

    return {"value": str(value)}


# Build the approved local retrieval pipeline and inject it into the governed
# Knowledge Agent runtime. Records and Studio tasks must use the same tenant.
retrieval_pipeline = build_retrieval_pipeline(
    tenant_id="tenant-a",
)

knowledge_agent = KnowledgeAgent(
    retrieval=retrieval_pipeline,
)


def validate_request(
    state: KnowledgeGraphState,
) -> dict[str, Any]:
    """Validate and normalize the AgentTask supplied through Studio."""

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
    state: KnowledgeGraphState,
) -> Literal["retrieve_approved_knowledge", "format_result"]:
    """Route valid tasks to retrieval and invalid tasks to final formatting."""

    if state.get("validation_status") == "VALID":
        return "retrieve_approved_knowledge"

    return "format_result"


def retrieve_approved_knowledge(
    state: KnowledgeGraphState,
) -> dict[str, Any]:
    """Execute governed, tenant-scoped retrieval for a validated task."""

    try:
        task = AgentTask.model_validate(state["normalized_task"])

        # execute() enforces recipient, operation, lifecycle, authority, prompt,
        # tracing, audit and fail-closed error handling before calling handle().
        result = knowledge_agent.execute(task)

        return {
            "agent_result": _serialize(result),
            "status": result.status.value.upper(),
        }

    except Exception as exc:
        # This boundary covers adapter-level failures. AgentRuntime.execute()
        # converts governed runtime failures into structured AgentResult values.
        return {
            "agent_result": {
                "error_type": type(exc).__name__,
                "message": str(exc),
            },
            "status": "FAILED",
        }


def format_result(
    state: KnowledgeGraphState,
) -> dict[str, Any]:
    """Return a stable, non-mutating and non-executing Studio result."""

    if state.get("validation_status") == "INVALID":
        result = {
            "error_type": "INVALID_AGENT_TASK",
            "message": state.get(
                "validation_error",
                "AgentTask validation failed",
            ),
        }
        status = "REJECTED"
    else:
        result = state.get("agent_result", {})
        status = state.get("status", "FAILED")

    return {
        "status": status,
        "result": result,
        "mutation_status": "NO_MUTATION_PERFORMED",
        "execution_status": "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
    }


builder = StateGraph(KnowledgeGraphState)

builder.add_node("validate_request", validate_request)
builder.add_node(
    "retrieve_approved_knowledge",
    retrieve_approved_knowledge,
)
builder.add_node("format_result", format_result)

builder.add_edge(START, "validate_request")

builder.add_conditional_edges(
    "validate_request",
    route_after_validation,
    {
        "retrieve_approved_knowledge": "retrieve_approved_knowledge",
        "format_result": "format_result",
    },
)

builder.add_edge("retrieve_approved_knowledge", "format_result")
builder.add_edge("format_result", END)

graph = builder.compile()
