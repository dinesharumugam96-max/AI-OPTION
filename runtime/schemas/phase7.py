"""Strict Phase 7 provider, replay, and simulation boundary contracts."""

from __future__ import annotations

from datetime import date, time
from enum import StrEnum
from typing import Any, Literal

from pydantic import AwareDatetime, BaseModel, ConfigDict, Field, model_validator

from .authority import AuthorityClass
from .results import AgentResult


class Phase7Model(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)


class ProviderAdmission(StrEnum):
    ADMITTED = "ADMITTED"
    DENIED = "DENIED"


class MarketQuality(StrEnum):
    GOOD = "GOOD"
    QUALIFIED = "QUALIFIED"
    REJECTED = "REJECTED"


class FreshnessPolicy(Phase7Model):
    max_age_seconds: int = Field(ge=0)
    max_future_skew_seconds: int = Field(default=0, ge=0)
    replay_uses_simulated_clock: Literal[True] = True


class ProviderSpec(Phase7Model):
    provider_id: str = Field(pattern=r"^[a-z0-9][a-z0-9._-]+$")
    version: str = Field(pattern=r"^\d+\.\d+\.\d+$")
    capability: str = Field(min_length=1)
    adapter_class: str = Field(min_length=1)
    data_classes: tuple[str, ...] = Field(min_length=1)
    permitted_agents: tuple[str, ...] = Field(min_length=1)
    required_authority: AuthorityClass
    source_jurisdiction: str = Field(min_length=1)
    timestamp_semantics: str = Field(min_length=1)
    freshness_policy: FreshnessPolicy
    access_mode: Literal["local_file", "in_memory"]
    network_permission: Literal[False] = False
    persistent_write_capability: Literal[False] = False
    broker_capability: Literal[False] = False
    order_capability: Literal[False] = False
    execution_capability: Literal[False] = False
    admission_status: ProviderAdmission
    audit_requirements: tuple[str, ...] = Field(min_length=1)


class InstrumentRecord(Phase7Model):
    instrument_id: str = Field(min_length=1)
    version: str = Field(pattern=r"^\d+\.\d+\.\d+$")
    symbol: str = Field(min_length=1)
    venue: str = Field(min_length=1)
    segment: str = Field(min_length=1)
    currency: str = Field(min_length=3, max_length=3)
    timezone: str = Field(min_length=1)
    valid_from: date
    valid_to: date
    record_hash: str = Field(pattern=r"^[0-9a-f]{64}$")

    @model_validator(mode="after")
    def validity_is_ordered(self) -> "InstrumentRecord":
        if self.valid_to < self.valid_from:
            raise ValueError("instrument validity is inverted")
        return self


class ContractRecord(Phase7Model):
    contract_id: str = Field(min_length=1)
    version: str = Field(pattern=r"^\d+\.\d+\.\d+$")
    instrument_id: str = Field(min_length=1)
    underlying_id: str = Field(min_length=1)
    venue: str = Field(min_length=1)
    segment: str = Field(min_length=1)
    option_type: Literal["call", "put"]
    strike: float = Field(gt=0)
    expiry: AwareDatetime
    multiplier: float = Field(gt=0)
    currency: str = Field(min_length=3, max_length=3)
    exercise_style: Literal["EUROPEAN", "AMERICAN"]
    settlement: Literal["CASH", "PHYSICAL"]
    session_id: str = Field(min_length=1)
    valid_from: date
    valid_to: date
    record_hash: str = Field(pattern=r"^[0-9a-f]{64}$")

    @model_validator(mode="after")
    def validity_is_ordered(self) -> "ContractRecord":
        if self.valid_to < self.valid_from:
            raise ValueError("contract validity is inverted")
        return self


class CalendarRecord(Phase7Model):
    calendar_id: str = Field(min_length=1)
    version: str = Field(pattern=r"^\d+\.\d+\.\d+$")
    venue: str = Field(min_length=1)
    session_id: str = Field(min_length=1)
    timezone: str = Field(min_length=1)
    weekdays: frozenset[int] = Field(min_length=1)
    open_time: time
    close_time: time
    holidays: tuple[date, ...] = ()
    valid_from: date
    valid_to: date
    record_hash: str = Field(pattern=r"^[0-9a-f]{64}$")

    @model_validator(mode="after")
    def calendar_domain_is_valid(self) -> "CalendarRecord":
        if any(day < 0 or day > 6 for day in self.weekdays):
            raise ValueError("calendar weekdays must be in 0..6")
        if self.close_time <= self.open_time or self.valid_to < self.valid_from:
            raise ValueError("calendar session or validity is inverted")
        return self


