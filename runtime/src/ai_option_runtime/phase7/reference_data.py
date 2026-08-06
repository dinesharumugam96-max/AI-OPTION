"""Immutable Instrument/Contract Masters and Trading Calendar services."""

from __future__ import annotations

from datetime import datetime
from pathlib import Path
from typing import TypeVar
from zoneinfo import ZoneInfo

from pydantic import BaseModel

from runtime.configuration.loader import ConfigLoader
from runtime.schemas.phase7 import CalendarRecord, ContractRecord, DatasetManifest, InstrumentRecord

from .hashing import canonical_hash


class ReferenceDataError(ValueError):
    pass


RecordT = TypeVar("RecordT", bound=BaseModel)


def _load_hashed_records(loader: ConfigLoader, path: Path, model: type[RecordT]) -> tuple[str, tuple[RecordT, ...]]:
    raw = loader.load_registry(path)
    version = str(raw.get("version") or raw.get("registry_version"))
    records = raw.get("records")
    if not isinstance(records, list) or not records:
        raise ReferenceDataError(f"reference registry has no records: {path.name}")
    for item in records:
        if not isinstance(item, dict):
            raise ReferenceDataError("reference record must be an object")
        declared = item.get("record_hash")
        actual = canonical_hash({key: value for key, value in item.items() if key != "record_hash"})
        if declared != actual:
            raise ReferenceDataError("reference record hash mismatch")
    if raw.get("records_hash") != canonical_hash(records):
        raise ReferenceDataError(f"reference registry hash mismatch: {path.name}")
    parsed = tuple(model.model_validate(item) for item in records)
    if any(record.version != version for record in parsed):
        raise ReferenceDataError(f"mixed reference-data versions: {path.name}")
    return version, parsed


class ReferenceDataService:
    def __init__(self, *, loader: ConfigLoader | None = None) -> None:
        self.loader = loader or ConfigLoader()
        settings = self.loader.load("mock")
        self.instrument_version, instruments = _load_hashed_records(self.loader, settings.registries.instruments, InstrumentRecord)
        self.contract_version, contracts = _load_hashed_records(self.loader, settings.registries.contracts, ContractRecord)
        self.calendar_version, calendars = _load_hashed_records(self.loader, settings.registries.calendars, CalendarRecord)
        self._instruments = {item.instrument_id: item for item in instruments}
        self._contracts = {item.contract_id: item for item in contracts}
        self._calendars = {(item.venue, item.session_id): item for item in calendars}
        if len(self._instruments) != len(instruments) or len(self._contracts) != len(contracts) or len(self._calendars) != len(calendars):
            raise ReferenceDataError("duplicate reference-data identity")
        for contract in contracts:
            instrument = self._instruments.get(contract.instrument_id)
            underlying = self._instruments.get(contract.underlying_id)
            if instrument is None or underlying is None:
                raise ReferenceDataError("contract references an unknown instrument")
            if instrument.currency != contract.currency or instrument.venue != contract.venue:
                raise ReferenceDataError("contract and instrument conventions conflict")
            if (contract.venue, contract.session_id) not in self._calendars:
                raise ReferenceDataError("contract references an unknown trading session")

    def instrument(self, instrument_id: str, *, version: str, as_of: datetime) -> InstrumentRecord:
        try:
            record = self._instruments[instrument_id]
        except KeyError as error:
            raise ReferenceDataError("unknown instrument") from error
        if record.version != version or not record.valid_from <= as_of.date() <= record.valid_to:
            raise ReferenceDataError("instrument version is missing, stale, or outside validity")
        return record

    def contract(self, contract_id: str, *, version: str, as_of: datetime) -> ContractRecord:
        try:
            record = self._contracts[contract_id]
        except KeyError as error:
            raise ReferenceDataError("unknown contract") from error
        if record.version != version or not record.valid_from <= as_of.date() <= record.valid_to:
            raise ReferenceDataError("contract version is missing, stale, or outside validity")
        return record

    def calendar(self, venue: str, session_id: str, *, version: str, as_of: datetime) -> CalendarRecord:
        try:
            record = self._calendars[(venue, session_id)]
        except KeyError as error:
            raise ReferenceDataError("unknown calendar/session") from error
        if record.version != version or not record.valid_from <= as_of.date() <= record.valid_to:
            raise ReferenceDataError("calendar version is missing, stale, or outside validity")
        return record

    def validate_dataset_versions(self, dataset: DatasetManifest) -> None:
        actual = (self.instrument_version, self.contract_version, self.calendar_version)
        declared = (dataset.instrument_master_version, dataset.contract_master_version, dataset.calendar_version)
        if actual != declared:
            raise ReferenceDataError(f"dataset reference versions conflict: declared={declared}, actual={actual}")


class TradingCalendarService:
    def __init__(self, reference_data: ReferenceDataService) -> None:
        self.reference_data = reference_data

    def is_open(self, venue: str, session_id: str, *, version: str, at: datetime) -> bool:
        record = self.reference_data.calendar(venue, session_id, version=version, as_of=at)
        local = at.astimezone(ZoneInfo(record.timezone))
        return local.weekday() in record.weekdays and local.date() not in record.holidays and record.open_time <= local.time().replace(tzinfo=None) <= record.close_time

    def time_to_expiry_years(self, contract: ContractRecord, *, as_of: datetime, day_count: float = 365.0) -> float:
        seconds = (contract.expiry - as_of).total_seconds()
        if seconds <= 0:
            raise ReferenceDataError("contract is expired at the simulated clock")
        if day_count <= 0:
            raise ReferenceDataError("day-count convention must be positive")
        return seconds / (day_count * 86400.0)
