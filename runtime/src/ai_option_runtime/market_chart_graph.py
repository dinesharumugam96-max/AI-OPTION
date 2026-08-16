"""Chief-owned paper market analysis and professional chart-bundle workflow."""

from __future__ import annotations

from functools import lru_cache
from typing import Any, Literal, TypedDict

from langgraph.graph import END, START, StateGraph

from ai_option_runtime.agents.models import AgentTask
from ai_option_runtime.agents.registry import build_agent_registry
from ai_option_runtime.market_intelligence import (
    MarketDataError,
    PaperMarketDataset,
    analyze_snapshot,
    build_market_chart_bundle,
    default_paper_provider,
)


SAFETY_MARKERS = (
    "PAPER_DATA_ONLY",
    "NOT_CURRENT_MARKET_DATA",
    "NO_DIRECTIONAL_TRADE_DECISION",
    "NOT_SENT_TO_BROKER",
    "NOT_EXECUTABLE",
    "NOT_AN_EXECUTION",
    "NO_REAL_MUTATION_PERFORMED",
)


class MarketChartState(TypedDict, total=False):
    normalized_user_request: str
    tenant_id: str
    chat_intent: str
    task: dict[str, Any]
    market_request_validation_status: str
    chief_admission_status: str
    dataset: dict[str, Any]
    dataset_status: str
    market_agent_result: dict[str, Any]
    analytics: dict[str, Any]
    chart_bundle: dict[str, Any]
    chief_result: dict[str, Any]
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
    market_chart_error: dict[str, str]


def _error(error_type: str, message: str) -> dict[str, str]:
    return {"error_type": error_type, "message": message}


@lru_cache(maxsize=1)
def _registry() -> dict[str, Any]:
    return build_agent_registry()


def validate_market_chart_request(state: MarketChartState) -> dict[str, Any]:
    if (
        state.get("chat_intent") != "MARKET_CHART_ANALYSIS"
        or not str(state.get("normalized_user_request", "")).strip()
        or not isinstance(state.get("task"), dict)
    ):
        return {
            "market_request_validation_status": "FAILED",
            "source_validation_status": "FAILED",
            "response_generation_status": "FAILED",
            "response_audit_status": "FAILED",
            "market_chart_error": _error(
                "INVALID_MARKET_CHART_REQUEST",
                "paper market charting requires an admitted query and Chief task",
            ),
        }
    try:
        task = AgentTask.model_validate(state["task"])
    except (TypeError, ValueError):
        return {
            "market_request_validation_status": "FAILED",
            "source_validation_status": "FAILED",
            "response_generation_status": "FAILED",
            "response_audit_status": "FAILED",
            "market_chart_error": _error(
                "INVALID_MARKET_CHART_TASK",
                "the Chief market chart task violates its contract",
            ),
        }
    if task.recipient_agent_id != "AGT-CHIEF-001":
        return {
            "market_request_validation_status": "FAILED",
            "source_validation_status": "FAILED",
            "response_generation_status": "FAILED",
            "response_audit_status": "FAILED",
            "market_chart_error": _error(
                "INVALID_MARKET_CHART_OWNER",
                "market charting must remain Chief-owned",
            ),
        }
    return {
        "market_request_validation_status": "PASS",
        "chief_admission_status": "PENDING",
        "dataset_status": "PENDING",
        "source_validation_status": "PENDING",
        "response_generation_status": "PENDING",
        "response_audit_status": "PENDING",
        "market_chart_error": {},
    }


def route_after_validation(
    state: MarketChartState,
) -> Literal["admit_chief", "format_market_chart_result"]:
    if state.get("market_request_validation_status") == "PASS":
        return "admit_chief"
    return "format_market_chart_result"


