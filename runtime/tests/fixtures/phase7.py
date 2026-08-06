"""Deterministic Phase 7 component and schema fixtures."""

from __future__ import annotations

from dataclasses import dataclass

from runtime.tests.fixtures.phase6 import SOURCE_ROOT

from ai_option_runtime.phase7 import HistoricalFileProvider, MarketEvidencePipeline, Phase7ManifestRepository, ProviderRegistry, ReferenceDataService, TradingCalendarService
from ai_option_runtime.phase7.hashing import raw_evidence_hash
from runtime.schemas.phase7 import PaperOrderIntent, RawMarketEvidence


@dataclass(frozen=True)
class Phase7Components:
    manifests: Phase7ManifestRepository
    providers: ProviderRegistry
    references: ReferenceDataService
    calendar: TradingCalendarService
    historical: HistoricalFileProvider
    pipeline: MarketEvidencePipeline


def components() -> Phase7Components:
    manifests = Phase7ManifestRepository()
    providers = ProviderRegistry.from_runtime()
    references = ReferenceDataService()
    calendar = TradingCalendarService(references)
    return Phase7Components(manifests, providers, references, calendar, HistoricalFileProvider(providers), MarketEvidencePipeline(references, calendar))


def rehashed(raw: RawMarketEvidence, **updates) -> RawMarketEvidence:
    candidate = raw.model_copy(update={**updates, "raw_hash": "0" * 64})
    digest = raw_evidence_hash(candidate)
    return candidate.model_copy(update={"evidence_id": f"fixture:{candidate.event_id}:{digest[:12]}", "raw_hash": digest})


def paper_intent(*, now, risk_result_id: str = "risk-1", portfolio_result_id: str = "portfolio-1", limit_price: float = 6.10, quantity: int = 1) -> PaperOrderIntent:
    return PaperOrderIntent(paper_order_id="paper-fixture", correlation_id="corr-fixture", causation_id="plan-fixture", created_at=now, instrument_id="INST-XYZ-OPT", contract_id="CON-XYZ-C100", side="BUY", quantity=quantity, multiplier=100, limit_price=limit_price, risk_result_id=risk_result_id, portfolio_result_id=portfolio_result_id)


def risk_result(decision: str = "PASS") -> dict:
    return {"result_id": "risk-1", "status": "COMPLETE", "data": {"risk_decision": decision}}


def portfolio_result(decision: str = "COMPATIBLE") -> dict:
    return {"result_id": "portfolio-1", "status": "COMPLETE", "data": {"compatibility_decision": decision}}


SAFE_PLAN = {"execution_status": "NOT_EXECUTABLE", "order_intent": {"transmission_status": "NOT_TRANSMITTED"}}
