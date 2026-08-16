"""Policy-governed weekly/monthly expiry comparison and paper assessment."""

from __future__ import annotations

from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


Assessment = Literal[
    "CALL",
    "PUT",
    "DEFINED_RISK_SPREAD",
    "NEUTRAL_STRUCTURE",
    "WAIT",
    "NO_TRADE",
]
ReferenceStatus = Literal["VERIFIED_PAPER", "MISSING", "STALE"]


class ExpiryDecisionError(ValueError):
    def __init__(self, code: str, message: str) -> None:
        self.code = code
        super().__init__(message)


class DecisionModel(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)


class ExpiryPolicyManifest(DecisionModel):
    manifest_id: str = Field(min_length=1)
    policy_id: str = Field(min_length=1)
    policy_version: str = Field(pattern=r"^\d+\.\d+\.\d+$")
    provider_id: Literal["internal.expiry.policy"]
    approved: Literal[True]
    paper_only: Literal[True]
    execution_capability: Literal[False]
    content_sha256: str = Field(pattern=r"^[0-9a-f]{64}$")


class ExpiryDecisionPolicy(DecisionModel):
    supported_assessments: tuple[Assessment, ...]
    directional_evidence_min_abs: float = Field(gt=0, le=100)
    directional_confidence_min: float = Field(gt=0, le=1)
    no_trade_confidence_below: float = Field(ge=0, le=1)
    high_event_action: Literal["WAIT"]
    unresolved_conflict_action: Literal["WAIT"]
    missing_critical_reference_action: Literal["WAIT"]
    critical_references: tuple[str, ...] = Field(min_length=1)
    expiry_ranking_weights: dict[str, float]
    action_ranking_weights: dict[str, float]

    @model_validator(mode="after")
    def validate_policy(self) -> "ExpiryDecisionPolicy":
        if set(self.supported_assessments) != {
            "CALL", "PUT", "DEFINED_RISK_SPREAD", "NEUTRAL_STRUCTURE", "WAIT", "NO_TRADE"
        }:
            raise ValueError("policy must admit exactly the six governed assessments")
        if len(self.supported_assessments) != len(set(self.supported_assessments)):
            raise ValueError("supported assessments must be unique")
        if self.no_trade_confidence_below >= self.directional_confidence_min:
            raise ValueError("no-trade threshold must be below directional threshold")
        expected_expiry = {"liquidity", "time_buffer", "oi_balance", "event_buffer"}
        expected_action = {
            "evidence_fit", "confidence_fit", "event_fit", "risk_control", "expiry_feasibility"
        }
        if set(self.expiry_ranking_weights) != expected_expiry:
            raise ValueError("expiry ranking weights are incomplete")
        if set(self.action_ranking_weights) != expected_action:
            raise ValueError("action ranking weights are incomplete")
        for weights in (self.expiry_ranking_weights, self.action_ranking_weights):
            if any(value <= 0 for value in weights.values()) or abs(sum(weights.values()) - 1.0) > 1e-9:
                raise ValueError("ranking weights must be positive and sum to one")
        return self


class ExpiryPolicyDataset(DecisionModel):
    manifest: ExpiryPolicyManifest
    policy: ExpiryDecisionPolicy


def _hash_payload(policy_id: str, policy_version: str, policy: dict[str, Any]) -> str:
    encoded = json.dumps(
        {"policy_id": policy_id, "policy_version": policy_version, "policy": policy},
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=True,
    ).encode("utf-8")
    return sha256(encoded).hexdigest()


class ExpiryDecisionPolicyProvider:
    provider_id = "internal.expiry.policy"

    def __init__(self, path: Path) -> None:
        self.path = path

    def load_policy(self) -> ExpiryPolicyDataset:
        try:
            raw = json.loads(self.path.read_text(encoding="utf-8"))
        except (OSError, UnicodeError, json.JSONDecodeError) as exc:
            raise ExpiryDecisionError(
                "EXPIRY_POLICY_UNAVAILABLE",
                f"expiry policy could not be read: {type(exc).__name__}",
            ) from exc
        try:
            dataset = ExpiryPolicyDataset.model_validate(raw)
        except (TypeError, ValueError) as exc:
            raise ExpiryDecisionError(
                "EXPIRY_POLICY_INVALID", "expiry policy violates its governed contract"
            ) from exc
        manifest = dataset.manifest
        if manifest.provider_id != self.provider_id:
            raise ExpiryDecisionError(
                "EXPIRY_POLICY_PROVIDER_MISMATCH", "expiry policy provider is not admitted"
            )
        actual = _hash_payload(
            manifest.policy_id,
            manifest.policy_version,
            dataset.policy.model_dump(mode="json"),
        )
        if actual != manifest.content_sha256:
            raise ExpiryDecisionError(
                "EXPIRY_POLICY_HASH_MISMATCH", "expiry policy hash does not match its manifest"
            )
        return dataset


