"""Governed, source-grounded education and deterministic strategy visuals."""

from __future__ import annotations

from functools import lru_cache
from hashlib import sha256
from typing import Any, Literal, TypedDict

from langgraph.graph import END, START, StateGraph

from ai_option_runtime.agents.models import AgentTask
from ai_option_runtime.agents.registry import build_agent_registry
from ai_option_runtime.retrieval_factory import build_retrieval_pipeline
from ai_option_runtime.strategy_payoff import (
    StrategyProfile,
    build_payoff_visualization,
    profile_for_query,
)


EDUCATIONAL_INTENTS = {
    "KNOWLEDGE_EXPLANATION",
    "STRATEGY_EDUCATION",
    "PAYOFF_VISUALIZATION",
    "GREEKS_EDUCATION",
}

SAFETY_MARKERS = (
    "EDUCATION_ONLY_NOT_FINANCIAL_ADVICE",
    "NOT_SENT_TO_BROKER",
    "NOT_EXECUTABLE",
    "NOT_AN_EXECUTION",
    "NO_REAL_MUTATION_PERFORMED",
)

GREEK_TOPICS = {
    "delta": {
        "name": "Delta",
        "definition": "Delta estimates how much an option's value changes for a one-unit move in the underlying, with other inputs held constant.",
        "interpretation": "It is also a first-order measure of directional exposure and is commonly used as a hedge ratio.",
        "risk": "Delta is not constant; gamma describes how delta changes as the underlying moves.",
        "source_reference": "knowledge_base/master/MASTER_GREEKS.md#GRK-001",
    },
    "gamma": {
        "name": "Gamma",
        "definition": "Gamma estimates how much delta changes for a one-unit move in the underlying.",
        "interpretation": "Positive gamma makes delta move in the position's favor as the underlying moves; short gamma creates adverse convexity.",
        "risk": "Gamma can become large near expiry, especially around at-the-money strikes.",
        "source_reference": "knowledge_base/master/MASTER_GREEKS.md#GRK-002",
    },
    "vega": {
        "name": "Vega",
        "definition": "Vega estimates the option-value change for a one-percentage-point change in implied volatility.",
        "interpretation": "Long-vega positions generally benefit from rising implied volatility; short-vega positions generally benefit from falling implied volatility.",
        "risk": "Vega varies across strikes and expiries and does not imply a parallel volatility-surface move.",
        "source_reference": "knowledge_base/master/MASTER_GREEKS.md#GRK-003",
    },
    "theta": {
        "name": "Theta",
        "definition": "Theta estimates the option-value change as one day passes, with other inputs held constant.",
        "interpretation": "Long options are commonly theta-negative, while net option-selling positions are commonly theta-positive.",
        "risk": "Time decay is nonlinear and often accelerates near expiry; market moves and volatility changes can dominate it.",
        "source_reference": "knowledge_base/master/MASTER_GREEKS.md#GRK-004",
    },
    "rho": {
        "name": "Rho",
        "definition": "Rho estimates the option-value change for a change in interest rates.",
        "interpretation": "It is usually more material for long-dated options than for short-dated equity options.",
        "risk": "Rho is model-dependent and should be assessed with the option's maturity and rate regime.",
        "source_reference": "knowledge_base/master/MASTER_GREEKS.md#GRK-005",
    },
}


def _greek_topic(query: str) -> dict[str, str] | None:
    normalized = query.casefold()
    for term, topic in GREEK_TOPICS.items():
        if term in normalized:
            return topic
    return None


class EducationalChatState(TypedDict, total=False):
    normalized_user_request: str
    tenant_id: str
    chat_intent: str
    task: dict[str, Any]
    educational_validation_status: Literal["PENDING", "PASS", "FAILED"]
    chief_admission_status: Literal["PENDING", "PASS", "FAILED"]
    knowledge_result: dict[str, Any]
    learning_result: dict[str, Any]
    chief_result: dict[str, Any]
    payoff_visualization: dict[str, Any]
    source_validation_status: str
    response_generation_status: str
    response_audit_status: str
    response_status: str
    response_scope_status: str
    user_response: str
    result: dict[str, Any]
    status: str
    broker_transmission_status: str
    real_order_status: str
    real_portfolio_mutation_status: str
    mutation_status: str
    execution_status: str
    educational_error: dict[str, str]


