"""Chief-owned governed workflow for deterministic multi-source paper analysis."""

from __future__ import annotations

from functools import lru_cache
from typing import Any, Literal, TypedDict

from langgraph.graph import END, START, StateGraph

from ai_option_runtime.agents.models import AgentTask
from ai_option_runtime.agents.registry import build_agent_registry
from ai_option_runtime.market_chart_graph import _market_task
from ai_option_runtime.market_intelligence import (
    MarketDataError,
    PaperMarketDataset,
    analyze_snapshot,
    build_market_chart_bundle,
    default_paper_provider,
)
from ai_option_runtime.professional_analysis import (
    ProfessionalAnalysisDataset,
    ProfessionalAnalysisError,
    analyze_professional_context,
    build_professional_analysis_charts,
    default_analysis_provider,
)


SAFETY_MARKERS = (
    "PAPER_MULTI_SOURCE_ANALYSIS_ONLY",
    "NOT_CURRENT_MARKET_DATA",
    "NO_TRADE_OR_EXPIRY_DECISION",
    "NOT_SENT_TO_BROKER",
    "NOT_EXECUTABLE",
    "NOT_AN_EXECUTION",
    "NO_REAL_MUTATION_PERFORMED",
)


class ProfessionalAnalysisState(TypedDict, total=False):
    normalized_user_request: str
    tenant_id: str
    chat_intent: str
    task: dict[str, Any]
    professional_request_validation_status: str
    chief_admission_status: str
    source_validation_status: str
    dataset_status: str
    market_dataset: dict[str, Any]
    analysis_dataset: dict[str, Any]
    market_analytics: dict[str, Any]
    market_charts: dict[str, Any]
    market_agent_result: dict[str, Any]
    volatility_agent_result: dict[str, Any]
    synthesis: dict[str, Any]
    analysis_charts: dict[str, Any]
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
    professional_analysis_error: dict[str, str]


def _error(error_type: str, message: str) -> dict[str, str]:
    return {"error_type": error_type, "message": message}


@lru_cache(maxsize=1)
def _registry() -> dict[str, Any]:
    return build_agent_registry()


def validate_professional_request(
    state: ProfessionalAnalysisState,
) -> dict[str, Any]:
    if (
        state.get("chat_intent") != "PROFESSIONAL_ANALYSIS"
        or not str(state.get("normalized_user_request", "")).strip()
        or not isinstance(state.get("task"), dict)
    ):
        return {
            "professional_request_validation_status": "FAILED",
            "source_validation_status": "FAILED",
            "response_generation_status": "FAILED",
            "response_audit_status": "FAILED",
            "professional_analysis_error": _error(
                "INVALID_PROFESSIONAL_ANALYSIS_REQUEST",
                "multi-source analysis requires an admitted query and Chief task",
            ),
        }
    try:
        task = AgentTask.model_validate(state["task"])
    except (TypeError, ValueError):
        return {
            "professional_request_validation_status": "FAILED",
            "source_validation_status": "FAILED",
            "response_generation_status": "FAILED",
            "response_audit_status": "FAILED",
            "professional_analysis_error": _error(
                "INVALID_PROFESSIONAL_ANALYSIS_TASK",
                "the Chief analysis task violates its contract",
            ),
        }
    if task.recipient_agent_id != "AGT-CHIEF-001":
        return {
            "professional_request_validation_status": "FAILED",
            "source_validation_status": "FAILED",
            "response_generation_status": "FAILED",
            "response_audit_status": "FAILED",
            "professional_analysis_error": _error(
                "INVALID_PROFESSIONAL_ANALYSIS_OWNER",
                "multi-source analysis must remain Chief-owned",
            ),
        }
    return {
        "professional_request_validation_status": "PASS",
        "chief_admission_status": "PENDING",
        "source_validation_status": "PENDING",
        "dataset_status": "PENDING",
        "response_generation_status": "PENDING",
        "response_audit_status": "PENDING",
        "professional_analysis_error": {},
    }


def route_after_validation(
    state: ProfessionalAnalysisState,
) -> Literal["admit_chief", "format_professional_result"]:
    return (
        "admit_chief"
        if state.get("professional_request_validation_status") == "PASS"
        else "format_professional_result"
    )


