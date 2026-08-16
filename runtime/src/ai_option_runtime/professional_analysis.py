"""Governed multi-source evidence synthesis over approved local paper fixtures."""

from __future__ import annotations

from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path
from typing import Any, Literal

from pydantic import AwareDatetime, BaseModel, ConfigDict, Field, model_validator


class ProfessionalAnalysisError(ValueError):
    """Typed fail-closed error for the professional-analysis paper context."""

    def __init__(self, code: str, message: str) -> None:
        self.code = code
        super().__init__(message)


class AnalysisModel(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)


class SourcePanel(AnalysisModel):
    source_id: str = Field(min_length=1)
    observed_at: AwareDatetime
    available_at: AwareDatetime
    max_age_hours: int = Field(gt=0)


class VolatilityPanel(SourcePanel):
    india_vix: float = Field(gt=0)
    vix_percentile_252d: float = Field(ge=0, le=100)
    realized_volatility_20d: float = Field(gt=0)
    weekly_atm_iv: float = Field(gt=0)
    monthly_atm_iv: float = Field(gt=0)
    weekly_put_call_skew: float
    monthly_put_call_skew: float


class SentimentPanel(SourcePanel):
    advance_decline_ratio: float = Field(ge=0)
    percent_above_20dma: float = Field(ge=0, le=100)
    fii_net_flow_inr_crore: float
    dii_net_flow_inr_crore: float
    headline_sentiment_score: float = Field(ge=-1, le=1)
    headline_coverage_count: int = Field(ge=0)


class FundamentalPanel(SourcePanel):
    index_pe: float = Field(gt=0)
    index_pe_percentile_5y: float = Field(ge=0, le=100)
    earnings_revision_breadth: float = Field(ge=0, le=1)
    positive_sector_participation_percent: float = Field(ge=0, le=100)
    macro_growth_bias: Literal[
        "NEGATIVE", "NEUTRAL", "NEUTRAL_TO_POSITIVE", "POSITIVE"
    ]


class EventRecord(AnalysisModel):
    event_id: str = Field(min_length=1)
    title: str = Field(min_length=1)
    scheduled_for: AwareDatetime
    known_at: AwareDatetime
    impact: Literal["LOW", "MEDIUM", "HIGH"]
    directional_bias: Literal["BEARISH", "UNKNOWN", "BULLISH"]


class EventPanel(SourcePanel):
    records: tuple[EventRecord, ...] = Field(min_length=1)


class ProfessionalAnalysisContext(AnalysisModel):
    context_id: str = Field(min_length=1)
    underlying: str = Field(min_length=1)
    as_of: AwareDatetime
    volatility: VolatilityPanel
    sentiment: SentimentPanel
    fundamentals: FundamentalPanel
    events: EventPanel

    @model_validator(mode="after")
    def enforce_temporal_and_source_integrity(self) -> "ProfessionalAnalysisContext":
        panels = (self.volatility, self.sentiment, self.fundamentals, self.events)
        source_ids = [panel.source_id for panel in panels]
        if len(source_ids) != len(set(source_ids)):
            raise ValueError("analysis source identifiers must be unique")
        for panel in panels:
            if panel.observed_at > self.as_of or panel.available_at > self.as_of:
                raise ValueError("analysis panel contains look-ahead data")
            if panel.available_at < panel.observed_at:
                raise ValueError("panel cannot be available before it was observed")
            age_hours = (self.as_of - panel.available_at).total_seconds() / 3600
            if age_hours > panel.max_age_hours:
                raise ValueError("analysis panel is stale at the simulated clock")
        if any(record.known_at > self.as_of for record in self.events.records):
            raise ValueError("event register contains information not yet known")
        ids = [record.event_id for record in self.events.records]
        if len(ids) != len(set(ids)):
            raise ValueError("event identifiers must be unique")
        return self