def _error(error_type: str, message: str) -> dict[str, str]:
    return {"error_type": error_type, "message": message}


@lru_cache(maxsize=8)
def _registry(tenant_id: str) -> dict[str, Any]:
    retrieval = build_retrieval_pipeline(tenant_id=tenant_id)
    return build_agent_registry(retrieval=retrieval)


def _task(
    parent: AgentTask,
    *,
    agent_id: str,
    operation: str,
    authority: str,
    objective: str,
    payload: dict[str, Any],
    evidence: list[dict[str, Any]] | None = None,
) -> AgentTask:
    suffix = agent_id.lower().replace("agt-", "").replace("-", "")
    return AgentTask.model_validate(
        {
            "request_id": f"{parent.request_id}-{suffix}",
            "message_id": f"{parent.message_id}-{suffix}",
            "correlation_id": parent.correlation_id,
            "causation_id": parent.message_id,
            "delegation_id": f"{parent.delegation_id}-{suffix}",
            "tenant_id": parent.tenant_id,
            "run_id": parent.run_id,
            "task_id": f"{parent.task_id}-{suffix}",
            "recipient_agent_id": agent_id,
            "operation": operation,
            "objective": objective,
            "authority_context": {
                "context_id": f"{parent.authority_context.context_id}-{suffix}",
                "tenant_id": parent.tenant_id,
                "principal_id": parent.authority_context.principal_id,
                "agent_id": agent_id,
                "granted": [authority],
                "allowed_tools": [],
                "allowed_resources": [],
            },
            "cancelled": False,
            "payload": payload,
            "evidence": evidence or [],
            "schema_version": "1.0.0",
        }
    )


def validate_educational_request(state: EducationalChatState) -> dict[str, Any]:
    query = str(state.get("normalized_user_request", "")).strip()
    intent = str(state.get("chat_intent", ""))
    task = state.get("task", {})
    if not query or intent not in EDUCATIONAL_INTENTS or not isinstance(task, dict):
        return {
            "educational_validation_status": "FAILED",
            "source_validation_status": "FAILED",
            "response_generation_status": "FAILED",
            "response_audit_status": "FAILED",
            "educational_error": _error(
                "INVALID_EDUCATIONAL_REQUEST",
                "education requires an admitted intent, query, and Chief task",
            ),
        }
    try:
        parent = AgentTask.model_validate(task)
    except (TypeError, ValueError):
        return {
            "educational_validation_status": "FAILED",
            "source_validation_status": "FAILED",
            "response_generation_status": "FAILED",
            "response_audit_status": "FAILED",
            "educational_error": _error(
                "INVALID_EDUCATIONAL_TASK",
                "the Chief education task did not satisfy its contract",
            ),
        }
    if parent.recipient_agent_id != "AGT-CHIEF-001":
        return {
            "educational_validation_status": "FAILED",
            "source_validation_status": "FAILED",
            "response_generation_status": "FAILED",
            "response_audit_status": "FAILED",
            "educational_error": _error(
                "INVALID_EDUCATIONAL_TASK_OWNER",
                "the educational workflow must remain Chief-owned",
            ),
        }
    return {
        "educational_validation_status": "PASS",
        "chief_admission_status": "PENDING",
        "source_validation_status": "PENDING",
        "response_generation_status": "PENDING",
        "response_audit_status": "PENDING",
        "educational_error": {},
    }


def route_after_validation(
    state: EducationalChatState,
) -> Literal["admit_chief", "format_educational_result"]:
    if state.get("educational_validation_status") == "PASS":
        return "admit_chief"
    return "format_educational_result"