def admit_chief(state: ProfessionalAnalysisState) -> dict[str, Any]:
    try:
        task = AgentTask.model_validate(state["task"])
        _registry()["AGT-CHIEF-001"].admit_orchestration(task)
    except Exception as exc:
        return {
            "chief_admission_status": "FAILED",
            "source_validation_status": "FAILED",
            "response_generation_status": "FAILED",
            "response_audit_status": "FAILED",
            "professional_analysis_error": _error(
                "CHIEF_PROFESSIONAL_ADMISSION_FAILED",
                f"Chief admission failed safely: {type(exc).__name__}",
            ),
        }
    return {"chief_admission_status": "PASS"}


def route_after_chief(
    state: ProfessionalAnalysisState,
) -> Literal["load_paper_sources", "format_professional_result"]:
    return (
        "load_paper_sources"
        if state.get("chief_admission_status") == "PASS"
        else "format_professional_result"
    )


def load_paper_sources(state: ProfessionalAnalysisState) -> dict[str, Any]:
    del state
    try:
        market = default_paper_provider().load_snapshot()
        analysis = default_analysis_provider().load_context()
        if market.snapshot.underlying != analysis.context.underlying:
            raise ProfessionalAnalysisError(
                "ANALYSIS_UNDERLYING_MISMATCH", "paper source underlyings differ"
            )
        if market.snapshot.as_of != analysis.context.as_of:
            raise ProfessionalAnalysisError(
                "ANALYSIS_CLOCK_MISMATCH", "paper source clocks differ"
            )
    except (MarketDataError, ProfessionalAnalysisError) as exc:
        return {
            "dataset_status": "FAILED",
            "source_validation_status": "FAILED",
            "response_generation_status": "FAILED",
            "response_audit_status": "FAILED",
            "professional_analysis_error": _error(exc.code, str(exc)),
        }
    return {
        "market_dataset": market.model_dump(mode="json"),
        "analysis_dataset": analysis.model_dump(mode="json"),
        "dataset_status": "PASS",
        "source_validation_status": "PASS",
    }


def route_after_sources(
    state: ProfessionalAnalysisState,
) -> Literal["execute_specialists", "format_professional_result"]:
    return (
        "execute_specialists"
        if state.get("dataset_status") == "PASS"
        else "format_professional_result"
    )


def _volatility_task(
    parent: AgentTask,
    market: PaperMarketDataset,
    analysis: ProfessionalAnalysisDataset,
) -> AgentTask:
    manifest = analysis.manifest
    context = analysis.context
    evidence = {
        "evidence_id": f"evidence-{manifest.content_sha256[:20]}",
        "provenance": {
            "source_id": manifest.dataset_id,
            "location": "runtime/configuration/datasets/professional_analysis_paper_v1.json",
            "content_hash": manifest.content_sha256,
            "source_version": manifest.dataset_version,
            "retrieved_at": context.as_of.isoformat(),
            "trust": "approved_internal_paper_fixture",
        },
        "claim_ids": ["paper-volatility-context", "paper-source-freshness"],
        "score": 1.0,
        "fresh": True,
    }
    return AgentTask.model_validate(
        {
            "request_id": f"{parent.request_id}-volatility",
            "message_id": f"{parent.message_id}-volatility",
            "correlation_id": parent.correlation_id,
            "causation_id": parent.message_id,
            "delegation_id": f"{parent.delegation_id}-volatility",
            "tenant_id": parent.tenant_id,
            "run_id": parent.run_id,
            "task_id": f"{parent.task_id}-volatility",
            "recipient_agent_id": "AGT-VOL-001",
            "operation": "calculate_volatility",
            "objective": "Calculate realized volatility from the admitted paper closes",
            "authority_context": {
                "context_id": f"{parent.authority_context.context_id}-volatility",
                "tenant_id": parent.tenant_id,
                "principal_id": parent.authority_context.principal_id,
                "agent_id": "AGT-VOL-001",
                "granted": ["advise"],
                "allowed_tools": [],
                "allowed_resources": [],
            },
            "payload": {
                "volatility_manifest": {
                    "manifest_id": manifest.manifest_id,
                    "approved": True,
                    "tenant_id": parent.tenant_id,
                    "allowed_methods": ["realized_close_to_close"],
                    "method_versions": {"realized_close_to_close": "1.0.0"},
                    "annualization": 252,
                    "limitations": [
                        "Paper calculation only; supplied IV and VIX are descriptive context."
                    ],
                },
                "calculations": [
                    {
                        "calculation_id": "paper-realized-close-to-close",
                        "method": "realized_close_to_close",
                        "prices": [bar.close for bar in market.snapshot.bars],
                    }
                ],
            },
            "evidence": [evidence],
            "schema_version": "1.0.0",
        }
    )