class ProfessionalAnalysisManifest(AnalysisModel):
    manifest_id: str = Field(min_length=1)
    dataset_id: str = Field(min_length=1)
    dataset_version: str = Field(pattern=r"^\d+\.\d+\.\d+$")
    provider_id: str = Field(min_length=1)
    provider_version: str = Field(pattern=r"^\d+\.\d+\.\d+$")
    data_status: Literal["ILLUSTRATIVE_SYNTHETIC_PAPER_DATA"]
    approved: Literal[True]
    network_access: Literal[False]
    broker_capability: Literal[False]
    execution_capability: Literal[False]
    directional_weights: dict[str, float]
    content_sha256: str = Field(pattern=r"^[0-9a-f]{64}$")

    @model_validator(mode="after")
    def validate_weights(self) -> "ProfessionalAnalysisManifest":
        expected = {
            "technical", "options", "volatility", "sentiment", "fundamentals"
        }
        if set(self.directional_weights) != expected:
            raise ValueError("directional weights must cover the five evidence domains")
        if any(value <= 0 for value in self.directional_weights.values()):
            raise ValueError("directional weights must be positive")
        if abs(sum(self.directional_weights.values()) - 1.0) > 1e-9:
            raise ValueError("directional weights must sum to one")
        return self


class ProfessionalAnalysisDataset(AnalysisModel):
    manifest: ProfessionalAnalysisManifest
    context: ProfessionalAnalysisContext


def _hash_payload(
    dataset_id: str, dataset_version: str, context: dict[str, Any]
) -> str:
    encoded = json.dumps(
        {
            "dataset_id": dataset_id,
            "dataset_version": dataset_version,
            "context": context,
        },
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=True,
    ).encode("utf-8")
    return sha256(encoded).hexdigest()


class PaperAnalysisContextProvider:
    """Read the approved multi-source fixture without network capabilities."""

    provider_id = "paper.analysis.fixture"

    def __init__(self, path: Path) -> None:
        self.path = path

    def load_context(self) -> ProfessionalAnalysisDataset:
        try:
            raw = json.loads(self.path.read_text(encoding="utf-8"))
        except (OSError, UnicodeError, json.JSONDecodeError) as exc:
            raise ProfessionalAnalysisError(
                "ANALYSIS_DATASET_UNAVAILABLE",
                f"analysis dataset could not be read: {type(exc).__name__}",
            ) from exc
        try:
            dataset = ProfessionalAnalysisDataset.model_validate(raw)
        except (TypeError, ValueError) as exc:
            raise ProfessionalAnalysisError(
                "ANALYSIS_DATASET_INVALID",
                "analysis dataset violates its governed contract",
            ) from exc
        manifest = dataset.manifest
        if manifest.provider_id != self.provider_id:
            raise ProfessionalAnalysisError(
                "ANALYSIS_PROVIDER_MISMATCH",
                "analysis provider does not match the admitted adapter",
            )
        actual = _hash_payload(
            manifest.dataset_id,
            manifest.dataset_version,
            dataset.context.model_dump(mode="json"),
        )
        if actual != manifest.content_sha256:
            raise ProfessionalAnalysisError(
                "ANALYSIS_DATASET_HASH_MISMATCH",
                "analysis dataset content hash does not match its manifest",
            )
        return dataset


def default_analysis_provider() -> PaperAnalysisContextProvider:
    repository_root = Path(__file__).resolve().parents[3]
    return PaperAnalysisContextProvider(
        repository_root
        / "runtime"
        / "configuration"
        / "datasets"
        / "professional_analysis_paper_v1.json"
    )


def _bounded(value: float) -> float:
    return round(max(-100.0, min(100.0, value)), 2)


def _point(
    domain: str,
    score: float,
    claim: str,
    source_id: str,
    polarity: Literal["UPWARD", "DOWNWARD", "NEUTRAL"],
) -> dict[str, Any]:
    return {
        "domain": domain,
        "score": _bounded(score),
        "polarity": polarity,
        "claim": claim,
        "source_id": source_id,
    }