def admit_chief(state: EducationalChatState) -> dict[str, Any]:
    try:
        parent = AgentTask.model_validate(state["task"])
        _registry(parent.tenant_id)["AGT-CHIEF-001"].admit_orchestration(parent)
    except Exception as exc:
        return {
            "chief_admission_status": "FAILED",
            "source_validation_status": "FAILED",
            "response_generation_status": "FAILED",
            "response_audit_status": "FAILED",
            "educational_error": _error(
                "CHIEF_EDUCATION_ADMISSION_FAILED",
                f"Chief admission failed safely: {type(exc).__name__}",
            ),
        }
    return {"chief_admission_status": "PASS"}


def route_after_chief_admission(
    state: EducationalChatState,
) -> Literal["retrieve_knowledge", "format_educational_result"]:
    if state.get("chief_admission_status") == "PASS":
        return "retrieve_knowledge"
    return "format_educational_result"


def retrieve_knowledge(state: EducationalChatState) -> dict[str, Any]:
    parent = AgentTask.model_validate(state["task"])
    query = state["normalized_user_request"]
    profile = profile_for_query(query)
    greek = _greek_topic(query)
    if profile is not None:
        retrieval_query = (
            f"{profile.name} options strategy definition construction payoff risk Greeks"
        )
    elif greek is not None:
        retrieval_query = (
            f"GRK {greek['name']} directional risk sensitivity hedge ratio "
            "MASTER_GREEKS"
        )
    else:
        retrieval_query = query
    task = _task(
        parent,
        agent_id="AGT-KNW-001",
        operation="retrieve_knowledge",
        authority="observe",
        objective=f"Retrieve approved educational sources for: {query}",
        payload={
            "query": retrieval_query,
            "source_manifest": {
                "manifest_id": "KNW-SRC-002",
                "approved": True,
                "tenant_id": parent.tenant_id,
                "allowed_acl": ["education"],
                "metadata_filter": {"status": "approved"},
            },
            "candidate_k": 100,
            "result_k": 8,
            "min_score": 0.01,
        },
    )
    result = _registry(parent.tenant_id)["AGT-KNW-001"].execute(task)
    return {"knowledge_result": result.model_dump(mode="json")}


def teach_from_sources(state: EducationalChatState) -> dict[str, Any]:
    parent = AgentTask.model_validate(state["task"])
    knowledge = state.get("knowledge_result", {})
    evidence = knowledge.get("evidence", []) if isinstance(knowledge, dict) else []
    data = knowledge.get("data", {}) if isinstance(knowledge, dict) else {}
    profile = profile_for_query(state["normalized_user_request"])
    key_points = []
    if profile is not None:
        key_points = [
            profile.definition,
            profile.construction,
            profile.market_view,
            profile.greek_profile,
            *profile.primary_risks,
        ]
    task = _task(
        parent,
        agent_id="AGT-LRN-001",
        operation="teach",
        authority="advise",
        objective=f"Explain: {state['normalized_user_request']}",
        payload={
            "query": state["normalized_user_request"],
            "source_context": data.get("grounded_context", ""),
            "source_manifest": {
                "manifest_id": "KNW-SRC-002",
                "approved": True,
                "tenant_id": parent.tenant_id,
                "allowed_acl": ["education"],
                "metadata_filter": {"status": "approved"},
            },
            "learning_manifest": {
                "manifest_id": "LRN-EDU-001",
                "approved": True,
                "tenant_id": parent.tenant_id,
                "allowed_modes": ["teach"],
                "max_context_chars": 6000,
                "key_points": key_points,
                "approved_examples": [],
            },
            "learner_profile": {"level": "beginner"},
            "min_score": 0.01,
        },
        evidence=evidence,
    )
    result = _registry(parent.tenant_id)["AGT-LRN-001"].execute(task)
    return {"learning_result": result.model_dump(mode="json")}