def admit_chief(state: MarketChartState) -> dict[str, Any]:
    try:
        parent = AgentTask.model_validate(state["task"])
        _registry()["AGT-CHIEF-001"].admit_orchestration(parent)
    except Exception as exc:
        return {
            "chief_admission_status": "FAILED",
            "source_validation_status": "FAILED",
            "response_generation_status": "FAILED",
            "response_audit_status": "FAILED",
            "market_chart_error": _error(
                "CHIEF_MARKET_ADMISSION_FAILED",
                f"Chief admission failed safely: {type(exc).__name__}",
            ),
        }
    return {"chief_admission_status": "PASS"}


def route_after_chief_admission(
    state: MarketChartState,
) -> Literal["load_paper_market_data", "format_market_chart_result"]:
    if state.get("chief_admission_status") == "PASS":
        return "load_paper_market_data"
    return "format_market_chart_result"


def load_paper_market_data(state: MarketChartState) -> dict[str, Any]:
    del state
    try:
        dataset = default_paper_provider().load_snapshot()
    except MarketDataError as exc:
        return {
            "dataset_status": "FAILED",
            "source_validation_status": "FAILED",
            "response_generation_status": "FAILED",
            "response_audit_status": "FAILED",
            "market_chart_error": _error(exc.code, str(exc)),
        }
    return {
        "dataset": dataset.model_dump(mode="json"),
        "dataset_status": "PASS",
        "source_validation_status": "PASS",
    }


def route_after_dataset(
    state: MarketChartState,
) -> Literal["observe_market_snapshot", "format_market_chart_result"]:
    if state.get("dataset_status") == "PASS":
        return "observe_market_snapshot"
    return "format_market_chart_result"


def _market_task(parent: AgentTask, dataset: PaperMarketDataset) -> AgentTask:
    snapshot = dataset.snapshot
    manifest = dataset.manifest
    evidence = {
        "evidence_id": f"evidence-{manifest.content_sha256[:20]}",
        "provenance": {
            "source_id": manifest.dataset_id,
            "location": "runtime/configuration/datasets/market_intelligence_paper_v1.json",
            "content_hash": manifest.content_sha256,
            "source_version": manifest.dataset_version,
            "retrieved_at": snapshot.as_of.isoformat(),
            "trust": "approved_internal_paper_fixture",
        },
        "claim_ids": ["paper-data-identity", "paper-snapshot-values"],
        "score": 1.0,
        "fresh": True,
    }
    fields = {
        "spot": snapshot.spot,
        "latest_close": snapshot.bars[-1].close,
        "bar_count": len(snapshot.bars),
        "option_chain_count": len(snapshot.option_chains),
    }
    observations = [
        {
            "source_id": manifest.provider_id,
            "instrument_id": snapshot.underlying,
            "field": field,
            "value": value,
            "event_time": snapshot.as_of.isoformat(),
        }
        for field, value in fields.items()
    ]
    return AgentTask.model_validate(
        {
            "request_id": f"{parent.request_id}-market",
            "message_id": f"{parent.message_id}-market",
            "correlation_id": parent.correlation_id,
            "causation_id": parent.message_id,
            "delegation_id": f"{parent.delegation_id}-market",
            "tenant_id": parent.tenant_id,
            "run_id": parent.run_id,
            "task_id": f"{parent.task_id}-market",
            "recipient_agent_id": "AGT-MKT-001",
            "operation": "observe_market",
            "objective": "Normalize the admitted paper market snapshot",
            "authority_context": {
                "context_id": f"{parent.authority_context.context_id}-market",
                "tenant_id": parent.tenant_id,
                "principal_id": parent.authority_context.principal_id,
                "agent_id": "AGT-MKT-001",
                "granted": ["observe"],
                "allowed_tools": [],
                "allowed_resources": [],
            },
            "payload": {
                "data_manifest": {
                    "manifest_id": manifest.manifest_id,
                    "approved": True,
                    "tenant_id": parent.tenant_id,
                    "allowed_sources": [manifest.provider_id],
                    "allowed_fields": list(fields),
                    "clock_mode": "PAPER_SNAPSHOT",
                    "simulated_as_of": snapshot.as_of.isoformat(),
                    "max_age_seconds": 0,
                    "max_future_skew_seconds": 0,
                },
                "requested_fields": list(fields),
                "observations": observations,
            },
            "evidence": [evidence],
            "schema_version": "1.0.0",
        }
    )