def execute_specialists(state: ProfessionalAnalysisState) -> dict[str, Any]:
    parent = AgentTask.model_validate(state["task"])
    market = PaperMarketDataset.model_validate(state["market_dataset"])
    analysis = ProfessionalAnalysisDataset.model_validate(state["analysis_dataset"])
    market_result = _registry()["AGT-MKT-001"].execute(_market_task(parent, market))
    volatility_result = _registry()["AGT-VOL-001"].execute(
        _volatility_task(parent, market, analysis)
    )
    return {
        "market_agent_result": market_result.model_dump(mode="json"),
        "volatility_agent_result": volatility_result.model_dump(mode="json"),
    }


def synthesize_evidence(state: ProfessionalAnalysisState) -> dict[str, Any]:
    try:
        market = PaperMarketDataset.model_validate(state["market_dataset"])
        analysis = ProfessionalAnalysisDataset.model_validate(state["analysis_dataset"])
        market_analytics = analyze_snapshot(market)
        synthesis = analyze_professional_context(analysis, market_analytics)
        analysis_charts = build_professional_analysis_charts(analysis, synthesis)
        market_charts = build_market_chart_bundle(market)
    except (TypeError, ValueError, ProfessionalAnalysisError) as exc:
        return {
            "response_generation_status": "FAILED",
            "response_audit_status": "FAILED",
            "professional_analysis_error": _error(
                getattr(exc, "code", "PROFESSIONAL_SYNTHESIS_FAILED"), str(exc)
            ),
        }
    return {
        "market_analytics": market_analytics,
        "synthesis": synthesis,
        "analysis_charts": analysis_charts,
        "market_charts": market_charts,
    }


def _render_response(
    market: PaperMarketDataset,
    synthesis: dict[str, Any],
    charts: dict[str, Any],
) -> str:
    lines = [
        f"## {synthesis['underlying']} professional paper analysis",
        "",
        f"Data is illustrative synthetic paper data, not current NSE data; as of {synthesis['as_of']}.",
        "",
        "### Multi-source synthesis",
        "",
        f"- Aggregate evidence: {synthesis['aggregate_evidence']}",
        f"- Weighted evidence score: {synthesis['weighted_evidence_score']:.2f} (-100 to +100; not a probability)",
        f"- Confidence: {synthesis['confidence']['label']} ({synthesis['confidence']['score']:.2f}; heuristic, not a probability)",
        f"- Event risk: {synthesis['event_risk']['risk_level']}",
        "",
        "### Evidence domains",
        "",
    ]
    for domain, score in synthesis["domain_scores"].items():
        lines.append(f"- {domain.title()}: {score:+.2f}")
    lines.extend(["", "### Weekly and monthly expiry evidence", ""])
    for item in synthesis["expiry_evidence"]:
        lines.append(
            f"- {item['expiry_kind']} {item['expiry_date']}: PCR OI {item['pcr_oi']:.4f}, "
            f"ATM IV {item['atm_iv']:.2f}%, call/put walls {item['call_oi_wall']:,.0f}/{item['put_oi_wall']:,.0f}; "
            "descriptive only."
        )
    lines.extend(["", "### Contrary evidence and conflicts", ""])
    for item in synthesis["contrary_evidence_register"]:
        lines.append(f"- {item['domain'].title()}: {item['claim']} ({item['score']:+.2f})")
    if synthesis["conflicts"]:
        lines.append("- Conflict remains unresolved: upward and downward evidence coexist.")
    lines.extend(["", "### Professional analysis charts", ""])
    for item in charts["markdown_visualizations"]:
        lines.extend(
            [f"Series order: {item['series_order']}.", "", item["mermaid"], ""]
        )
    lines.extend(
        [
            "Decision boundary: this milestone does not select Call, Put, spread, neutral structure, expiry, strike, entry, stop, target, or No-Trade action. The Expiry Decision Engine is the next audited milestone.",
            "",
            f"Market evidence source: {market.manifest.dataset_id}@{market.manifest.dataset_version}.",
            "",
            "Safety: " + ", ".join(SAFETY_MARKERS) + ".",
        ]
    )
    return "\n".join(lines)


