"""Privacy-safe observability records for the governed chat Copilot graph."""

from hashlib import sha256
from typing import Any, Mapping

from langchain_core.runnables import RunnableConfig


GRAPH_NAME = "ai_trading_copilot"
TRACE_SCHEMA_VERSION = "1.0.0"
SAFETY_VALUES = {
    "broker_transmission_status": "NOT_SENT_TO_BROKER",
    "real_order_status": "NOT_CREATED",
    "real_portfolio_mutation_status": "NOT_PERFORMED",
    "mutation_status": "NO_REAL_MUTATION_PERFORMED",
    "execution_status": "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
}


def _text(value: Any) -> str:
    content = getattr(value, "content", value)
    if isinstance(content, str):
        return content.strip()
    if isinstance(content, list):
        return " ".join(
            str(block.get("text", "")).strip()
            for block in content
            if isinstance(block, dict) and block.get("text")
        ).strip()
    if isinstance(content, dict):
        return str(content.get("content", "")).strip()
    return str(content).strip()


def _fingerprint(state: Mapping[str, Any]) -> str:
    messages = state.get("messages", [])
    latest = _text(messages[-1]) if messages else ""
    values = (
        str(state.get("tenant_id", "tenant-a")),
        str(state.get("experiment_id", "P7-EXP-001")),
        str(state.get("experiment_version", "1.0.0")),
        latest,
    )
    return sha256("|".join(values).encode("utf-8")).hexdigest()


def _thread_hash(config: RunnableConfig | None) -> str | None:
    if not config:
        return None
    thread_id = config.get("configurable", {}).get("thread_id")
    if thread_id is None:
        return None
    return sha256(str(thread_id).encode("utf-8")).hexdigest()[:16]


def _attach_langsmith(
    *,
    tags: list[str],
    metadata: dict[str, Any],
    event: dict[str, Any],
) -> str:
    """Attach metadata when LangSmith is active; remain optional otherwise."""

    try:
        from langsmith.run_helpers import get_current_run_tree

        run_tree = get_current_run_tree()
        if run_tree is None:
            return "LOCAL_ONLY"
        run_tree.add_tags(tags)
        run_tree.add_metadata(metadata)
        run_tree.add_event(event)
        return "ATTACHED"
    except (AttributeError, ImportError, RuntimeError, TypeError, ValueError):
        return "LOCAL_ONLY"


def initialize_observability(
    state: Mapping[str, Any],
    config: RunnableConfig | None = None,
) -> dict[str, Any]:
    """Create stable correlation metadata without recording message content."""

    fingerprint = _fingerprint(state)
    short = fingerprint[:16]
    trace_context = {
        "trace_id": f"trace-chat-{short}",
        "correlation_id": f"corr-chat-{short}",
        "run_id": f"run-chat-{short}",
        "request_fingerprint": fingerprint,
        "thread_id_hash": _thread_hash(config),
        "graph_name": GRAPH_NAME,
        "trace_schema_version": TRACE_SCHEMA_VERSION,
        "privacy_status": "CONTENT_HASH_ONLY",
    }
    tags = [
        "ai-trading-copilot",
        "governed",
        "simulation-only",
        "no-execution",
    ]
    metadata = {
        "trace_id": trace_context["trace_id"],
        "correlation_id": trace_context["correlation_id"],
        "graph_name": GRAPH_NAME,
        "privacy_status": "CONTENT_HASH_ONLY",
        "trace_schema_version": TRACE_SCHEMA_VERSION,
    }
    integration_status = _attach_langsmith(
        tags=tags,
        metadata=metadata,
        event={"name": "copilot.trace.initialized"},
    )
    return {
        "trace_context": trace_context,
        "trace_tags": tags,
        "audit_events": [],
        "trace_summary": {},
        "langsmith_trace": {
            "integration_status": integration_status,
            "run_name": GRAPH_NAME,
            "tags": tags,
            "metadata": metadata,
        },
        "observability_status": "STARTED",
    }