def observe_market_snapshot(state: MarketChartState) -> dict[str, Any]:
    parent = AgentTask.model_validate(state["task"])
    dataset = PaperMarketDataset.model_validate(state["dataset"])
    result = _registry()["AGT-MKT-001"].execute(_market_task(parent, dataset))
    return {"market_agent_result": result.model_dump(mode="json")}


def compute_market_analytics(state: MarketChartState) -> dict[str, Any]:
    dataset = PaperMarketDataset.model_validate(state["dataset"])
    return {"analytics": analyze_snapshot(dataset)}


def build_professional_charts(state: MarketChartState) -> dict[str, Any]:
    dataset = PaperMarketDataset.model_validate(state["dataset"])
    return {"chart_bundle": build_market_chart_bundle(dataset)}


def _render_response(
    dataset: PaperMarketDataset,
    analytics: dict[str, Any],
    charts: dict[str, Any],
) -> str:
    lines = [
        f"## {analytics['underlying']} paper market analysis",
        "",
        f"Data: {dataset.manifest.data_status}; as of {analytics['as_of']}; timeframe {analytics['timeframe']}.",
        "",
        "### Price and technical evidence",
        "",
        f"- Latest close: {analytics['latest_close']:,.2f}",
        f"- EMA 9: {analytics['ema_9']:,.2f}",
        f"- SMA 20: {analytics['sma_20']:,.2f}",
        f"- RSI 14: {analytics['rsi_14']:.2f}",
        f"- ATR 14: {analytics['atr_14']:,.2f} points",
        f"- Trend evidence: {analytics['trend_evidence']}",
        f"- Recent support/resistance references: {analytics['recent_support_reference']:,.2f} / {analytics['recent_resistance_reference']:,.2f}",
        "",
        "### Options positioning by expiry",
        "",
    ]
    for expiry in analytics["expiry_positioning"]:
        lines.append(
            "- "
            + f"{expiry['expiry_kind']} {expiry['expiry_date']}: "
            + f"PCR OI {expiry['pcr_oi']:.4f}; call wall {expiry['call_oi_wall']:,.0f}; "
            + f"put wall {expiry['put_oi_wall']:,.0f}; ATM IV {expiry['atm_iv']:.2f}%; "
            + f"max-pain reference {expiry['max_pain']['strike']:,.0f}."
        )
    lines.extend(
        [
            "",
            "### Chart bundle",
            "",
            f"{charts['chart_count']} render-ready charts: price candles with EMA/SMA, volume, RSI, and weekly/monthly OI, OI-change, and IV-smile charts.",
        ]
    )
    for chart in charts["markdown_visualizations"]:
        lines.extend(
            [
                "",
                f"Series order: {chart['series_order']}.",
                "",
                chart["mermaid"],
            ]
        )
    lines.extend(
        [
            "",
            "Decision boundary: this milestone describes supplied paper evidence and does not issue a Call, Put, strategy, entry, or expiry recommendation.",
            "",
            "Safety: " + ", ".join(SAFETY_MARKERS) + ".",
        ]
    )
    return "\n".join(lines)


