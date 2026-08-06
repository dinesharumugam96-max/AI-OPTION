"""Versioned, deny-by-default provider registry and offline adapters."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Protocol

from runtime.configuration.loader import ConfigLoader, PACKAGE_ROOT
from runtime.monitoring import AuditLog
from runtime.schemas.authority import AuthorityClass
from runtime.schemas.phase7 import CarrySnapshot, DatasetManifest, ProviderAdmission, ProviderSpec, RawMarketEvidence

from .hashing import ZERO_HASH, canonical_hash, file_hash, raw_evidence_hash


class ProviderAdmissionError(PermissionError):
    pass


class ProviderDataError(ValueError):
    pass


def _contains_secret_key(value: object) -> bool:
    forbidden = {"api_key", "apikey", "password", "secret", "token", "credential", "private_key", "client_secret"}
    if isinstance(value, dict):
        return any(str(key).casefold() in forbidden or _contains_secret_key(item) for key, item in value.items())
    if isinstance(value, list):
        return any(_contains_secret_key(item) for item in value)
    return False


class ProviderRegistry:
    def __init__(self, providers: tuple[ProviderSpec, ...], *, audit: AuditLog | None = None) -> None:
        self.audit = audit or AuditLog()
        self._providers: dict[tuple[str, str], ProviderSpec] = {}
        for provider in providers:
            key = (provider.provider_id, provider.version)
            if key in self._providers:
                raise ProviderDataError(f"duplicate provider identity: {key}")
            self._providers[key] = provider

    @classmethod
    def from_runtime(cls, *, loader: ConfigLoader | None = None, audit: AuditLog | None = None) -> "ProviderRegistry":
        active_loader = loader or ConfigLoader()
        settings = active_loader.load("mock")
        raw = active_loader.load_registry(settings.registries.providers)
        if _contains_secret_key(raw):
            raise ProviderDataError("provider registry contains a prohibited secret-bearing key")
        return cls(tuple(ProviderSpec.model_validate(item) for item in raw.get("providers", [])), audit=audit)

    def all(self) -> tuple[ProviderSpec, ...]:
        return tuple(self._providers[key] for key in sorted(self._providers))

    def resolve(self, provider_id: str, version: str) -> ProviderSpec:
        try:
            return self._providers[(provider_id, version)]
        except KeyError as error:
            raise ProviderAdmissionError("unknown provider identity") from error

    def admit(self, provider_id: str, version: str, *, capability: str, agent_id: str, authority: AuthorityClass) -> ProviderSpec:
        provider = self.resolve(provider_id, version)
        reason = None
        if provider.admission_status != ProviderAdmission.ADMITTED:
            reason = "provider is not admitted"
        elif provider.capability != capability:
            reason = "provider capability mismatch"
        elif agent_id not in provider.permitted_agents:
            reason = "agent is not permitted for provider"
        elif authority != provider.required_authority:
            reason = "provider authority mismatch"
        elif any((provider.network_permission, provider.persistent_write_capability, provider.broker_capability, provider.order_capability, provider.execution_capability)):
            reason = "provider violates the Phase 7 capability ceiling"
        outcome = "denied" if reason else "admitted"
        self.audit.append(tenant_id="provider-governance", actor_id=agent_id, action="provider.admit", target_id=f"{provider_id}@{version}", outcome=outcome, details={"capability": capability, "authority": authority.value, "reason": reason or "exact admission"})
        if reason:
            raise ProviderAdmissionError(reason)
        return provider


class HistoricalMarketProvider(Protocol):
    def read(self, dataset: DatasetManifest, *, agent_id: str, authority: AuthorityClass) -> tuple[RawMarketEvidence, ...]: ...


class CarryProvider(Protocol):
    def snapshot(self, instrument_id: str, *, as_of, agent_id: str, authority: AuthorityClass) -> CarrySnapshot: ...


class HistoricalFileProvider:
    """Read an exact admitted JSONL dataset from inside the installed package."""

    def __init__(self, registry: ProviderRegistry, *, package_root: Path = PACKAGE_ROOT) -> None:
        self.registry = registry
        self.package_root = package_root.resolve()

    def read(self, dataset: DatasetManifest, *, agent_id: str = "AGT-MKT-001", authority: AuthorityClass = AuthorityClass.OBSERVE) -> tuple[RawMarketEvidence, ...]:
        provider = self.registry.admit(dataset.provider_id, dataset.provider_version, capability="historical_market_data", agent_id=agent_id, authority=authority)
        if dataset.admission_status != ProviderAdmission.ADMITTED:
            raise ProviderAdmissionError("dataset is not admitted")
        path = (self.package_root / dataset.relative_path).resolve()
        if not path.is_relative_to(self.package_root) or not path.is_file():
            raise ProviderDataError("historical dataset path is unavailable or escapes the package")
        if file_hash(path) != dataset.content_hash:
            raise ProviderDataError("historical dataset hash mismatch")
        evidence: list[RawMarketEvidence] = []
        for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
            if not line.strip():
                continue
            try:
                raw = json.loads(line)
            except json.JSONDecodeError as error:
                raise ProviderDataError(f"malformed JSONL record at line {line_number}") from error
            if not isinstance(raw, dict):
                raise ProviderDataError(f"historical record at line {line_number} is not an object")
            data_class = str(raw.get("data_class", ""))
            if data_class not in provider.data_classes:
                raise ProviderDataError(f"provider does not admit data class: {data_class}")
            candidate = RawMarketEvidence(evidence_id=f"pending:{line_number}", dataset_id=dataset.dataset_id, dataset_version=dataset.version, dataset_hash=dataset.content_hash, provider_id=provider.provider_id, provider_version=provider.version, event_id=str(raw["event_id"]), sequence=int(raw["sequence"]), event_time=raw["event_time"], received_at=raw["received_at"], instrument_id=str(raw["instrument_id"]), contract_id=raw.get("contract_id"), data_class=data_class, payload=dict(raw["payload"]), source_jurisdiction=dataset.source_jurisdiction, raw_hash=ZERO_HASH)
            digest = raw_evidence_hash(candidate)
            evidence.append(candidate.model_copy(update={"evidence_id": f"raw:{dataset.dataset_id}:{candidate.event_id}:{digest[:12]}", "raw_hash": digest}))
        if not evidence:
            raise ProviderDataError("historical dataset contains no records")
        return tuple(evidence)


class MockCarryProvider:
    """Deterministic synthetic carry source; it performs no network or persistent I/O."""

    def __init__(self, registry: ProviderRegistry, *, rate: float = 0.03, dividend_yield: float = 0.0, borrow_rate: float = 0.0) -> None:
        self.registry = registry
        self.rate = float(rate)
        self.dividend_yield = float(dividend_yield)
        self.borrow_rate = float(borrow_rate)

    def snapshot(self, instrument_id: str, *, as_of, agent_id: str = "AGT-GRK-001", authority: AuthorityClass = AuthorityClass.OBSERVE) -> CarrySnapshot:
        provider = self.registry.admit("carry.mock", "1.0.0", capability="rates_dividend_borrow_carry", agent_id=agent_id, authority=authority)
        raw = {"instrument_id": instrument_id, "as_of": str(as_of), "rate": self.rate, "dividend_yield": self.dividend_yield, "borrow_rate": self.borrow_rate, "carry_rate": self.rate - self.dividend_yield + self.borrow_rate}
        digest = canonical_hash(raw)
        return CarrySnapshot(snapshot_id=f"carry:{instrument_id}:{digest[:12]}", provider_id=provider.provider_id, provider_version=provider.version, instrument_id=instrument_id, as_of=as_of, rate=self.rate, dividend_yield=self.dividend_yield, borrow_rate=self.borrow_rate, carry_rate=raw["carry_rate"], source_hash=digest)