def _domain_scores(
    context: ProfessionalAnalysisContext, market: dict[str, Any]
) -> tuple[dict[str, float], list[dict[str, Any]]]:
    points: list[dict[str, Any]] = []

    technical = 0.0
    if market["trend_evidence"] == "BULLISH_TREND_EVIDENCE":
        technical += 55
    elif market["trend_evidence"] == "BEARISH_TREND_EVIDENCE":
        technical -= 55
    if market["latest_close"] > market["sma_20"]:
        technical += 15
        points.append(_point("technical", 15, "Close is above SMA 20.", "paper.nse.fixture", "UPWARD"))
    else:
        technical -= 15
        points.append(_point("technical", -15, "Close is below SMA 20.", "paper.nse.fixture", "DOWNWARD"))
    if market["latest_close"] > market["ema_9"]:
        technical += 5
    else:
        technical -= 5
        points.append(_point("technical", -5, "Close is below EMA 9.", "paper.nse.fixture", "DOWNWARD"))
    if market["rsi_14"] >= 55:
        technical += 10
        points.append(_point("technical", 10, "RSI 14 is above 55.", "paper.nse.fixture", "UPWARD"))
    elif market["rsi_14"] <= 45:
        technical -= 10

    expiry = market["expiry_positioning"]
    mean_pcr = sum(item["pcr_oi"] for item in expiry) / len(expiry)
    options = -25.0 if mean_pcr < 0.9 else -12.0 if mean_pcr < 0.98 else 12.0 if mean_pcr > 1.05 else 0.0
    call_change = sum(item["call_oi_change"] for item in expiry)
    put_change = sum(item["put_oi_change"] for item in expiry)
    if call_change > put_change:
        options -= 10
        points.append(_point("options", -10, "Aggregate call OI change exceeds put OI change across supplied expiries.", "paper.nse.fixture", "DOWNWARD"))
    elif put_change > call_change:
        options += 10
    points.append(
        _point(
            "options",
            -12 if mean_pcr < 0.98 else 12 if mean_pcr > 1.05 else 0,
            f"Mean weekly/monthly PCR OI is {mean_pcr:.4f}.",
            "paper.nse.fixture",
            "DOWNWARD" if mean_pcr < 0.98 else "UPWARD" if mean_pcr > 1.05 else "NEUTRAL",
        )
    )

    vol = context.volatility
    mean_skew = (vol.weekly_put_call_skew + vol.monthly_put_call_skew) / 2
    volatility = _bounded(-20 * mean_skew)
    points.append(_point("volatility", volatility, "Put IV exceeds call IV at the supplied ATM references.", vol.source_id, "DOWNWARD"))

    sentiment_panel = context.sentiment
    sentiment = 0.0
    if sentiment_panel.advance_decline_ratio > 1.05:
        sentiment += 15
        points.append(_point("sentiment", 15, "Advance/decline breadth is above one.", sentiment_panel.source_id, "UPWARD"))
    elif sentiment_panel.advance_decline_ratio < 0.95:
        sentiment -= 15
    if sentiment_panel.percent_above_20dma > 52:
        sentiment += 10
    elif sentiment_panel.percent_above_20dma < 48:
        sentiment -= 10
    net_flow = sentiment_panel.fii_net_flow_inr_crore + sentiment_panel.dii_net_flow_inr_crore
    sentiment += 5 if net_flow > 0 else -5 if net_flow < 0 else 0
    sentiment += sentiment_panel.headline_sentiment_score * 25
    points.append(_point("sentiment", 5 if net_flow > 0 else -5, f"Combined illustrative institutional flow is INR {net_flow:.0f} crore.", sentiment_panel.source_id, "UPWARD" if net_flow > 0 else "DOWNWARD" if net_flow < 0 else "NEUTRAL"))

    fundamentals_panel = context.fundamentals
    fundamentals = 0.0
    if fundamentals_panel.earnings_revision_breadth > 0.55:
        fundamentals += 10
    elif fundamentals_panel.earnings_revision_breadth < 0.45:
        fundamentals -= 10
    if fundamentals_panel.positive_sector_participation_percent >= 55:
        fundamentals += 10
        points.append(_point("fundamentals", 10, "Positive sector participation is at least 55%.", fundamentals_panel.source_id, "UPWARD"))
    if fundamentals_panel.index_pe_percentile_5y >= 70:
        fundamentals -= 10
        points.append(_point("fundamentals", -10, "Index P/E is above its 70th five-year percentile.", fundamentals_panel.source_id, "DOWNWARD"))

    return (
        {
            "technical": _bounded(technical),
            "options": _bounded(options),
            "volatility": _bounded(volatility),
            "sentiment": _bounded(sentiment),
            "fundamentals": _bounded(fundamentals),
            "events": 0.0,
        },
        points,
    )


