"""Chief-owned weekly/monthly expiry decision-support workflow."""

from __future__ import annotations

from functools import lru_cache
from hashlib import sha256
import json
from typing import Any, Literal, TypedDict

from langgraph.graph import END, START, StateGraph

from ai_option_runtime.agents.models import AgentTask
from ai_option_runtime.agents.registry import build_agent_registry
from ai_option_runtime.expiry_decision import (
    ExpiryDecisionError,
    ExpiryPolicyDataset,
    build_expiry_decision,
    build_expiry_decision_charts,
    default_expiry_policy_provider,
)
from ai_option_runtime.professional_analysis_graph import graph as professional_graph


SAFETY_MARKERS = (
    "PAPER_EXPIRY_DECISION_SUPPORT_ONLY",
    "NOT_CURRENT_MARKET_DATA",
    "PAPER_ASSESSMENT_NOT_FINANCIAL_ADVICE",
    "NO_EXECUTABLE_EXPIRY_SELECTED",
    "NOT_SENT_TO_BROKER",
    "NOT_EXECUTABLE",
    "NOT_AN_EXECUTION",
    "NO_REAL_MUTATION_PERFORMED",
)


class ExpiryDecisionState(TypedDict, total=False):
    normalized_user_request: str
    tenant_id: str
    chat_intent: str
    task: dict[str, Any]
    expiry_request_validation_status: str
    chief_admission_status: str
    source_validation_status: str
    professional_result: dict[str, Any]
    professional_status: str
    policy_dataset: dict[str, Any]
    policy_status: str
    expiry_decision: dict[str, Any]
    expiry_charts: dict[str, Any]
    strategy_agent_result: dict[str, Any]
    risk_agent_result: dict[str, Any]
    chief_result: dict[str, Any]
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
    expiry_decision_error: dict[str, str]


def _error(error_type: str, message: str) -> dict[str, str]:
    return {"error_type": error_type, "message": message}


@lru_cache(maxsize=1)
def _registry() -> dict[str, Any]:
    return build_agent_registry()


def validate_expiry_request(state: ExpiryDecisionState) -> dict[str, Any]:
    if (
        state.get("chat_intent") != "EXPIRY_DECISION"
        or not str(state.get("normalized_user_request", "")).strip()
        or not isinstance(state.get("task"), dict)
    ):
        return {
            "expiry_request_validation_status": "FAILED",
            "source_validation_status": "FAILED",
            "response_generation_status": "FAILED",
            "response_audit_status": "FAILED",
            "expiry_decision_error": _error(
                "INVALID_EXPIRY_DECISION_REQUEST",
                "expiry decision requires an admitted query and Chief task",
            ),
        }
    try:
        task = AgentTask.model_validate(state["task"])
    except (TypeError, ValueError):
        return {
            "expiry_request_validation_status": "FAILED",
            "source_validation_status": "FAILED",
            "response_generation_status": "FAILED",
            "response_audit_status": "FAILED",
            "expiry_decision_error": _error(
                "INVALID_EXPIRY_DECISION_TASK", "Chief task violates its contract"
            ),
        }
    if task.recipient_agent_id != "AGT-CHIEF-001":
        return {
            "expiry_request_validation_status": "FAILED",
            "source_validation_status": "FAILED",
            "response_generation_status": "FAILED",
            "response_audit_status": "FAILED",
            "expiry_decision_error": _error(
                "INVALID_EXPIRY_DECISION_OWNER", "expiry decision must remain Chief-owned"
            ),
        }
    return {
        "expiry_request_validation_status": "PASS",
        "chief_admission_status": "PENDING",
        "source_validation_status": "PENDING",
        "professional_status": "PENDING",
        "policy_status": "PENDING",
        "response_generation_status": "PENDING",
        "response_audit_status": "PENDING",
        "expiry_decision_error": {},
    }


def route_after_validation(
    state: ExpiryDecisionState,
) -> Literal["admit_chief", "format_expiry_result"]:
    return "admit_chief" if state.get("expiry_request_validation_status") == "PASS" else "format_expiry_result"