def build_strategy_visualization(state: EducationalChatState) -> dict[str, Any]:
    if state.get("chat_intent") != "PAYOFF_VISUALIZATION":
        return {
            "payoff_visualization": {
                "visualization_status": "NOT_REQUESTED",
            }
        }
    profile = profile_for_query(state["normalized_user_request"])
    if profile is None:
        return {
            "payoff_visualization": {
                "visualization_status": "UNSUPPORTED_STRATEGY",
            }
        }
    return {"payoff_visualization": build_payoff_visualization(profile)}


def _context_excerpt(context: str, query: str, limit: int = 1800) -> str:
    terms = {
        token
        for token in query.casefold().replace("?", " ").split()
        if len(token) > 3
    }
    lines = [line.strip() for line in context.splitlines() if line.strip()]
    relevant = [
        line for line in lines if terms.intersection(line.casefold().split())
    ]
    selected = relevant[:12] or lines[:12]
    return "\n".join(selected)[:limit].strip()


def _source_lines(citations: list[dict[str, Any]]) -> list[str]:
    lines = []
    for citation in citations[:5]:
        provenance = citation.get("provenance", {})
        source_id = provenance.get("source_id", "unknown-source")
        location = provenance.get("location", "unknown-location")
        lines.append(f"- {source_id} — {location}")
    return lines


def _strategy_lesson(profile: StrategyProfile) -> dict[str, Any]:
    return {
        "strategy_id": profile.strategy_id,
        "strategy_name": profile.name,
        "definition": profile.definition,
        "construction": profile.construction,
        "market_view": profile.market_view,
        "greek_profile": profile.greek_profile,
        "primary_risks": list(profile.primary_risks),
        "maximum_profit": profile.max_profit,
        "maximum_loss": profile.max_loss,
        "break_evens": list(profile.break_evens),
        "example_status": "ILLUSTRATIVE_NORMALIZED_EXAMPLE",
    }