def _audit_events(state: Mapping[str, Any]) -> list[dict[str, Any]]:
    stages = (
        ("request_validation", state.get("chat_validation_status", "NOT_RUN")),
        ("intent_classification", state.get("intent_status", "NOT_RUN")),
        ("chief_task", state.get("chat_task_status", "NOT_RUN")),
        ("source_validation", state.get("source_validation_status", "NOT_RUN")),
        (
            "response_generation",
            state.get("response_generation_status", "NOT_RUN"),
        ),
        ("response_audit", state.get("response_audit_status", "NOT_RUN")),
        ("chat_audit", state.get("chat_audit_status", "NOT_RUN")),
        ("final_response", state.get("status", "NOT_RUN")),
    )
    events = []
    for sequence, (stage, status) in enumerate(stages, start=1):
        events.append(
            {
                "sequence": sequence,
                "stage": stage,
                "status": str(status),
                "outcome": "FAILED"
                if status in {"INVALID", "FAILED", "REJECTED"}
                else "SKIPPED"
                if status in {"NOT_REQUIRED", "NOT_RUN", "PENDING"}
                else "PASS",
            }
        )
    return events


def finalize_observability(
    state: Mapping[str, Any],
    config: RunnableConfig | None = None,
) -> dict[str, Any]:
    """Produce a compact audit timeline and attach its summary to LangSmith."""

    del config
    events = _audit_events(state)
    failed = next(
        (event["stage"] for event in events if event["outcome"] == "FAILED"),
        None,
    )
    skipped = [
        event["stage"] for event in events if event["outcome"] == "SKIPPED"
    ]
    safety = {
        key: state.get(key) == value for key, value in SAFETY_VALUES.items()
    }
    if failed is None and not all(safety.values()):
        failed = "safety_invariants"
    final_status = str(state.get("status", "REJECTED"))
    observability_status = (
        "COMPLETE"
        if final_status == "COMPLETE" and all(safety.values())
        else "FAILED_CLOSED"
    )
    summary = {
        "outcome": final_status,
        "intent": str(state.get("chat_intent", "NOT_CLASSIFIED")),
        "workflow_executed": state.get("chat_task_status")
        in {
            "BUILT",
            "BUILT_EDUCATIONAL",
            "BUILT_MARKET_CHART",
            "BUILT_PROFESSIONAL_ANALYSIS",
            "BUILT_EXPIRY_DECISION",
        },
        "workflow_kind": (
            "EXPIRY_DECISION"
            if state.get("chat_task_status") == "BUILT_EXPIRY_DECISION"
            else "PROFESSIONAL_ANALYSIS"
            if state.get("chat_task_status") == "BUILT_PROFESSIONAL_ANALYSIS"
            else "MARKET_CHARTING"
            if state.get("chat_task_status") == "BUILT_MARKET_CHART"
            else "EDUCATIONAL"
            if state.get("chat_task_status") == "BUILT_EDUCATIONAL"
            else "SIMULATION"
            if state.get("chat_task_status") == "BUILT"
            else "NONE"
        ),
        "event_count": len(events),
        "passed_event_count": sum(
            event["outcome"] == "PASS" for event in events
        ),
        "failed_stage": failed,
        "skipped_stages": skipped,
        "safety_invariants": safety,
        "privacy_status": "CONTENT_HASH_ONLY",
    }
    tags = list(state.get("trace_tags", []))
    intent_tag = f"intent:{summary['intent'].lower()}"
    outcome_tag = f"outcome:{final_status.lower()}"
    tags = list(dict.fromkeys([*tags, intent_tag, outcome_tag]))
    trace_context = state.get("trace_context", {})
    metadata = {
        "trace_id": trace_context.get("trace_id"),
        "correlation_id": trace_context.get("correlation_id"),
        "graph_name": GRAPH_NAME,
        "intent": summary["intent"],
        "outcome": final_status,
        "workflow_executed": summary["workflow_executed"],
        "failed_stage": failed,
        "privacy_status": "CONTENT_HASH_ONLY",
        "trace_schema_version": TRACE_SCHEMA_VERSION,
    }
    integration_status = _attach_langsmith(
        tags=tags,
        metadata=metadata,
        event={
            "name": "copilot.trace.finalized",
            "outcome": final_status,
            "failed_stage": failed,
        },
    )
    return {
        "audit_events": events,
        "trace_tags": tags,
        "trace_summary": summary,
        "langsmith_trace": {
            "integration_status": integration_status,
            "run_name": GRAPH_NAME,
            "tags": tags,
            "metadata": metadata,
        },
        "observability_status": observability_status,
    }


__all__ = [
    "GRAPH_NAME",
    "SAFETY_VALUES",
    "TRACE_SCHEMA_VERSION",
    "finalize_observability",
    "initialize_observability",
]