def default_expiry_policy_provider() -> ExpiryDecisionPolicyProvider:
    repository_root = Path(__file__).resolve().parents[3]
    return ExpiryDecisionPolicyProvider(
        repository_root
        / "runtime"
        / "configuration"
        / "decision_policies"
        / "expiry_decision_policy_v1.json"
    )


def _parse_time(value: str) -> datetime:
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise ExpiryDecisionError("EXPIRY_CLOCK_INVALID", "decision clocks must be aware")
    return parsed


def _normalize(values: list[float], *, inverse: bool = False) -> list[float]:
    maximum = max(values)
    minimum = min(values)
    if maximum == minimum:
        return [1.0 for _ in values]
    normalized = [(value - minimum) / (maximum - minimum) for value in values]
    return [1.0 - value for value in normalized] if inverse else normalized


def rank_expiries(
    market_analytics: dict[str, Any],
    synthesis: dict[str, Any],
    policy: ExpiryDecisionPolicy,
) -> list[dict[str, Any]]:
    as_of = _parse_time(str(synthesis["as_of"]))
    expiries = list(market_analytics.get("expiry_positioning", []))
    if len(expiries) < 2:
        raise ExpiryDecisionError(
            "EXPIRY_CANDIDATES_INSUFFICIENT", "weekly/monthly comparison needs two expiries"
        )
    event_times = [
        _parse_time(str(record["scheduled_for"]))
        for record in synthesis.get("event_risk", {}).get("records", [])
    ]
    volumes = [float(item["total_option_volume"]) for item in expiries]
    spreads = [float(item["median_bid_ask_spread"]) for item in expiries]
    total_oi = [float(item["total_call_oi"] + item["total_put_oi"]) for item in expiries]
    dtes = [max(0, (datetime.fromisoformat(item["expiry_date"]).date() - as_of.date()).days) for item in expiries]
    event_buffers = [
        max(
            [
                (datetime.fromisoformat(item["expiry_date"]).date() - event.date()).days
                for event in event_times
                if event.date() <= datetime.fromisoformat(item["expiry_date"]).date()
            ]
            or [0]
        )
        for item in expiries
    ]
    volume_scores = _normalize(volumes)
    spread_scores = _normalize(spreads, inverse=True)
    oi_scores = _normalize(total_oi)
    time_scores = _normalize([float(value) for value in dtes])
    event_scores = _normalize([float(value) for value in event_buffers])
    records: list[dict[str, Any]] = []
    weights = policy.expiry_ranking_weights
    for index, item in enumerate(expiries):
        liquidity = 0.45 * volume_scores[index] + 0.30 * spread_scores[index] + 0.25 * oi_scores[index]
        oi_balance = max(0.0, 1.0 - abs(float(item["pcr_oi"]) - 1.0))
        components = {
            "liquidity": round(liquidity, 4),
            "time_buffer": round(time_scores[index], 4),
            "oi_balance": round(oi_balance, 4),
            "event_buffer": round(event_scores[index], 4),
        }
        score = round(sum(components[name] * weights[name] for name in weights), 4)
        records.append(
            {
                "expiry_id": item["expiry_id"],
                "expiry_kind": item["expiry_kind"],
                "expiry_date": item["expiry_date"],
                "days_to_expiry": dtes[index],
                "days_after_latest_known_event": event_buffers[index],
                "atm_iv": item["atm_iv"],
                "pcr_oi": item["pcr_oi"],
                "total_option_volume": item["total_option_volume"],
                "median_bid_ask_spread": item["median_bid_ask_spread"],
                "component_scores": components,
                "expiry_robustness_score": score,
                "comparison_boundary": "PAPER_REFERENCE_ONLY_NOT_EXECUTABLE",
            }
        )
    ranked = sorted(records, key=lambda item: (-item["expiry_robustness_score"], item["expiry_date"]))
    return [{**item, "rank": index + 1} for index, item in enumerate(ranked)]