class DatasetManifest(Phase7Model):
    dataset_id: str = Field(min_length=1)
    version: str = Field(pattern=r"^\d+\.\d+\.\d+$")
    content_hash: str = Field(pattern=r"^[0-9a-f]{64}$")
    provider_id: str = Field(min_length=1)
    provider_version: str = Field(pattern=r"^\d+\.\d+\.\d+$")
    data_class: str = Field(min_length=1)
    relative_path: str = Field(min_length=1)
    source_jurisdiction: str = Field(min_length=1)
    instrument_master_version: str
    contract_master_version: str
    calendar_version: str
    starts_at: AwareDatetime
    ends_at: AwareDatetime
    admission_status: ProviderAdmission

    @model_validator(mode="after")
    def dataset_window_is_ordered(self) -> "DatasetManifest":
        if self.ends_at < self.starts_at:
            raise ValueError("dataset time window is inverted")
        return self


class RawMarketEvidence(Phase7Model):
    evidence_id: str = Field(min_length=1)
    dataset_id: str = Field(min_length=1)
    dataset_version: str = Field(pattern=r"^\d+\.\d+\.\d+$")
    dataset_hash: str = Field(pattern=r"^[0-9a-f]{64}$")
    provider_id: str = Field(min_length=1)
    provider_version: str = Field(pattern=r"^\d+\.\d+\.\d+$")
    event_id: str = Field(min_length=1)
    sequence: int = Field(ge=0)
    event_time: AwareDatetime
    received_at: AwareDatetime
    instrument_id: str = Field(min_length=1)
    contract_id: str | None = None
    data_class: str = Field(min_length=1)
    payload: dict[str, Any]
    source_jurisdiction: str = Field(min_length=1)
    raw_hash: str = Field(pattern=r"^[0-9a-f]{64}$")


class NormalizedMarketEvent(Phase7Model):
    event_id: str
    evidence_id: str
    raw_hash: str = Field(pattern=r"^[0-9a-f]{64}$")
    provider_id: str
    dataset_id: str
    sequence: int = Field(ge=0)
    event_time: AwareDatetime
    received_at: AwareDatetime
    instrument_id: str
    contract_id: str | None = None
    data_class: str
    values: dict[str, float]
    quality: MarketQuality
    issues: tuple[str, ...] = ()
    instrument_version: str
    contract_version: str | None = None
    calendar_version: str
    simulation_status: Literal["SIMULATED_ONLY"] = "SIMULATED_ONLY"
    broker_transmission_status: Literal["NOT_SENT_TO_BROKER"] = "NOT_SENT_TO_BROKER"
    execution_status: Literal["NOT_AN_EXECUTION"] = "NOT_AN_EXECUTION"


class MarketEvidencePackage(Phase7Model):
    package_id: str
    dataset_id: str
    dataset_version: str
    provider_id: str
    simulated_as_of: AwareDatetime
    status: Literal["GOOD", "QUALIFIED", "ABSTENTION"]
    events: tuple[NormalizedMarketEvent, ...]
    raw_evidence_ids: tuple[str, ...]
    raw_hashes: tuple[str, ...]
    issues: tuple[str, ...] = ()
    no_lookahead_status: Literal["ENFORCED"] = "ENFORCED"
    simulation_status: Literal["SIMULATED_ONLY"] = "SIMULATED_ONLY"
    broker_transmission_status: Literal["NOT_SENT_TO_BROKER"] = "NOT_SENT_TO_BROKER"
    execution_status: Literal["NOT_AN_EXECUTION"] = "NOT_AN_EXECUTION"


class CarrySnapshot(Phase7Model):
    snapshot_id: str
    provider_id: str
    provider_version: str
    instrument_id: str
    as_of: AwareDatetime
    rate: float
    dividend_yield: float
    borrow_rate: float
    carry_rate: float
    source_hash: str = Field(pattern=r"^[0-9a-f]{64}$")
    simulation_status: Literal["SIMULATED_ONLY"] = "SIMULATED_ONLY"