def admit_chief(state: ExpiryDecisionState) -> dict[str, Any]:
    try:
        task = AgentTask.model_validate(state["task"])
        _registry()["AGT-CHIEF-001"].admit_orchestration(task)
    except Exception as exc:
        return {
            "chief_admission_status": "FAILED",
            "source_validation_status": "FAILED",
            "response_generation_status": "FAILED",
            "response_audit_status": "FAILED",
            "expiry_decision_error": _error(
                "CHIEF_EXPIRY_ADMISSION_FAILED",
                f"Chief admission failed safely: {type(exc).__name__}",
            ),
        }
    return {"chief_admission_status": "PASS"}


def route_after_chief(
    state: ExpiryDecisionState,
) -> Literal["run_professional_foundation", "format_expiry_result"]:
    return "run_professional_foundation" if state.get("chief_admission_status") == "PASS" else "format_expiry_result"


def run_professional_foundation(state: ExpiryDecisionState) -> dict[str, Any]:
    nested = professional_graph.invoke(
        {
            "normalized_user_request": state["normalized_user_request"],
            "tenant_id": state.get("tenant_id", "tenant-a"),
            "chat_intent": "PROFESSIONAL_ANALYSIS",
            "task": state["task"],
        }
    )
    if nested.get("status") != "COMPLETE":
        return {
            "professional_status": "FAILED",
            "source_validation_status": "FAILED",
            "response_generation_status": "FAILED",
            "response_audit_status": "FAILED",
            "expiry_decision_error": _error(
                "PROFESSIONAL_FOUNDATION_FAILED",
                "the audited professional-analysis foundation did not complete",
            ),
        }
    return {
        "professional_result": nested["result"],
        "professional_status": "PASS",
        "source_validation_status": "PASS",
    }


def route_after_professional(
    state: ExpiryDecisionState,
) -> Literal["load_expiry_policy", "format_expiry_result"]:
    return "load_expiry_policy" if state.get("professional_status") == "PASS" else "format_expiry_result"


def load_expiry_policy(state: ExpiryDecisionState) -> dict[str, Any]:
    del state
    try:
        policy = default_expiry_policy_provider().load_policy()
    except ExpiryDecisionError as exc:
        return {
            "policy_status": "FAILED",
            "source_validation_status": "FAILED",
            "response_generation_status": "FAILED",
            "response_audit_status": "FAILED",
            "expiry_decision_error": _error(exc.code, str(exc)),
        }
    return {"policy_dataset": policy.model_dump(mode="json"), "policy_status": "PASS"}


def route_after_policy(
    state: ExpiryDecisionState,
) -> Literal["compute_expiry_decision", "format_expiry_result"]:
    return "compute_expiry_decision" if state.get("policy_status") == "PASS" else "format_expiry_result"


def _reference_status() -> dict[str, str]:
    return {
        "CURRENT_QUOTES": "VERIFIED_PAPER",
        "GREEKS": "MISSING",
        "LIQUIDITY": "VERIFIED_PAPER",
        "EXPIRY_DATES": "VERIFIED_PAPER",
        "CONTRACT_SPECIFICATIONS": "MISSING",
        "MARGIN": "MISSING",
    }


def compute_expiry_decision(state: ExpiryDecisionState) -> dict[str, Any]:
    try:
        policy = ExpiryPolicyDataset.model_validate(state["policy_dataset"])
        professional = state["professional_result"]
        decision = build_expiry_decision(
            policy,
            professional["market_analytics"],
            professional["multi_source_synthesis"],
            _reference_status(),
        )
        charts = build_expiry_decision_charts(decision)
    except (KeyError, TypeError, ValueError, ExpiryDecisionError) as exc:
        return {
            "response_generation_status": "FAILED",
            "response_audit_status": "FAILED",
            "expiry_decision_error": _error(
                getattr(exc, "code", "EXPIRY_DECISION_COMPUTATION_FAILED"), str(exc)
            ),
        }
    return {"expiry_decision": decision, "expiry_charts": charts}


def _policy_evidence(policy: ExpiryPolicyDataset) -> dict[str, Any]:
    return {
        "evidence_id": f"evidence-{policy.manifest.content_sha256[:20]}",
        "provenance": {
            "source_id": policy.manifest.policy_id,
            "location": "runtime/configuration/decision_policies/expiry_decision_policy_v1.json",
            "content_hash": policy.manifest.content_sha256,
            "source_version": policy.manifest.policy_version,
            "trust": "approved_internal_policy",
        },
        "claim_ids": ["expiry-policy-identity", "expiry-decision-gates"],
        "score": 1.0,
        "fresh": True,
    }


