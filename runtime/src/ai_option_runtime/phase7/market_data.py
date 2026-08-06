"""Raw-evidence admission, normalization, freshness, and quality classification."""

from __future__ import annotations

from datetime import datetime
from math import isfinite

from runtime.schemas.identity import new_id
from runtime.schemas.phase7 import DatasetManifest, MarketEvidencePackage, MarketQuality, NormalizedMarketEvent, ProviderSpec, RawMarketEvidence

from .hashing import raw_evidence_hash
from .reference_data import ReferenceDataService, TradingCalendarService


class MarketEvidenceError(ValueError):
    def __init__(self, code: str, message: str) -> None:
        self.code = code
        super().__init__(message)


class MarketEvidencePipeline:
    def __init__(self, reference_data: ReferenceDataService, calendar: TradingCalendarService) -> None:
        self.reference_data = reference_data
        self.calendar = calendar

    def normalize(self, raw: RawMarketEvidence, *, provider: ProviderSpec, dataset: DatasetManifest, simulated_now: datetime) -> NormalizedMarketEvent:
        if (raw.provider_id, raw.provider_version) != (provider.provider_id, provider.version):
            raise MarketEvidenceError("PROVIDER_IDENTITY_MISMATCH", "raw evidence provider identity conflicts with admitted provider")
        if (raw.dataset_id, raw.dataset_version, raw.dataset_hash) != (dataset.dataset_id, dataset.version, dataset.content_hash):
            raise MarketEvidenceError("DATASET_IDENTITY_MISMATCH", "raw evidence dataset identity conflicts with manifest")
        if dataset.provider_id != provider.provider_id or dataset.provider_version != provider.version:
            raise MarketEvidenceError("DATASET_PROVIDER_MISMATCH", "dataset and provider manifests conflict")
        if raw.source_jurisdiction != dataset.source_jurisdiction:
            raise MarketEvidenceError("JURISDICTION_MISMATCH", "raw evidence jurisdiction conflicts with dataset")
        if raw.data_class not in provider.data_classes:
            raise MarketEvidenceError("DATA_CLASS_NOT_ADMITTED", "provider does not admit raw data class")
        if raw.raw_hash != raw_evidence_hash(raw.model_copy(update={"raw_hash": "0" * 64})):
            raise MarketEvidenceError("RAW_HASH_MISMATCH", "raw evidence hash mismatch")
        if raw.received_at > simulated_now or raw.event_time > simulated_now:
            raise MarketEvidenceError("LOOKAHEAD", "future evidence is unavailable at the simulated clock")
        self.reference_data.validate_dataset_versions(dataset)
        instrument = self.reference_data.instrument(raw.instrument_id, version=dataset.instrument_master_version, as_of=raw.event_time)
        contract = self.reference_data.contract(raw.contract_id, version=dataset.contract_master_version, as_of=raw.event_time) if raw.contract_id else None
        if contract is not None and contract.instrument_id != instrument.instrument_id:
            raise MarketEvidenceError("CONTRACT_INSTRUMENT_MISMATCH", "contract and evidence instrument conflict")
        session_id = contract.session_id if contract else "XTEST-DAY"
        issues: list[str] = []
        age = (simulated_now - raw.event_time).total_seconds()
        if age > provider.freshness_policy.max_age_seconds:
            issues.append("STALE")
        if not self.calendar.is_open(instrument.venue, session_id, version=dataset.calendar_version, at=raw.event_time):
            issues.append("OUT_OF_SESSION")
        values = self._normalize_values(raw.data_class, raw.payload)
        quality = MarketQuality.QUALIFIED if issues else MarketQuality.GOOD
        return NormalizedMarketEvent(event_id=raw.event_id, evidence_id=raw.evidence_id, raw_hash=raw.raw_hash, provider_id=raw.provider_id, dataset_id=raw.dataset_id, sequence=raw.sequence, event_time=raw.event_time, received_at=raw.received_at, instrument_id=raw.instrument_id, contract_id=raw.contract_id, data_class=raw.data_class, values=values, quality=quality, issues=tuple(issues), instrument_version=instrument.version, contract_version=contract.version if contract else None, calendar_version=dataset.calendar_version)

    @staticmethod
    def _normalize_values(data_class: str, payload: dict) -> dict[str, float]:
        required = {"quote": ("bid", "ask"), "bar": ("open", "high", "low", "close", "volume")}
        if data_class not in required:
            raise MarketEvidenceError("UNSUPPORTED_DATA_CLASS", f"unsupported market data class: {data_class}")
        try:
            values = {name: float(payload[name]) for name in required[data_class]}
            for optional in ({"quote": ("bid_size", "ask_size"), "bar": ()}[data_class]):
                values[optional] = float(payload.get(optional, 0.0))
        except (KeyError, TypeError, ValueError) as error:
            raise MarketEvidenceError("MALFORMED_PAYLOAD", "market payload is missing a finite numeric field") from error
        if any(not isfinite(value) for value in values.values()):
            raise MarketEvidenceError("MALFORMED_PAYLOAD", "market payload contains NaN or infinity")
        if data_class == "quote" and (values["bid"] <= 0 or values["ask"] <= 0 or values["bid"] > values["ask"] or values["bid_size"] < 0 or values["ask_size"] < 0):
            raise MarketEvidenceError("CROSSED_OR_INVALID_QUOTE", "quote violates price/size constraints")
        if data_class == "bar" and (min(values["open"], values["high"], values["low"], values["close"]) <= 0 or values["low"] > min(values["open"], values["close"]) or values["high"] < max(values["open"], values["close"]) or values["volume"] < 0):
            raise MarketEvidenceError("INVALID_BAR", "bar violates OHLC/volume constraints")
        return values

    def package(self, raw_events: tuple[RawMarketEvidence, ...], *, provider: ProviderSpec, dataset: DatasetManifest, simulated_now: datetime) -> MarketEvidencePackage:
        events: list[NormalizedMarketEvent] = []
        issues: list[str] = []
        for raw in raw_events:
            try:
                events.append(self.normalize(raw, provider=provider, dataset=dataset, simulated_now=simulated_now))
            except MarketEvidenceError as error:
                issues.append(f"{raw.event_id}:{error.code}")
        if not events:
            status = "ABSTENTION"
        elif issues or any(item.quality == MarketQuality.QUALIFIED for item in events):
            status = "QUALIFIED"
        else:
            status = "GOOD"
        return MarketEvidencePackage(package_id=new_id("market_package"), dataset_id=dataset.dataset_id, dataset_version=dataset.version, provider_id=provider.provider_id, simulated_as_of=simulated_now, status=status, events=tuple(events), raw_evidence_ids=tuple(item.evidence_id for item in raw_events), raw_hashes=tuple(item.raw_hash for item in raw_events), issues=tuple(issues))