def _action_features(
    assessment: Assessment,
    score: float,
    confidence: float,
    event_level: str,
    expiry_feasibility: float,
) -> dict[str, float]:
    abs_fit = min(abs(score) / 50.0, 1.0)
    low_event = 1.0 if event_level == "LOW" else 0.4 if event_level == "MEDIUM" else 0.0
    features = {
        "CALL": {
            "evidence_fit": max(score, 0.0) / 50.0,
            "confidence_fit": confidence,
            "event_fit": low_event,
            "risk_control": 0.35,
            "expiry_feasibility": expiry_feasibility,
        },
        "PUT": {
            "evidence_fit": max(-score, 0.0) / 50.0,
            "confidence_fit": confidence,
            "event_fit": low_event,
            "risk_control": 0.35,
            "expiry_feasibility": expiry_feasibility,
        },
        "DEFINED_RISK_SPREAD": {
            "evidence_fit": min(1.0, 0.1 + 0.6 * abs_fit),
            "confidence_fit": confidence,
            "event_fit": low_event,
            "risk_control": 0.8,
            "expiry_feasibility": expiry_feasibility,
        },
        "NEUTRAL_STRUCTURE": {
            "evidence_fit": 1.0 - abs_fit,
            "confidence_fit": confidence,
            "event_fit": low_event,
            "risk_control": 0.65,
            "expiry_feasibility": expiry_feasibility,
        },
        "WAIT": {
            "evidence_fit": 1.0 - abs_fit,
            "confidence_fit": 1.0 - confidence,
            "event_fit": 1.0 if event_level == "HIGH" else 0.4 if event_level == "MEDIUM" else 0.0,
            "risk_control": 1.0,
            "expiry_feasibility": 0.5,
        },
        "NO_TRADE": {
            "evidence_fit": max(0.0, 1.0 - abs_fit) * 0.6,
            "confidence_fit": 1.0 - confidence,
            "event_fit": 0.9 if event_level == "HIGH" else 0.3 if event_level == "MEDIUM" else 0.0,
            "risk_control": 1.0,
            "expiry_feasibility": 0.0,
        },
    }[assessment]
    return {name: round(max(0.0, min(1.0, value)), 4) for name, value in features.items()}


