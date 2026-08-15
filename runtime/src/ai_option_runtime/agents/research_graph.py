"""LangGraph Studio adapter for allowlisted external research."""

from hashlib import sha256
from typing import Any, Literal, TypedDict

from langgraph.graph import END, START, StateGraph

from ai_option_runtime.agents.models import AgentTask, ResearchRecord
from ai_option_runtime.agents.research import ResearchAgent, StaticResearchProvider


class ResearchGraphState(TypedDict, total=False):
    """State exchanged by the governed Research Agent graph."""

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
    research_scope_status: str
    research_status: str
    source_trust_status: str
    recommendation_status: str
    risk_status: str
    planning_status: str
    portfolio_mutation_status: str
    external_write_status: str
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


# Studio uses deterministic offline records so source/domain admission can be
# inspected without performing network access or treating sources as trusted.
research_provider = StaticResearchProvider(
    (
        ResearchRecord(
            source_id="exchange",
            uri="https://example.test/options/memo",
            title="Options market memo",
            excerpt="Options market structure and volatility update",
            retrieved_at="2026-08-15T08:00:00Z",
            content_hash=sha256(b"exchange-options-market-memo").hexdigest(),
        ),
        ResearchRecord(
            source_id="regulator",
            uri="https://regulator.test/options/risk",
            title="Options risk bulletin",
            excerpt="Options market risk controls update",
            retrieved_at="2026-08-15T08:00:00Z",
            content_hash=sha256(b"regulator-options-risk-bulletin").hexdigest(),
        ),
        ResearchRecord(
            source_id="commentary",
            uri="https://untrusted.test/options/opinion",
            title="Options market opinion",
            excerpt="Unverified options market commentary",
            retrieved_at="2026-08-15T08:00:00Z",
            content_hash=sha256(b"untrusted-options-market-opinion").hexdigest(),
        ),
    )
)
research_agent = ResearchAgent(provider=research_provider)


def validate_request(state: ResearchGraphState) -> dict[str, Any]:
    """Validate and normalize the Research AgentTask supplied via Studio."""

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
    state: ResearchGraphState,
) -> Literal["research_allowlisted_sources", "format_result"]:
    """Route valid tasks to Research and invalid tasks to formatting."""

    if state.get("validation_status") == "VALID":
        return "research_allowlisted_sources"

    return "format_result"


def research_allowlisted_sources(
    state: ResearchGraphState,
) -> dict[str, Any]:
    """Search admitted sources while treating all external content as data."""

    try:
        task = AgentTask.model_validate(state["normalized_task"])
        result = research_agent.execute(task)

        return {
            "agent_result": _serialize(result),
            "status": result.status.value.upper(),
            "research_scope_status": "AUTHORIZED_EXTERNAL_RESEARCH_ONLY",
            "research_status": str(
                result.data.get("research_status", "RESEARCH_ABSTENTION")
            ),
            "source_trust_status": "UNTRUSTED_EXTERNAL_DATA"
            if result.data.get("records")
            else "NOT_ADMITTED",
        }

    except Exception as exc:
        return {
            "agent_result": {
                "error_type": type(exc).__name__,
                "message": str(exc),
            },
            "status": "FAILED",
            "research_scope_status": "FAILED_CLOSED",
            "research_status": "RESEARCH_ABSTENTION",
            "source_trust_status": "NOT_ADMITTED",
        }


def format_result(state: ResearchGraphState) -> dict[str, Any]:
    """Return stable research-only output with every action boundary closed."""

    if state.get("validation_status") == "INVALID":
        result = {
            "error_type": "INVALID_AGENT_TASK",
            "message": state.get(
                "validation_error",
                "AgentTask validation failed",
            ),
        }
        status = "REJECTED"
        research_scope_status = "NOT_ASSESSED"
        research_status = "RESEARCH_ABSTENTION"
        source_trust_status = "NOT_ADMITTED"
    else:
        result = state.get("agent_result", {})
        status = state.get("status", "FAILED")
        research_scope_status = state.get(
            "research_scope_status",
            "FAILED_CLOSED",
        )
        research_status = state.get(
            "research_status",
            "RESEARCH_ABSTENTION",
        )
        source_trust_status = state.get(
            "source_trust_status",
            "NOT_ADMITTED",
        )

    return {
        "status": status,
        "result": result,
        "research_scope_status": research_scope_status,
        "research_status": research_status,
        "source_trust_status": source_trust_status,
        "recommendation_status": "NOT_PERFORMED",
        "risk_status": "NOT_VALIDATED",
        "planning_status": "NOT_PERFORMED",
        "portfolio_mutation_status": "NOT_PERFORMED",
        "external_write_status": "NOT_PERFORMED",
        "mutation_status": "NO_MUTATION_PERFORMED",
        "execution_status": "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
    }


builder = StateGraph(ResearchGraphState)

builder.add_node("validate_request", validate_request)
builder.add_node("research_allowlisted_sources", research_allowlisted_sources)
builder.add_node("format_result", format_result)

builder.add_edge(START, "validate_request")
builder.add_conditional_edges(
    "validate_request",
    route_after_validation,
    {
        "research_allowlisted_sources": "research_allowlisted_sources",
        "format_result": "format_result",
    },
)
builder.add_edge("research_allowlisted_sources", "format_result")
builder.add_edge("format_result", END)

graph = builder.compile()

__all__ = ["ResearchGraphState", "graph"]