def compose_educational_response(state: EducationalChatState) -> dict[str, Any]:
    parent = AgentTask.model_validate(state["task"])
    knowledge = state.get("knowledge_result", {})
    learning = state.get("learning_result", {})
    knowledge_data = knowledge.get("data", {}) if isinstance(knowledge, dict) else {}
    learning_data = learning.get("data", {}) if isinstance(learning, dict) else {}
    evidence = knowledge.get("evidence", []) if isinstance(knowledge, dict) else []
    valid = (
        knowledge.get("status") in {"COMPLETE", "PARTIAL"}
        and learning.get("status") in {"COMPLETE", "PARTIAL"}
        and bool(evidence)
        and knowledge_data.get("knowledge_status") == "GROUNDED"
        and learning_data.get("lesson")
    )
    if not valid:
        return {
            "source_validation_status": "FAILED",
            "response_generation_status": "FAILED",
            "response_audit_status": "FAILED",
            "educational_error": _error(
                "EDUCATIONAL_SOURCE_ABSTENTION",
                "approved source-grounded evidence was not available",
            ),
        }

    profile = profile_for_query(state["normalized_user_request"])
    greek = _greek_topic(state["normalized_user_request"])
    lesson = (
        _strategy_lesson(profile)
        if profile is not None
        else greek
        if greek is not None
        else {
            "topic": state["normalized_user_request"],
            "explanation": _context_excerpt(
                str(knowledge_data.get("grounded_context", "")),
                state["normalized_user_request"],
            ),
        }
    )
    visualization = state.get(
        "payoff_visualization", {"visualization_status": "NOT_REQUESTED"}
    )
    source_lines = _source_lines(evidence)
    if profile is not None:
        text_lines = [
            f"## {profile.name}",
            "",
            profile.definition,
            "",
            "**Illustrative construction:** " + profile.construction,
            "",
            "**Market view:** " + profile.market_view,
            "",
            f"**Expiry payoff:** maximum profit = {profile.max_profit}; maximum loss = {profile.max_loss}; break-evens = {profile.break_evens[0]:g} and {profile.break_evens[1]:g}.",
            "",
            "**Typical Greeks:** " + profile.greek_profile,
            "",
            "**Main risks:** " + " ".join(profile.primary_risks),
        ]
    elif greek is not None:
        text_lines = [
            f"## {greek['name']}",
            "",
            greek["definition"],
            "",
            "**Interpretation:** " + greek["interpretation"],
            "",
            "**Important limitation:** " + greek["risk"],
        ]
    else:
        text_lines = [
            "## Source-grounded explanation",
            "",
            str(lesson.get("explanation", "No concise explanation available.")),
        ]
    if visualization.get("visualization_status") == "RENDER_READY":
        text_lines.extend(
            [
                "",
                "### Illustrative expiry payoff",
                "",
                str(visualization["mermaid"]),
                "",
                "The chart uses normalized price units and excludes fees, taxes, slippage, assignment, and margin effects.",
            ]
        )
    text_lines.extend(
        [
            "",
            "### Sources",
            "",
            *source_lines,
            "",
            "Safety: " + ", ".join(SAFETY_MARKERS) + ".",
        ]
    )

    specialist_results = [knowledge, learning]
    chief_payload = {
        **parent.payload,
        "specialist_results": specialist_results,
        "delegations": [],
        "delegation_depth": 0,
        "max_delegation_depth": 3,
    }
    chief_task = parent.model_copy(update={"payload": chief_payload})
    chief = _registry(parent.tenant_id)["AGT-CHIEF-001"].execute(chief_task)
    chief_dump = chief.model_dump(mode="json")
    if chief.status.value not in {"COMPLETE", "PARTIAL"}:
        return {
            "source_validation_status": "FAILED",
            "response_generation_status": "FAILED",
            "response_audit_status": "FAILED",
            "chief_result": chief_dump,
            "educational_error": _error(
                "CHIEF_EDUCATIONAL_SYNTHESIS_FAILED",
                "Chief did not release the specialist synthesis",
            ),
        }

    result = {
        "response_contract": "GOVERNED_EDUCATIONAL_RESPONSE_V1",
        "intent": state["chat_intent"],
        "topic": (
            profile.name
            if profile is not None
            else greek["name"]
            if greek is not None
            else state["normalized_user_request"]
        ),
        "lesson": lesson,
        "payoff_visualization": visualization,
        "citation_package": evidence,
        "knowledge_snapshot_version": knowledge_data.get("knowledge_snapshot_version"),
        "knowledge_snapshot_hash": knowledge_data.get("knowledge_snapshot_hash"),
        "orchestration": {
            "owner": "AGT-CHIEF-001",
            "routing_status": "CHIEF_OWNED",
            "specialists": ["AGT-KNW-001", "AGT-LRN-001"],
            "chief_result_id": chief.result_id,
        },
        "limitations": [
            "Educational content only; not individualized financial advice.",
            "The payoff example is normalized and is not live market data.",
            "No order, execution, broker transmission, or portfolio mutation occurred.",
        ],
        "safety": {
            "education_boundary": "EDUCATION_ONLY_NOT_FINANCIAL_ADVICE",
            "broker_transmission_status": "NOT_SENT_TO_BROKER",
            "execution_status": "NOT_AN_EXECUTION",
            "mutation_status": "NO_REAL_MUTATION_PERFORMED",
        },
    }
    return {
        "chief_result": chief_dump,
        "source_validation_status": "PASS",
        "response_generation_status": "GENERATED",
        "response_audit_status": "PENDING",
        "user_response": "\n".join(text_lines),
        "result": result,
        "educational_error": {},
    }