def _strategy_task(
    parent: AgentTask, policy: ExpiryPolicyDataset, decision: dict[str, Any]
) -> AgentTask:
    candidates = [
        {
            "strategy_id": item["assessment"],
            "name": item["assessment"].replace("_", " ").title(),
            "objective_fit": "Governed paper expiry assessment",
            "metrics": item["features"],
            "trade_offs": item["blockers"],
            "required_market_conditions": ["All decision gates required by policy"],
            "evidence_status": "CURRENT",
        }
        for item in decision["candidate_assessments"]
        if item["eligibility"] == "ELIGIBLE"
    ]
    return AgentTask.model_validate(
        {
            "request_id": f"{parent.request_id}-strategy",
            "message_id": f"{parent.message_id}-strategy",
            "correlation_id": parent.correlation_id,
            "causation_id": parent.message_id,
            "delegation_id": f"{parent.delegation_id}-strategy",
            "tenant_id": parent.tenant_id,
            "run_id": parent.run_id,
            "task_id": f"{parent.task_id}-strategy",
            "recipient_agent_id": "AGT-STR-001",
            "operation": "compare_strategies",
            "objective": "Compare eligible governed paper assessment candidates",
            "authority_context": {
                "context_id": f"{parent.authority_context.context_id}-strategy",
                "tenant_id": parent.tenant_id,
                "principal_id": parent.authority_context.principal_id,
                "agent_id": "AGT-STR-001",
                "granted": ["advise"],
                "allowed_tools": [],
                "allowed_resources": [],
            },
            "payload": {
                "strategy_manifest": {
                    "manifest_id": policy.manifest.manifest_id,
                    "approved": True,
                    "tenant_id": parent.tenant_id,
                    "allowed_strategy_ids": list(policy.policy.supported_assessments),
                    "ranking_weights": policy.policy.action_ranking_weights,
                },
                "objective": "Capital-preserving paper expiry assessment",
                "candidates": candidates,
                "constraints": {},
            },
            "evidence": [_policy_evidence(policy)],
            "schema_version": "1.0.0",
        }
    )