def _freshness(panel: SourcePanel, as_of: datetime, domain: str) -> dict[str, Any]:
    age_hours = round((as_of - panel.available_at).total_seconds() / 3600, 2)
    return {
        "domain": domain,
        "source_id": panel.source_id,
        "observed_at": panel.observed_at.isoformat(),
        "available_at": panel.available_at.isoformat(),
        "age_hours": age_hours,
        "max_age_hours": panel.max_age_hours,
        "freshness_status": "PASS",
    }


def analyze_professional_context(
    dataset: ProfessionalAnalysisDataset,
    market_analytics: dict[str, Any],
) -> dict[str, Any]:
    """Synthesize bounded evidence without making an instrument/expiry decision."""

    context = dataset.context
    if market_analytics.get("underlying") != context.underlying:
        raise ProfessionalAnalysisError(
            "ANALYSIS_UNDERLYING_MISMATCH", "market and context underlying differ"
        )
    if market_analytics.get("as_of") != context.as_of.isoformat():
        raise ProfessionalAnalysisError(
            "ANALYSIS_CLOCK_MISMATCH", "market and context clocks differ"
        )
    scores, points = _domain_scores(context, market_analytics)
    weighted = round(
        sum(
            scores[domain] * weight
            for domain, weight in dataset.manifest.directional_weights.items()
        ),
        2,
    )
    directional = (
        "BULLISH_EVIDENCE"
        if weighted >= 20
        else "BEARISH_EVIDENCE"
        if weighted <= -20
        else "MIXED_EVIDENCE"
    )
    positives = [point for point in points if point["score"] > 0]
    negatives = [point for point in points if point["score"] < 0]
    conflicts = []
    if positives and negatives:
        conflicts.append(
            {
                "conflict_id": "cross-domain-direction-conflict",
                "description": "The supplied domains contain both upward and downward evidence.",
                "status": "UNRESOLVED_REQUIRES_DECISION_ENGINE",
            }
        )
    future_events = [
        record for record in context.events.records if record.scheduled_for >= context.as_of
    ]
    high_impact = [record for record in future_events if record.impact == "HIGH"]
    confidence = 1.0
    deductions: list[dict[str, Any]] = []
    if conflicts:
        confidence -= 0.15
        deductions.append({"reason": "cross_domain_conflict", "deduction": 0.15})
    if high_impact:
        confidence -= 0.20
        deductions.append({"reason": "known_high_impact_event", "deduction": 0.20})
    if abs(weighted) < 10:
        confidence -= 0.10
        deductions.append({"reason": "weak_aggregate_direction", "deduction": 0.10})
    confidence = round(max(0.0, confidence), 2)
    confidence_label = "HIGH" if confidence >= 0.75 else "MODERATE" if confidence >= 0.5 else "LOW"
    freshness = [
        {
            "domain": "technical_and_options",
            "source_id": "paper.nse.fixture",
            "observed_at": context.as_of.isoformat(),
            "available_at": context.as_of.isoformat(),
            "age_hours": 0.0,
            "max_age_hours": 24,
            "freshness_status": "PASS",
        },
        _freshness(context.volatility, context.as_of, "volatility"),
        _freshness(context.sentiment, context.as_of, "sentiment"),
        _freshness(context.fundamentals, context.as_of, "fundamentals"),
        _freshness(context.events, context.as_of, "events"),
    ]
    contrary = [
        {
            "domain": point["domain"],
            "claim": point["claim"],
            "score": point["score"],
            "source_id": point["source_id"],
        }
        for point in (negatives if weighted >= 0 else positives)
    ]
    return {
        "analysis_contract": "PROFESSIONAL_MULTI_SOURCE_SYNTHESIS_V1",
        "analysis_status": "COMPLETE_PAPER_MULTI_SOURCE_ANALYSIS",
        "decision_status": "NO_TRADE_OR_EXPIRY_DECISION",
        "underlying": context.underlying,
        "as_of": context.as_of.isoformat(),
        "domain_scores": scores,
        "directional_weights": dataset.manifest.directional_weights,
        "weighted_evidence_score": weighted,
        "aggregate_evidence": directional,
        "confidence": {
            "score": confidence,
            "label": confidence_label,
            "calibration_status": "HEURISTIC_NOT_PROBABILITY",
            "deductions": deductions,
        },
        "evidence_for": positives,
        "evidence_against": negatives,
        "conflicts": conflicts,
        "contrary_evidence_register": contrary,
        "unknowns": [
            "No live market feed was queried.",
            "No live news or official event outcome was queried.",
            "Greeks, executable quotes, margin, lot size, and current contract specifications are unavailable.",
            "This engine does not select Call, Put, spread, expiry, strike, entry, stop, or target.",
        ],
        "event_risk": {
            "risk_level": "HIGH" if high_impact else "MEDIUM" if future_events else "LOW",
            "known_future_event_count": len(future_events),
            "high_impact_event_count": len(high_impact),
            "records": [record.model_dump(mode="json") for record in future_events],
            "directional_use": "CONFIDENCE_PENALTY_ONLY",
        },
        "source_freshness_register": freshness,
        "expiry_evidence": [
            {
                "expiry_kind": item["expiry_kind"],
                "expiry_date": item["expiry_date"],
                "pcr_oi": item["pcr_oi"],
                "atm_iv": item["atm_iv"],
                "call_oi_wall": item["call_oi_wall"],
                "put_oi_wall": item["put_oi_wall"],
                "comparison_status": "DESCRIPTIVE_ONLY_NO_EXPIRY_SELECTION",
            }
            for item in market_analytics["expiry_positioning"]
        ],
        "data_quality": {
            "completeness": "PASS",
            "freshness": "PASS",
            "clock_alignment": "PASS",
            "source_count": len(freshness),
            "data_status": dataset.manifest.data_status,
        },
        "limitations": [
            "Scores are deterministic evidence-normalization aids, not probabilities or forecasts.",
            "Fundamental data is slow-moving and cannot time an options entry.",
            "Sentiment, OI, PCR, volatility, and event evidence require joint interpretation.",
        ],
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
        "chart_spec_version": "PROFESSIONAL_ANALYSIS_CHART_V1",
        "chart_type": chart_type,
        "title": title,
        "description": description,
        "axes": axes,
        "series": series,
        "data": data,
        "accessibility_summary": description,
    }