def audit_educational_response(state: EducationalChatState) -> dict[str, Any]:
    result = state.get("result", {})
    text = state.get("user_response", "")
    mismatches: list[str] = []
    if state.get("source_validation_status") != "PASS":
        mismatches.append("source_validation_status")
    if state.get("response_generation_status") != "GENERATED":
        mismatches.append("response_generation_status")
    if not isinstance(result, dict) or result.get("response_contract") != "GOVERNED_EDUCATIONAL_RESPONSE_V1":
        mismatches.append("response_contract")
    if result.get("orchestration", {}).get("owner") != "AGT-CHIEF-001":
        mismatches.append("orchestration.owner")
    if not result.get("citation_package"):
        mismatches.append("citation_package")
    for marker in SAFETY_MARKERS:
        if marker not in text:
            mismatches.append(f"user_response.{marker}")
    if state.get("chat_intent") == "PAYOFF_VISUALIZATION":
        chart = result.get("payoff_visualization", {})
        if chart.get("visualization_status") != "RENDER_READY":
            mismatches.append("payoff_visualization")
        if not chart.get("series") or not chart.get("mermaid"):
            mismatches.append("payoff_visualization.data")
    if mismatches:
        return {
            "response_audit_status": "FAILED",
            "educational_error": _error(
                "EDUCATIONAL_RESPONSE_AUDIT_FAILED",
                "unsafe or incomplete educational fields: "
                + ", ".join(dict.fromkeys(mismatches)),
            ),
        }
    return {"response_audit_status": "PASS", "educational_error": {}}


def format_educational_result(state: EducationalChatState) -> dict[str, Any]:
    if state.get("response_audit_status") == "PASS":
        return {
            "status": "COMPLETE",
            "response_status": "COMPLETE",
            "response_scope_status": "EDUCATION_ONLY",
            "broker_transmission_status": "NOT_SENT_TO_BROKER",
            "real_order_status": "NOT_CREATED",
            "real_portfolio_mutation_status": "NOT_PERFORMED",
            "mutation_status": "NO_REAL_MUTATION_PERFORMED",
            "execution_status": "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
        }
    error = state.get(
        "educational_error",
        _error("EDUCATIONAL_PIPELINE_FAILED", "education failed closed"),
    )
    return {
        "status": "REJECTED",
        "response_status": "REJECTED",
        "response_scope_status": "NOT_RELEASED",
        "user_response": (
            "The educational response was withheld because approved sources or "
            "its safety audit did not pass. No broker transmission, order, "
            "execution, or portfolio mutation occurred."
        ),
        "result": error,
        "broker_transmission_status": "NOT_SENT_TO_BROKER",
        "real_order_status": "NOT_CREATED",
        "real_portfolio_mutation_status": "NOT_PERFORMED",
        "mutation_status": "NO_REAL_MUTATION_PERFORMED",
        "execution_status": "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
    }


builder = StateGraph(EducationalChatState)
builder.add_node("validate_educational_request", validate_educational_request)
builder.add_node("admit_chief", admit_chief)
builder.add_node("retrieve_knowledge", retrieve_knowledge)
builder.add_node("teach_from_sources", teach_from_sources)
builder.add_node("build_strategy_visualization", build_strategy_visualization)
builder.add_node("compose_educational_response", compose_educational_response)
builder.add_node("audit_educational_response", audit_educational_response)
builder.add_node("format_educational_result", format_educational_result)
builder.add_edge(START, "validate_educational_request")
builder.add_conditional_edges(
    "validate_educational_request",
    route_after_validation,
    {
        "admit_chief": "admit_chief",
        "format_educational_result": "format_educational_result",
    },
)
builder.add_conditional_edges(
    "admit_chief",
    route_after_chief_admission,
    {
        "retrieve_knowledge": "retrieve_knowledge",
        "format_educational_result": "format_educational_result",
    },
)
builder.add_edge("retrieve_knowledge", "teach_from_sources")
builder.add_edge("teach_from_sources", "build_strategy_visualization")
builder.add_edge("build_strategy_visualization", "compose_educational_response")
builder.add_edge("compose_educational_response", "audit_educational_response")
builder.add_edge("audit_educational_response", "format_educational_result")
builder.add_edge("format_educational_result", END)

graph = builder.compile()


__all__ = [
    "EDUCATIONAL_INTENTS",
    "EducationalChatState",
    "SAFETY_MARKERS",
    "audit_educational_response",
    "graph",
    "validate_educational_request",
]