def build_expiry_decision(
    policy_dataset: ExpiryPolicyDataset,
    market_analytics: dict[str, Any],
    synthesis: dict[str, Any],
    reference_status: dict[str, ReferenceStatus],
) -> dict[str, Any]:
    policy = policy_dataset.policy
    if synthesis.get("analysis_status") != "COMPLETE_PAPER_MULTI_SOURCE_ANALYSIS":
        raise ExpiryDecisionError(
            "PROFESSIONAL_ANALYSIS_INCOMPLETE", "expiry decision requires complete synthesis"
        )
    if synthesis.get("data_quality", {}).get("freshness") != "PASS":
        raise ExpiryDecisionError("DECISION_DATA_STALE", "expiry evidence is not fresh")
    if set(reference_status) != set(policy.critical_references):
        raise ExpiryDecisionError(
            "REFERENCE_REGISTER_INCOMPLETE", "critical reference register is incomplete"
        )
    rankings = rank_expiries(market_analytics, synthesis, policy)
    weighted = float(synthesis["weighted_evidence_score"])
    confidence = float(synthesis["confidence"]["score"])
    event_level = str(synthesis["event_risk"]["risk_level"])
    conflicts = list(synthesis.get("conflicts", []))
    missing = sorted(name for name, status in reference_status.items() if status != "VERIFIED_PAPER")
    gates = [
        {"gate": "data_quality", "status": "PASS", "detail": "Synthesis freshness and completeness passed."},
        {"gate": "directional_strength", "status": "PASS" if abs(weighted) >= policy.directional_evidence_min_abs else "BLOCKED", "detail": f"Absolute evidence {abs(weighted):.2f}; minimum {policy.directional_evidence_min_abs:.2f}."},
        {"gate": "directional_confidence", "status": "PASS" if confidence >= policy.directional_confidence_min else "BLOCKED", "detail": f"Confidence {confidence:.2f}; minimum {policy.directional_confidence_min:.2f}."},
        {"gate": "event_risk", "status": "BLOCKED" if event_level == "HIGH" else "PASS", "detail": f"Known event risk is {event_level}."},
        {"gate": "cross_domain_conflict", "status": "BLOCKED" if conflicts else "PASS", "detail": f"Unresolved conflict count: {len(conflicts)}."},
        {"gate": "critical_references", "status": "BLOCKED" if missing else "PASS", "detail": "Missing or stale: " + (", ".join(missing) if missing else "none") + "."},
    ]
    directional_ready = (
        abs(weighted) >= policy.directional_evidence_min_abs
        and confidence >= policy.directional_confidence_min
        and event_level != "HIGH"
        and not missing
        and not conflicts
    )
    wait_required = (
        confidence >= policy.no_trade_confidence_below
        and (event_level == "HIGH" or bool(missing) or bool(conflicts))
    )
    no_trade_required = confidence < policy.no_trade_confidence_below
    eligibility: dict[Assessment, tuple[bool, list[str]]] = {}
    for assessment in policy.supported_assessments:
        blockers: list[str] = []
        if assessment == "CALL":
            if not directional_ready or weighted < policy.directional_evidence_min_abs:
                blockers.append("bullish directional gates did not pass")
        elif assessment == "PUT":
            if not directional_ready or weighted > -policy.directional_evidence_min_abs:
                blockers.append("bearish directional gates did not pass")
        elif assessment == "DEFINED_RISK_SPREAD":
            if not directional_ready:
                blockers.append("defined-risk directional gates did not pass")
        elif assessment == "NEUTRAL_STRUCTURE":
            if abs(weighted) >= policy.directional_evidence_min_abs or confidence < policy.directional_confidence_min or event_level == "HIGH" or missing:
                blockers.append("neutral-structure gates did not pass")
        elif assessment == "WAIT":
            if not wait_required or no_trade_required:
                blockers.append("wait gate is not active")
        elif assessment == "NO_TRADE":
            if not no_trade_required and wait_required:
                blockers.append("WAIT is the more specific capital-preservation outcome")
        eligibility[assessment] = (not blockers, blockers)
    best_expiry_score = float(rankings[0]["expiry_robustness_score"])
    candidates: list[dict[str, Any]] = []
    action_weights = policy.action_ranking_weights
    for assessment in policy.supported_assessments:
        features = _action_features(
            assessment, weighted, confidence, event_level, best_expiry_score
        )
        score = round(sum(features[name] * action_weights[name] for name in action_weights), 4)
        is_eligible, blockers = eligibility[assessment]
        candidates.append(
            {
                "assessment": assessment,
                "features": features,
                "advisory_score": score,
                "eligibility": "ELIGIBLE" if is_eligible else "INELIGIBLE",
                "blockers": blockers,
                "not_a_probability": True,
            }
        )
    eligible = [item for item in candidates if item["eligibility"] == "ELIGIBLE"]
    if not eligible:
        selected: Assessment = "NO_TRADE"
    else:
        selected = max(eligible, key=lambda item: (item["advisory_score"], item["assessment"]))["assessment"]
    selected_expiry = rankings[0] if selected not in {"WAIT", "NO_TRADE"} else None
    rationale = [
        f"Aggregate evidence is {synthesis['aggregate_evidence']} at {weighted:+.2f}.",
        f"Confidence is {synthesis['confidence']['label']} ({confidence:.2f}).",
        f"Known event risk is {event_level}.",
        f"Critical missing/stale reference count is {len(missing)}.",
        f"{rankings[0]['expiry_kind']} ranks first for paper re-evaluation robustness.",
    ]
    return {
        "decision_contract": "GOVERNED_EXPIRY_DECISION_V1",
        "decision_status": "COMPLETE_PAPER_ASSESSMENT",
        "assessment": selected,
        "assessment_scope": "PAPER_DECISION_SUPPORT_NOT_FINANCIAL_ADVICE",
        "selected_expiry": selected_expiry,
        "reevaluation_expiry_reference": rankings[0],
        "expiry_rankings": rankings,
        "candidate_assessments": candidates,
        "decision_gates": gates,
        "critical_reference_status": reference_status,
        "missing_or_stale_references": missing,
        "rationale": rationale,
        "contrary_evidence_register": synthesis["contrary_evidence_register"],
        "unknowns": synthesis["unknowns"],
        "policy_identity": {
            "manifest_id": policy_dataset.manifest.manifest_id,
            "policy_id": policy_dataset.manifest.policy_id,
            "policy_version": policy_dataset.manifest.policy_version,
            "policy_hash": policy_dataset.manifest.content_sha256,
        },
        "execution_boundary": {
            "executable": False,
            "broker_transmission_status": "NOT_SENT_TO_BROKER",
            "execution_status": "NOT_AN_EXECUTION",
            "mutation_status": "NO_REAL_MUTATION_PERFORMED",
        },
    }