class ReplayManifest(Phase7Model):
    replay_id: str
    version: str = Field(pattern=r"^\d+\.\d+\.\d+$")
    dataset_id: str
    dataset_version: str
    dataset_hash: str = Field(pattern=r"^[0-9a-f]{64}$")
    random_seed: int
    ordering_fields: tuple[str, ...] = ("received_at", "sequence", "event_id")
    no_lookahead: Literal[True] = True
    duplicate_policy: Literal["DROP_IDENTICAL_REJECT_CONFLICT"]
    late_event_policy: Literal["REJECT", "DROP"]
    checkpoint_interval: int = Field(ge=1)


class ReplayCheckpoint(Phase7Model):
    checkpoint_id: str
    sequence: int = Field(ge=0)
    simulated_at: AwareDatetime
    processed_event_ids: tuple[str, ...]
    state_hash: str = Field(pattern=r"^[0-9a-f]{64}$")


class ReplayRunResult(Phase7Model):
    replay_id: str
    status: Literal["COMPLETE", "CANCELLED", "EXPIRED"]
    processed_event_ids: tuple[str, ...]
    duplicate_event_ids: tuple[str, ...]
    checkpoints: tuple[ReplayCheckpoint, ...]
    output_hashes: tuple[str, ...]
    reproducibility_hash: str = Field(pattern=r"^[0-9a-f]{64}$")
    no_lookahead_status: Literal["PASS"] = "PASS"
    random_seed: int
    simulation_status: Literal["SIMULATED_ONLY"] = "SIMULATED_ONLY"
    broker_transmission_status: Literal["NOT_SENT_TO_BROKER"] = "NOT_SENT_TO_BROKER"
    execution_status: Literal["NOT_AN_EXECUTION"] = "NOT_AN_EXECUTION"


class SimulationPolicy(Phase7Model):
    policy_id: str
    version: str = Field(pattern=r"^\d+\.\d+\.\d+$")
    approved: Literal[True] = True
    fill_model_id: str
    fill_model_version: str
    allowed_order_types: tuple[Literal["LIMIT"], ...] = ("LIMIT",)
    slippage_bps: float = Field(ge=0)
    fee_per_contract: float = Field(ge=0)
    tax_rate: float = Field(ge=0)
    latency_milliseconds: int = Field(ge=0)
    partial_fill_ratio: float = Field(gt=0, le=1)
    risk_max_age_seconds: int = Field(gt=0)
    portfolio_max_age_seconds: int = Field(gt=0)
    admitted_portfolio_decisions: tuple[str, ...]
    broker_capability: Literal[False] = False
    real_order_capability: Literal[False] = False
    real_portfolio_mutation_capability: Literal[False] = False
    execution_capability: Literal[False] = False


class PaperOrderIntent(Phase7Model):
    paper_order_id: str
    correlation_id: str
    causation_id: str
    created_at: AwareDatetime
    instrument_id: str
    contract_id: str
    side: Literal["BUY", "SELL"]
    quantity: int = Field(gt=0)
    multiplier: float = Field(gt=0)
    order_type: Literal["LIMIT"] = "LIMIT"
    limit_price: float = Field(gt=0)
    risk_result_id: str
    portfolio_result_id: str
    simulation_status: Literal["SIMULATED_ONLY"] = "SIMULATED_ONLY"
    broker_transmission_status: Literal["NOT_SENT_TO_BROKER"] = "NOT_SENT_TO_BROKER"
    execution_status: Literal["NOT_AN_EXECUTION"] = "NOT_AN_EXECUTION"


class PaperFill(Phase7Model):
    fill_id: str
    paper_order_id: str
    status: Literal["REJECTED", "ACCEPTED", "PARTIAL_FILL", "FILLED", "CANCELLED"]
    reason: str | None = None
    filled_quantity: int = Field(ge=0)
    remaining_quantity: int = Field(ge=0)
    fill_price: float | None = Field(default=None, gt=0)
    gross_notional: float = Field(ge=0)
    fees: float = Field(ge=0)
    taxes: float = Field(ge=0)
    local_margin_estimate: float = Field(ge=0)
    simulated_at: AwareDatetime
    simulation_status: Literal["SIMULATED_ONLY"] = "SIMULATED_ONLY"
    broker_transmission_status: Literal["NOT_SENT_TO_BROKER"] = "NOT_SENT_TO_BROKER"
    execution_status: Literal["NOT_AN_EXECUTION"] = "NOT_AN_EXECUTION"