def compose_market_chart_response(state: MarketChartState) -> dict[str, Any]:
    parent = AgentTask.model_validate(state["task"])
    dataset = PaperMarketDataset.model_validate(state["dataset"])
    market = state.get("market_agent_result", {})
    analytics = state.get("analytics", {})
    charts = state.get("chart_bundle", {})
    if (
        market.get("status") != "COMPLETE"
        or market.get("data", {}).get("market_data_status")
        != "PAPER_SNAPSHOT_CURRENT"
        or analytics.get("analysis_status")
        != "COMPLETE_DESCRIPTIVE_PAPER_ANALYSIS"
        or charts.get("render_status") != "RENDER_READY"
    ):
        return {
            "response_generation_status": "FAILED",
            "response_audit_status": "FAILED",
            "market_chart_error": _error(
                "MARKET_CHART_SOURCE_INCOMPLETE",
                "market observation, analytics, or chart generation was incomplete",
            ),
        }
    chief_task = parent.model_copy(
        update={
            "payload": {
                **parent.payload,
                "specialist_results": [market],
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
            "market_chart_error": _error(
                "CHIEF_MARKET_SYNTHESIS_FAILED",
                "Chief did not release the market chart synthesis",
            ),
        }
    result = {
        "response_contract": "GOVERNED_MARKET_CHART_RESPONSE_V1",
        "analysis_scope": "PAPER_MARKET_ANALYSIS_ONLY",
        "data_identity": {
            "manifest_id": dataset.manifest.manifest_id,
            "dataset_id": dataset.manifest.dataset_id,
            "dataset_version": dataset.manifest.dataset_version,
            "dataset_hash": dataset.manifest.content_sha256,
            "provider_id": dataset.manifest.provider_id,
            "data_status": dataset.manifest.data_status,
            "as_of": dataset.snapshot.as_of.isoformat(),
        },
        "market_observation": market,
        "analytics": analytics,
        "chart_bundle": charts,
        "orchestration": {
            "owner": "AGT-CHIEF-001",
            "specialists": ["AGT-MKT-001"],
            "routing_status": "CHIEF_OWNED",
            "chief_result_id": chief.result_id,
        },
        "safety": {
            "data_boundary": "PAPER_DATA_ONLY_NOT_CURRENT_MARKET_DATA",
            "decision_status": "NO_DIRECTIONAL_TRADE_DECISION",
            "broker_transmission_status": "NOT_SENT_TO_BROKER",
            "execution_status": "NOT_AN_EXECUTION",
            "mutation_status": "NO_REAL_MUTATION_PERFORMED",
        },
    }
    return {
        "chief_result": chief.model_dump(mode="json"),
        "response_generation_status": "GENERATED",
        "response_audit_status": "PENDING",
        "result": result,
        "user_response": _render_response(dataset, analytics, charts),
        "market_chart_error": {},
    }


def audit_market_chart_response(state: MarketChartState) -> dict[str, Any]:
    result = state.get("result", {})
    charts = result.get("chart_bundle", {}) if isinstance(result, dict) else {}
    mismatches: list[str] = []
    if state.get("source_validation_status") != "PASS":
        mismatches.append("source_validation_status")
    if state.get("response_generation_status") != "GENERATED":
        mismatches.append("response_generation_status")
    if result.get("response_contract") != "GOVERNED_MARKET_CHART_RESPONSE_V1":
        mismatches.append("response_contract")
    if result.get("analysis_scope") != "PAPER_MARKET_ANALYSIS_ONLY":
        mismatches.append("analysis_scope")
    if result.get("orchestration", {}).get("owner") != "AGT-CHIEF-001":
        mismatches.append("orchestration.owner")
    if charts.get("render_status") != "RENDER_READY" or charts.get("chart_count", 0) < 3:
        mismatches.append("chart_bundle")
    if charts.get("visible_markdown_chart_count", 0) < 3:
        mismatches.append("chart_bundle.markdown_visualizations")
    for item in charts.get("markdown_visualizations", []):
        if "xychart-beta" not in item.get("mermaid", ""):
            mismatches.append(f"markdown_chart.{item.get('chart_id', 'unknown')}")
    for chart in charts.get("charts", []):
        if not chart.get("axes") or not chart.get("series") or not chart.get(
            "accessibility_summary"
        ):
            mismatches.append(f"chart.{chart.get('chart_id', 'unknown')}")
    text = state.get("user_response", "")
    for marker in SAFETY_MARKERS:
        if marker not in text:
            mismatches.append(f"user_response.{marker}")
    if mismatches:
        return {
            "response_audit_status": "FAILED",
            "market_chart_error": _error(
                "MARKET_CHART_RESPONSE_AUDIT_FAILED",
                "unsafe or incomplete market chart fields: "
                + ", ".join(dict.fromkeys(mismatches)),
            ),
        }
    return {"response_audit_status": "PASS", "market_chart_error": {}}


def format_market_chart_result(state: MarketChartState) -> dict[str, Any]:
    if state.get("response_audit_status") == "PASS":
        return {
            "status": "COMPLETE",
            "response_status": "COMPLETE",
            "response_scope_status": "PAPER_MARKET_ANALYSIS_ONLY",
            "broker_transmission_status": "NOT_SENT_TO_BROKER",
            "real_order_status": "NOT_CREATED",
            "real_portfolio_mutation_status": "NOT_PERFORMED",
            "mutation_status": "NO_REAL_MUTATION_PERFORMED",
            "execution_status": "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
        }
    error = state.get(
        "market_chart_error",
        _error("MARKET_CHART_PIPELINE_FAILED", "market charting failed closed"),
    )
    return {
        "status": "REJECTED",
        "response_status": "REJECTED",
        "response_scope_status": "NOT_RELEASED",
        "user_response": (
            "The paper market analysis was withheld because its data identity, "
            "analytics, chart contract, or safety audit did not pass. No broker "
            "transmission, order, execution, or mutation occurred."
        ),
        "result": error,
        "broker_transmission_status": "NOT_SENT_TO_BROKER",
        "real_order_status": "NOT_CREATED",
        "real_portfolio_mutation_status": "NOT_PERFORMED",
        "mutation_status": "NO_REAL_MUTATION_PERFORMED",
        "execution_status": "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
    }


builder = StateGraph(MarketChartState)
builder.add_node("validate_market_chart_request", validate_market_chart_request)
builder.add_node("admit_chief", admit_chief)
builder.add_node("load_paper_market_data", load_paper_market_data)
builder.add_node("observe_market_snapshot", observe_market_snapshot)
builder.add_node("compute_market_analytics", compute_market_analytics)
builder.add_node("build_professional_charts", build_professional_charts)
builder.add_node("compose_market_chart_response", compose_market_chart_response)
builder.add_node("audit_market_chart_response", audit_market_chart_response)
builder.add_node("format_market_chart_result", format_market_chart_result)
builder.add_edge(START, "validate_market_chart_request")
builder.add_conditional_edges(
    "validate_market_chart_request",
    route_after_validation,
    {
        "admit_chief": "admit_chief",
        "format_market_chart_result": "format_market_chart_result",
    },
)
builder.add_conditional_edges(
    "admit_chief",
    route_after_chief_admission,
    {
        "load_paper_market_data": "load_paper_market_data",
        "format_market_chart_result": "format_market_chart_result",
    },
)
builder.add_conditional_edges(
    "load_paper_market_data",
    route_after_dataset,
    {
        "observe_market_snapshot": "observe_market_snapshot",
        "format_market_chart_result": "format_market_chart_result",
    },
)
builder.add_edge("observe_market_snapshot", "compute_market_analytics")
builder.add_edge("compute_market_analytics", "build_professional_charts")
builder.add_edge("build_professional_charts", "compose_market_chart_response")
builder.add_edge("compose_market_chart_response", "audit_market_chart_response")
builder.add_edge("audit_market_chart_response", "format_market_chart_result")
builder.add_edge("format_market_chart_result", END)

graph = builder.compile()


__all__ = [
    "MarketChartState",
    "SAFETY_MARKERS",
    "audit_market_chart_response",
    "graph",
    "validate_market_chart_request",
]