def compose_professional_response(
    state: ProfessionalAnalysisState,
) -> dict[str, Any]:
    parent = AgentTask.model_validate(state["task"])
    market = PaperMarketDataset.model_validate(state["market_dataset"])
    analysis = ProfessionalAnalysisDataset.model_validate(state["analysis_dataset"])
    market_result = state.get("market_agent_result", {})
    volatility_result = state.get("volatility_agent_result", {})
    synthesis = state.get("synthesis", {})
    charts = state.get("analysis_charts", {})
    if (
        market_result.get("status") != "COMPLETE"
        or volatility_result.get("status") != "COMPLETE"
        or synthesis.get("analysis_status")
        != "COMPLETE_PAPER_MULTI_SOURCE_ANALYSIS"
        or charts.get("render_status") != "RENDER_READY"
    ):
        return {
            "response_generation_status": "FAILED",
            "response_audit_status": "FAILED",
            "professional_analysis_error": _error(
                "PROFESSIONAL_SOURCE_INCOMPLETE",
                "specialist observation, synthesis, or chart generation was incomplete",
            ),
        }
    chief_task = parent.model_copy(
        update={
            "payload": {
                **parent.payload,
                "specialist_results": [market_result, volatility_result],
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
            "professional_analysis_error": _error(
                "CHIEF_PROFESSIONAL_SYNTHESIS_FAILED",
                "Chief did not release the multi-source synthesis",
            ),
        }
    result = {
        "response_contract": "GOVERNED_PROFESSIONAL_ANALYSIS_RESPONSE_V1",
        "analysis_scope": "PAPER_MULTI_SOURCE_ANALYSIS_ONLY",
        "data_identity": {
            "market_dataset_id": market.manifest.dataset_id,
            "market_dataset_hash": market.manifest.content_sha256,
            "analysis_dataset_id": analysis.manifest.dataset_id,
            "analysis_dataset_hash": analysis.manifest.content_sha256,
            "as_of": analysis.context.as_of.isoformat(),
            "data_status": analysis.manifest.data_status,
        },
        "specialist_observations": {
            "market": market_result,
            "volatility": volatility_result,
        },
        "market_analytics": state["market_analytics"],
        "market_chart_bundle": state["market_charts"],
        "multi_source_synthesis": synthesis,
        "professional_chart_bundle": charts,
        "orchestration": {
            "owner": "AGT-CHIEF-001",
            "specialists": ["AGT-MKT-001", "AGT-VOL-001"],
            "routing_status": "CHIEF_OWNED",
            "chief_result_id": chief.result_id,
        },
        "safety": {
            "data_boundary": "PAPER_MULTI_SOURCE_ANALYSIS_ONLY_NOT_CURRENT_MARKET_DATA",
            "decision_status": "NO_TRADE_OR_EXPIRY_DECISION",
            "broker_transmission_status": "NOT_SENT_TO_BROKER",
            "execution_status": "NOT_AN_EXECUTION",
            "mutation_status": "NO_REAL_MUTATION_PERFORMED",
        },
    }
    return {
        "chief_result": chief.model_dump(mode="json"),
        "result": result,
        "user_response": _render_response(market, synthesis, charts),
        "response_generation_status": "GENERATED",
        "response_audit_status": "PENDING",
        "professional_analysis_error": {},
    }


def audit_professional_response(
    state: ProfessionalAnalysisState,
) -> dict[str, Any]:
    result = state.get("result", {})
    synthesis = result.get("multi_source_synthesis", {}) if isinstance(result, dict) else {}
    charts = result.get("professional_chart_bundle", {}) if isinstance(result, dict) else {}
    mismatches: list[str] = []
    checks = {
        "source_validation_status": state.get("source_validation_status") == "PASS",
        "response_generation_status": state.get("response_generation_status") == "GENERATED",
        "response_contract": result.get("response_contract") == "GOVERNED_PROFESSIONAL_ANALYSIS_RESPONSE_V1",
        "analysis_scope": result.get("analysis_scope") == "PAPER_MULTI_SOURCE_ANALYSIS_ONLY",
        "orchestration.owner": result.get("orchestration", {}).get("owner") == "AGT-CHIEF-001",
        "orchestration.specialists": result.get("orchestration", {}).get("specialists") == ["AGT-MKT-001", "AGT-VOL-001"],
        "decision_status": synthesis.get("decision_status") == "NO_TRADE_OR_EXPIRY_DECISION",
        "domain_scores": set(synthesis.get("domain_scores", {})) == {"technical", "options", "volatility", "sentiment", "fundamentals", "events"},
        "freshness": len(synthesis.get("source_freshness_register", [])) == 5,
        "contrary_evidence": bool(synthesis.get("contrary_evidence_register")),
        "expiry_evidence": {item.get("expiry_kind") for item in synthesis.get("expiry_evidence", [])} == {"WEEKLY", "MONTHLY"},
        "chart_bundle": charts.get("render_status") == "RENDER_READY" and charts.get("chart_count", 0) >= 4,
        "visible_charts": charts.get("visible_markdown_chart_count", 0) >= 2,
    }
    mismatches.extend(name for name, passed in checks.items() if not passed)
    for domain, score in synthesis.get("domain_scores", {}).items():
        if not isinstance(score, (int, float)) or not -100 <= score <= 100:
            mismatches.append(f"domain_score.{domain}")
    for chart in charts.get("charts", []):
        if not chart.get("axes") or not chart.get("series") or not chart.get("data") or not chart.get("accessibility_summary"):
            mismatches.append(f"chart.{chart.get('chart_id', 'unknown')}")
    for visual in charts.get("markdown_visualizations", []):
        if "xychart-beta" not in visual.get("mermaid", ""):
            mismatches.append(f"markdown_chart.{visual.get('chart_id', 'unknown')}")
    text = state.get("user_response", "")
    for marker in SAFETY_MARKERS:
        if marker not in text:
            mismatches.append(f"user_response.{marker}")
    if mismatches:
        return {
            "response_audit_status": "FAILED",
            "professional_analysis_error": _error(
                "PROFESSIONAL_ANALYSIS_RESPONSE_AUDIT_FAILED",
                "unsafe or incomplete professional-analysis fields: "
                + ", ".join(dict.fromkeys(mismatches)),
            ),
        }
    return {"response_audit_status": "PASS", "professional_analysis_error": {}}


def format_professional_result(
    state: ProfessionalAnalysisState,
) -> dict[str, Any]:
    if state.get("response_audit_status") == "PASS":
        return {
            "status": "COMPLETE",
            "response_status": "COMPLETE",
            "response_scope_status": "PAPER_MULTI_SOURCE_ANALYSIS_ONLY",
            "broker_transmission_status": "NOT_SENT_TO_BROKER",
            "real_order_status": "NOT_CREATED",
            "real_portfolio_mutation_status": "NOT_PERFORMED",
            "mutation_status": "NO_REAL_MUTATION_PERFORMED",
            "execution_status": "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
        }
    error = state.get(
        "professional_analysis_error",
        _error("PROFESSIONAL_ANALYSIS_PIPELINE_FAILED", "analysis failed closed"),
    )
    return {
        "status": "REJECTED",
        "response_status": "REJECTED",
        "response_scope_status": "NOT_RELEASED",
        "user_response": (
            "The professional paper analysis was withheld because its source identity, "
            "freshness, synthesis, specialist, chart, or safety audit did not pass. No "
            "broker transmission, order, execution, or mutation occurred."
        ),
        "result": error,
        "broker_transmission_status": "NOT_SENT_TO_BROKER",
        "real_order_status": "NOT_CREATED",
        "real_portfolio_mutation_status": "NOT_PERFORMED",
        "mutation_status": "NO_REAL_MUTATION_PERFORMED",
        "execution_status": "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
    }


builder = StateGraph(ProfessionalAnalysisState)
builder.add_node("validate_professional_request", validate_professional_request)
builder.add_node("admit_chief", admit_chief)
builder.add_node("load_paper_sources", load_paper_sources)
builder.add_node("execute_specialists", execute_specialists)
builder.add_node("synthesize_evidence", synthesize_evidence)
builder.add_node("compose_professional_response", compose_professional_response)
builder.add_node("audit_professional_response", audit_professional_response)
builder.add_node("format_professional_result", format_professional_result)
builder.add_edge(START, "validate_professional_request")
builder.add_conditional_edges(
    "validate_professional_request",
    route_after_validation,
    {"admit_chief": "admit_chief", "format_professional_result": "format_professional_result"},
)
builder.add_conditional_edges(
    "admit_chief",
    route_after_chief,
    {"load_paper_sources": "load_paper_sources", "format_professional_result": "format_professional_result"},
)
builder.add_conditional_edges(
    "load_paper_sources",
    route_after_sources,
    {"execute_specialists": "execute_specialists", "format_professional_result": "format_professional_result"},
)
builder.add_edge("execute_specialists", "synthesize_evidence")
builder.add_edge("synthesize_evidence", "compose_professional_response")
builder.add_edge("compose_professional_response", "audit_professional_response")
builder.add_edge("audit_professional_response", "format_professional_result")
builder.add_edge("format_professional_result", END)

graph = builder.compile()


__all__ = [
    "ProfessionalAnalysisState",
    "SAFETY_MARKERS",
    "audit_professional_response",
    "graph",
    "validate_professional_request",
]