def _chart(
    chart_id: str,
    chart_type: str,
    title: str,
    description: str,
    axes: dict[str, Any],
    series: list[dict[str, Any]],
    data: list[dict[str, Any]],
) -> dict[str, Any]:
    return {
        "chart_id": chart_id,
        "chart_spec_version": "EXPIRY_DECISION_CHART_V1",
        "chart_type": chart_type,
        "title": title,
        "description": description,
        "axes": axes,
        "series": series,
        "data": data,
        "accessibility_summary": description,
    }


def build_expiry_decision_charts(decision: dict[str, Any]) -> dict[str, Any]:
    expiry_rows = [
        {
            "expiry_kind": item["expiry_kind"],
            "score": round(item["expiry_robustness_score"] * 100, 2),
            "days_to_expiry": item["days_to_expiry"],
        }
        for item in decision["expiry_rankings"]
    ]
    action_rows = [
        {
            "assessment": item["assessment"],
            "score": round(item["advisory_score"] * 100, 2),
            "eligible": 1 if item["eligibility"] == "ELIGIBLE" else 0,
        }
        for item in decision["candidate_assessments"]
    ]
    gate_rows = [
        {"gate": item["gate"], "pass": 1 if item["status"] == "PASS" else 0}
        for item in decision["decision_gates"]
    ]
    charts = [
        _chart(
            "expiry-robustness", "COLUMN", "Weekly versus monthly expiry robustness",
            "Paper-only normalized robustness comparison; this is not expected return or probability.",
            {"x": {"field": "expiry_kind", "label": "Expiry kind"}, "y": {"field": "score", "label": "Robustness score", "domain": [0, 100]}},
            [{"kind": "column", "field": "score", "label": "Robustness score"}], expiry_rows,
        ),
        _chart(
            "assessment-ranking", "COLUMN", "Governed assessment candidates",
            "Policy-weighted paper assessment scores; ineligible candidates remain visible with blockers.",
            {"x": {"field": "assessment", "label": "Assessment"}, "y": {"field": "score", "label": "Advisory score", "domain": [0, 100]}},
            [{"kind": "column", "field": "score", "label": "Advisory score"}], action_rows,
        ),
        _chart(
            "decision-gates", "BINARY_COLUMN", "Decision gate status",
            "Pass/block status for data, direction, confidence, events, conflicts, and reference completeness.",
            {"x": {"field": "gate", "label": "Gate"}, "y": {"field": "pass", "label": "Pass", "domain": [0, 1]}},
            [{"kind": "column", "field": "pass", "label": "Pass=1, Blocked=0"}], gate_rows,
        ),
    ]
    expiry_values = ", ".join(f"{row['score']:g}" for row in expiry_rows)
    action_values = ", ".join(f"{row['score']:g}" for row in action_rows)
    markdown = [
        {
            "chart_id": "expiry-robustness-visible",
            "series_order": ", ".join(row["expiry_kind"] for row in expiry_rows),
            "mermaid": "\n".join((
                "```mermaid", "xychart-beta",
                '    x-axis "Expiry" [' + ", ".join(row["expiry_kind"] for row in expiry_rows) + "]",
                '    y-axis "Robustness score" 0 --> 100', f"    bar [{expiry_values}]", "```",
            )),
        },
        {
            "chart_id": "assessment-ranking-visible",
            "series_order": ", ".join(row["assessment"] for row in action_rows),
            "mermaid": "\n".join((
                "```mermaid", "xychart-beta",
                '    x-axis "Assessment" [Call, Put, Spread, Neutral, Wait, NoTrade]',
                '    y-axis "Advisory score" 0 --> 100', f"    bar [{action_values}]", "```",
            )),
        },
    ]
    return {
        "chart_bundle_contract": "GOVERNED_EXPIRY_DECISION_CHART_BUNDLE_V1",
        "render_status": "RENDER_READY",
        "chart_count": len(charts),
        "charts": charts,
        "visible_markdown_chart_count": len(markdown),
        "markdown_visualizations": markdown,
        "selected_assessment": decision["assessment"],
        "execution_boundary": "PAPER_ASSESSMENT_NOT_EXECUTABLE",
    }


__all__ = [
    "ExpiryDecisionError",
    "ExpiryDecisionPolicyProvider",
    "ExpiryPolicyDataset",
    "build_expiry_decision",
    "build_expiry_decision_charts",
    "default_expiry_policy_provider",
    "rank_expiries",
]