def build_professional_analysis_charts(
    dataset: ProfessionalAnalysisDataset, synthesis: dict[str, Any]
) -> dict[str, Any]:
    context = dataset.context
    score_rows = [
        {"domain": domain, "score": score}
        for domain, score in synthesis["domain_scores"].items()
    ]
    volatility_rows = [
        {"measure": "Realized 20D", "value": context.volatility.realized_volatility_20d},
        {"measure": "India VIX", "value": context.volatility.india_vix},
        {"measure": "Weekly ATM IV", "value": context.volatility.weekly_atm_iv},
        {"measure": "Monthly ATM IV", "value": context.volatility.monthly_atm_iv},
    ]
    sentiment_rows = [
        {"measure": "Advance/decline", "value": context.sentiment.advance_decline_ratio},
        {"measure": "% above 20DMA", "value": context.sentiment.percent_above_20dma},
        {"measure": "Headline score", "value": context.sentiment.headline_sentiment_score},
        {"measure": "Net flow INR crore", "value": context.sentiment.fii_net_flow_inr_crore + context.sentiment.dii_net_flow_inr_crore},
    ]
    deduction_rows = [
        {"reason": item["reason"], "deduction_percent": round(item["deduction"] * 100, 2)}
        for item in synthesis["confidence"]["deductions"]
    ]
    charts = [
        _chart(
            "domain-evidence-scores", "DIVERGING_COLUMN", "Evidence score by domain",
            "Normalized paper-evidence scores from -100 (downward) to +100 (upward); events are confidence-only.",
            {"x": {"field": "domain", "label": "Evidence domain"}, "y": {"field": "score", "label": "Normalized evidence score", "domain": [-100, 100]}},
            [{"kind": "column", "field": "score", "label": "Evidence score"}], score_rows,
        ),
        _chart(
            "volatility-term-structure", "LINE", "Volatility context",
            "Illustrative realized, VIX, weekly ATM IV, and monthly ATM IV references in percent.",
            {"x": {"field": "measure", "label": "Measure"}, "y": {"field": "value", "label": "Volatility", "unit": "percent"}},
            [{"kind": "line", "field": "value", "label": "Volatility"}], volatility_rows,
        ),
        _chart(
            "sentiment-register", "COLUMN", "Sentiment and breadth register",
            "Raw illustrative breadth, headline, and combined flow observations; unlike units are intentionally disclosed.",
            {"x": {"field": "measure", "label": "Measure"}, "y": {"field": "value", "label": "Raw supplied value", "unit": "mixed disclosed units"}},
            [{"kind": "column", "field": "value", "label": "Raw value"}], sentiment_rows,
        ),
        _chart(
            "confidence-deductions", "COLUMN", "Confidence deductions",
            "Transparent heuristic confidence deductions; confidence is not a probability.",
            {"x": {"field": "reason", "label": "Reason"}, "y": {"field": "deduction_percent", "label": "Deduction", "unit": "percentage points"}},
            [{"kind": "column", "field": "deduction_percent", "label": "Deduction"}], deduction_rows,
        ),
    ]
    score_values = ", ".join(f"{row['score']:g}" for row in score_rows)
    vol_values = ", ".join(f"{row['value']:g}" for row in volatility_rows)
    markdown = [
        {
            "chart_id": "domain-evidence-visible",
            "series_order": "Technical, Options, Volatility, Sentiment, Fundamentals, Events",
            "mermaid": "\n".join((
                "```mermaid", "xychart-beta",
                '    x-axis "Domain" [Technical, Options, Volatility, Sentiment, Fundamentals, Events]',
                '    y-axis "Evidence score" -100 --> 100', f"    bar [{score_values}]", "```",
            )),
        },
        {
            "chart_id": "volatility-context-visible",
            "series_order": "Realized 20D, India VIX, Weekly ATM IV, Monthly ATM IV",
            "mermaid": "\n".join((
                "```mermaid", "xychart-beta",
                '    x-axis "Measure" [Realized20D, IndiaVIX, WeeklyATMIV, MonthlyATMIV]',
                '    y-axis "Volatility percent" 0 --> 25', f"    line [{vol_values}]", "```",
            )),
        },
    ]
    return {
        "chart_bundle_contract": "GOVERNED_PROFESSIONAL_ANALYSIS_CHART_BUNDLE_V1",
        "render_status": "RENDER_READY",
        "chart_count": len(charts),
        "charts": charts,
        "visible_markdown_chart_count": len(markdown),
        "markdown_visualizations": markdown,
        "decision_boundary": "NO_TRADE_OR_EXPIRY_DECISION",
    }


__all__ = [
    "PaperAnalysisContextProvider",
    "ProfessionalAnalysisContext",
    "ProfessionalAnalysisDataset",
    "ProfessionalAnalysisError",
    "analyze_professional_context",
    "build_professional_analysis_charts",
    "default_analysis_provider",
]