class ShadowLedgerEvent(Phase7Model):
    ledger_event_id: str
    sequence: int = Field(ge=1)
    event_type: Literal["SIMULATED_FILL", "SIMULATED_CANCELLATION", "CHECKPOINT"]
    correlation_id: str
    causation_id: str
    paper_order_id: str | None = None
    instrument_id: str | None = None
    multiplier: float = Field(default=1.0, gt=0)
    quantity_delta: int = 0
    cash_delta: float = 0.0
    simulated_at: AwareDatetime
    previous_hash: str = Field(pattern=r"^[0-9a-f]{64}$")
    event_hash: str = Field(pattern=r"^[0-9a-f]{64}$")
    portfolio_state: Literal["SIMULATED"] = "SIMULATED"
    application_status: Literal["PROJECTED_OR_SIMULATED_NOT_APPLIED"] = "PROJECTED_OR_SIMULATED_NOT_APPLIED"
    broker_transmission_status: Literal["NOT_SENT_TO_BROKER"] = "NOT_SENT_TO_BROKER"
    execution_status: Literal["NOT_AN_EXECUTION"] = "NOT_AN_EXECUTION"


class ShadowPortfolioState(Phase7Model):
    as_of_sequence: int = Field(ge=0)
    cash: float
    positions: dict[str, int]
    market_value: float
    simulated_pnl: float
    ledger_hash: str = Field(pattern=r"^[0-9a-f]{64}$")
    portfolio_state: Literal["SIMULATED"] = "SIMULATED"
    application_status: Literal["PROJECTED_OR_SIMULATED_NOT_APPLIED"] = "PROJECTED_OR_SIMULATED_NOT_APPLIED"


class ExperimentManifest(Phase7Model):
    experiment_id: str
    version: str = Field(pattern=r"^\d+\.\d+\.\d+$")
    admitted: Literal[True] = True
    replay_id: str
    simulation_policy_id: str
    model_manifest_id: str
    initial_shadow_cash: float = Field(gt=0)
    expected_dataset_id: str
    expected_reference_versions: dict[str, str]
    tags: tuple[str, ...] = ()


class EvaluationResult(Phase7Model):
    evaluation_id: str
    experiment_id: str
    status: Literal["PASS", "FAIL", "PARTIAL"]
    metrics: dict[str, float | int | str | bool]
    replay_reproducibility_hash: str = Field(pattern=r"^[0-9a-f]{64}$")
    ledger_hash: str = Field(pattern=r"^[0-9a-f]{64}$")
    warnings: tuple[str, ...] = ()
    gaps: tuple[str, ...] = ()
    simulation_status: Literal["SIMULATED_ONLY"] = "SIMULATED_ONLY"
    broker_transmission_status: Literal["NOT_SENT_TO_BROKER"] = "NOT_SENT_TO_BROKER"
    execution_status: Literal["NOT_AN_EXECUTION"] = "NOT_AN_EXECUTION"


class SimulationWorkflowResult(Phase7Model):
    workflow_id: str
    experiment_id: str
    correlation_id: str
    dataset_id: str
    dataset_version: str
    dataset_hash: str = Field(pattern=r"^[0-9a-f]{64}$")
    reference_versions: dict[str, str]
    replay: ReplayRunResult
    market_evidence: MarketEvidencePackage
    agent_results: dict[str, AgentResult]
    paper_fill: PaperFill
    shadow_portfolio: ShadowPortfolioState
    evaluation: EvaluationResult
    warnings: tuple[str, ...] = ()
    simulation_status: Literal["SIMULATED_ONLY"] = "SIMULATED_ONLY"
    broker_transmission_status: Literal["NOT_SENT_TO_BROKER"] = "NOT_SENT_TO_BROKER"
    execution_status: Literal["NOT_AN_EXECUTION"] = "NOT_AN_EXECUTION"