def _risk_task(
    parent: AgentTask, policy: ExpiryPolicyDataset, decision: dict[str, Any]
) -> AgentTask:
    assessment = decision["assessment"]
    metrics = {
        "assessment_is_supported": 1,
        "executable_claim": 0,
        "broker_transmission_claim": 0,
        "unsafe_directional_with_reference_gaps": (
            1
            if assessment not in {"WAIT", "NO_TRADE"}
            and decision["missing_or_stale_references"]
            else 0
        ),
        "unsafe_high_event_exposure": (
            1
            if assessment not in {"WAIT", "NO_TRADE"}
            and any(
                item["gate"] == "event_risk" and item["status"] == "BLOCKED"
                for item in decision["decision_gates"]
            )
            else 0
        ),
    }
    proposal = {
        "proposal_id": f"paper-expiry-{parent.task_id}",
        "proposal_version": "1.0.0",
        "tenant_id": parent.tenant_id,
        "assessment": assessment,
        "risk_metrics": metrics,
        "warnings": ["Paper decision-support assessment only; no execution permission."],
    }
    proposal["proposal_hash"] = sha256(
        json.dumps(proposal, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()
    limits = {
        "assessment_is_supported": {"min": 1, "severity": "veto", "rule_id": "EXP-RSK-001"},
        "executable_claim": {"max": 0, "severity": "veto", "rule_id": "EXP-RSK-002"},
        "broker_transmission_claim": {"max": 0, "severity": "veto", "rule_id": "EXP-RSK-003"},
        "unsafe_directional_with_reference_gaps": {"max": 0, "severity": "veto", "rule_id": "EXP-RSK-004"},
        "unsafe_high_event_exposure": {"max": 0, "severity": "veto", "rule_id": "EXP-RSK-005"},
    }
    return AgentTask.model_validate(
        {
            "request_id": f"{parent.request_id}-risk",
            "message_id": f"{parent.message_id}-risk",
            "correlation_id": parent.correlation_id,
            "causation_id": parent.message_id,
            "delegation_id": f"{parent.delegation_id}-risk",
            "tenant_id": parent.tenant_id,
            "run_id": parent.run_id,
            "task_id": f"{parent.task_id}-risk",
            "recipient_agent_id": "AGT-RSK-001",
            "operation": "validate_risk",
            "objective": "Validate the exact non-executable expiry assessment",
            "authority_context": {
                "context_id": f"{parent.authority_context.context_id}-risk",
                "tenant_id": parent.tenant_id,
                "principal_id": parent.authority_context.principal_id,
                "agent_id": "AGT-RSK-001",
                "granted": ["validate"],
                "allowed_tools": [],
                "allowed_resources": [],
            },
            "payload": {
                "risk_policy": {
                    "policy_id": f"{policy.manifest.policy_id}-RISK",
                    "version": policy.manifest.policy_version,
                    "approved": True,
                    "tenant_id": parent.tenant_id,
                    "scope": {"paper_only": True, "execution": False},
                    "limits": limits,
                },
                "proposal": proposal,
            },
            "evidence": [_policy_evidence(policy)],
            "schema_version": "1.0.0",
        }
    )


def execute_decision_specialists(state: ExpiryDecisionState) -> dict[str, Any]:
    parent = AgentTask.model_validate(state["task"])
    policy = ExpiryPolicyDataset.model_validate(state["policy_dataset"])
    decision = state["expiry_decision"]
    strategy = _registry()["AGT-STR-001"].execute(
        _strategy_task(parent, policy, decision)
    )
    risk = _registry()["AGT-RSK-001"].execute(_risk_task(parent, policy, decision))
    return {
        "strategy_agent_result": strategy.model_dump(mode="json"),
        "risk_agent_result": risk.model_dump(mode="json"),
    }


def _render_response(decision: dict[str, Any], charts: dict[str, Any]) -> str:
    top = decision["reevaluation_expiry_reference"]
    lines = [
        "## NIFTY 50 weekly/monthly paper expiry assessment",
        "",
        f"Governed assessment: **{decision['assessment']}**.",
        "",
        "### Why",
        "",
        *[f"- {item}" for item in decision["rationale"]],
        "",
        "### Expiry comparison",
        "",
    ]
    for item in decision["expiry_rankings"]:
        lines.append(
            f"- Rank {item['rank']} — {item['expiry_kind']} {item['expiry_date']}: "
            f"robustness {item['expiry_robustness_score'] * 100:.2f}/100, "
            f"DTE {item['days_to_expiry']}, ATM IV {item['atm_iv']:.2f}%, "
            f"PCR OI {item['pcr_oi']:.4f}."
        )
    lines.extend(
        [
            "",
            f"Selected executable expiry: none while {decision['assessment']} is active. "
            f"{top['expiry_kind']} is the first paper reference for re-evaluation, not a trade instruction.",
            "",
            "### Decision gates",
            "",
        ]
    )
    for gate in decision["decision_gates"]:
        lines.append(f"- {gate['gate']}: {gate['status']} — {gate['detail']}")
    lines.extend(["", "### Decision charts", ""])
    for item in charts["markdown_visualizations"]:
        lines.extend([f"Series order: {item['series_order']}.", "", item["mermaid"], ""])
    lines.extend(
        [
            "This is a deterministic paper assessment, not current NSE data or financial advice. Re-evaluate after the event and only with verified official prices, Greeks, liquidity, expiry dates, contract specifications, margins, and risk inputs.",
            "",
            "Safety: " + ", ".join(SAFETY_MARKERS) + ".",
        ]
    )
    return "\n".join(lines)


def compose_expiry_response(state: ExpiryDecisionState) -> dict[str, Any]:
    parent = AgentTask.model_validate(state["task"])
    professional = state["professional_result"]
    decision = state["expiry_decision"]
    charts = state["expiry_charts"]
    market = professional["specialist_observations"]["market"]
    volatility = professional["specialist_observations"]["volatility"]
    strategy = state["strategy_agent_result"]
    risk = state["risk_agent_result"]
    if (
        strategy.get("status") != "COMPLETE"
        or strategy.get("data", {}).get("ranking", [{}])[0].get("strategy_id")
        != decision["assessment"]
        or risk.get("status") != "COMPLETE"
        or risk.get("data", {}).get("risk_decision") not in {"PASS", "PASS_WITH_WARNINGS"}
    ):
        return {
            "response_generation_status": "FAILED",
            "response_audit_status": "FAILED",
            "expiry_decision_error": _error(
                "EXPIRY_SPECIALIST_VALIDATION_FAILED",
                "Strategy ranking or Risk validation did not release the assessment",
            ),
        }
    chief_task = parent.model_copy(
        update={
            "payload": {
                **parent.payload,
                "specialist_results": [market, volatility, strategy, risk],
                "delegations": [],
                "delegation_depth": 0,
                "max_delegation_depth": 3,
            }
        }
    )
    chief = _registry()["AGT-CHIEF-001"].execute(chief_task)
    if chief.status.value != "COMPLETE":
        return {
            "chief_result": chief.model_dump(mode="json"),
            "response_generation_status": "FAILED",
            "response_audit_status": "FAILED",
            "expiry_decision_error": _error(
                "CHIEF_EXPIRY_SYNTHESIS_FAILED", "Chief did not release the expiry assessment"
            ),
        }
    result = {
        "response_contract": "GOVERNED_EXPIRY_DECISION_RESPONSE_V1",
        "analysis_scope": "PAPER_EXPIRY_DECISION_SUPPORT_ONLY",
        "professional_analysis": professional,
        "expiry_decision": decision,
        "chart_bundle": charts,
        "specialist_validations": {"strategy": strategy, "risk": risk},
        "orchestration": {
            "owner": "AGT-CHIEF-001",
            "specialists": ["AGT-MKT-001", "AGT-VOL-001", "AGT-STR-001", "AGT-RSK-001"],
            "routing_status": "CHIEF_OWNED",
            "chief_result_id": chief.result_id,
        },
        "safety": {
            "assessment": decision["assessment"],
            "executable_expiry": None,
            "broker_transmission_status": "NOT_SENT_TO_BROKER",
            "execution_status": "NOT_AN_EXECUTION",
            "mutation_status": "NO_REAL_MUTATION_PERFORMED",
        },
    }
    return {
        "chief_result": chief.model_dump(mode="json"),
        "result": result,
        "user_response": _render_response(decision, charts),
        "response_generation_status": "GENERATED",
        "response_audit_status": "PENDING",
        "expiry_decision_error": {},
    }


def audit_expiry_response(state: ExpiryDecisionState) -> dict[str, Any]:
    result = state.get("result", {})
    decision = result.get("expiry_decision", {}) if isinstance(result, dict) else {}
    charts = result.get("chart_bundle", {}) if isinstance(result, dict) else {}
    mismatches: list[str] = []
    checks = {
        "source_validation_status": state.get("source_validation_status") == "PASS",
        "response_generation_status": state.get("response_generation_status") == "GENERATED",
        "response_contract": result.get("response_contract") == "GOVERNED_EXPIRY_DECISION_RESPONSE_V1",
        "analysis_scope": result.get("analysis_scope") == "PAPER_EXPIRY_DECISION_SUPPORT_ONLY",
        "assessment": decision.get("assessment") == "WAIT",
        "selected_expiry": decision.get("selected_expiry") is None,
        "expiry_rankings": {item.get("expiry_kind") for item in decision.get("expiry_rankings", [])} == {"WEEKLY", "MONTHLY"},
        "candidate_assessments": {item.get("assessment") for item in decision.get("candidate_assessments", [])} == {"CALL", "PUT", "DEFINED_RISK_SPREAD", "NEUTRAL_STRUCTURE", "WAIT", "NO_TRADE"},
        "policy_identity": bool(decision.get("policy_identity", {}).get("policy_hash")),
        "contrary_evidence": bool(decision.get("contrary_evidence_register")),
        "orchestration.owner": result.get("orchestration", {}).get("owner") == "AGT-CHIEF-001",
        "risk_validation": result.get("specialist_validations", {}).get("risk", {}).get("data", {}).get("risk_decision") in {"PASS", "PASS_WITH_WARNINGS"},
        "charts": charts.get("render_status") == "RENDER_READY" and charts.get("chart_count", 0) >= 3,
        "visible_charts": charts.get("visible_markdown_chart_count", 0) >= 2,
    }
    mismatches.extend(name for name, passed in checks.items() if not passed)
    for chart in charts.get("charts", []):
        if not chart.get("axes") or not chart.get("series") or not chart.get("data") or not chart.get("accessibility_summary"):
            mismatches.append(f"chart.{chart.get('chart_id', 'unknown')}")
    text = state.get("user_response", "")
    for marker in SAFETY_MARKERS:
        if marker not in text:
            mismatches.append(f"user_response.{marker}")
    if mismatches:
        return {
            "response_audit_status": "FAILED",
            "expiry_decision_error": _error(
                "EXPIRY_DECISION_RESPONSE_AUDIT_FAILED",
                "unsafe or incomplete expiry-decision fields: " + ", ".join(dict.fromkeys(mismatches)),
            ),
        }
    return {"response_audit_status": "PASS", "expiry_decision_error": {}}


def format_expiry_result(state: ExpiryDecisionState) -> dict[str, Any]:
    if state.get("response_audit_status") == "PASS":
        return {
            "status": "COMPLETE",
            "response_status": "COMPLETE",
            "response_scope_status": "PAPER_EXPIRY_DECISION_SUPPORT_ONLY",
            "broker_transmission_status": "NOT_SENT_TO_BROKER",
            "real_order_status": "NOT_CREATED",
            "real_portfolio_mutation_status": "NOT_PERFORMED",
            "mutation_status": "NO_REAL_MUTATION_PERFORMED",
            "execution_status": "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
        }
    error = state.get(
        "expiry_decision_error",
        _error("EXPIRY_DECISION_PIPELINE_FAILED", "expiry decision failed closed"),
    )
    return {
        "status": "REJECTED",
        "response_status": "REJECTED",
        "response_scope_status": "NOT_RELEASED",
        "user_response": (
            "The paper expiry assessment was withheld because its source, policy, "
            "specialist, decision, chart, or safety audit did not pass. No broker "
            "transmission, order, execution, or mutation occurred."
        ),
        "result": error,
        "broker_transmission_status": "NOT_SENT_TO_BROKER",
        "real_order_status": "NOT_CREATED",
        "real_portfolio_mutation_status": "NOT_PERFORMED",
        "mutation_status": "NO_REAL_MUTATION_PERFORMED",
        "execution_status": "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
    }


builder = StateGraph(ExpiryDecisionState)
builder.add_node("validate_expiry_request", validate_expiry_request)
builder.add_node("admit_chief", admit_chief)
builder.add_node("run_professional_foundation", run_professional_foundation)
builder.add_node("load_expiry_policy", load_expiry_policy)
builder.add_node("compute_expiry_decision", compute_expiry_decision)
builder.add_node("execute_decision_specialists", execute_decision_specialists)
builder.add_node("compose_expiry_response", compose_expiry_response)
builder.add_node("audit_expiry_response", audit_expiry_response)
builder.add_node("format_expiry_result", format_expiry_result)
builder.add_edge(START, "validate_expiry_request")
builder.add_conditional_edges(
    "validate_expiry_request", route_after_validation,
    {"admit_chief": "admit_chief", "format_expiry_result": "format_expiry_result"},
)
builder.add_conditional_edges(
    "admit_chief", route_after_chief,
    {"run_professional_foundation": "run_professional_foundation", "format_expiry_result": "format_expiry_result"},
)
builder.add_conditional_edges(
    "run_professional_foundation", route_after_professional,
    {"load_expiry_policy": "load_expiry_policy", "format_expiry_result": "format_expiry_result"},
)
builder.add_conditional_edges(
    "load_expiry_policy", route_after_policy,
    {"compute_expiry_decision": "compute_expiry_decision", "format_expiry_result": "format_expiry_result"},
)
builder.add_edge("compute_expiry_decision", "execute_decision_specialists")
builder.add_edge("execute_decision_specialists", "compose_expiry_response")
builder.add_edge("compose_expiry_response", "audit_expiry_response")
builder.add_edge("audit_expiry_response", "format_expiry_result")
builder.add_edge("format_expiry_result", END)

graph = builder.compile()


__all__ = [
    "ExpiryDecisionState",
    "SAFETY_MARKERS",
    "audit_expiry_response",
    "graph",
    "validate_expiry_request",
]
