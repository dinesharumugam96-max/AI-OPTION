"""P6-003: read-only normalization of authorized market observations."""

from datetime import UTC, datetime
from typing import Any

from runtime.schemas.authority import AuthorityClass

from .base import AgentRuntime
from .models import AgentTask


def _aware_time(value: Any) -> datetime:
    parsed = value if isinstance(value, datetime) else datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise ValueError("market event times must be timezone-aware")
    return parsed.astimezone(UTC)


class MarketAgent(AgentRuntime):
    agent_id = "AGT-MKT-001"
    prompt_id = "MARKET-PROMPT"
    output_contract = "MKT-OUT-MARKET-RESULT"
    error_contract = "MKT-OUT-ERROR"
    cancellation_contract = "MKT-OUT-CANCELLATION"
    required_authority = AuthorityClass.OBSERVE
    operations = frozenset({"observe_market"})

    def handle(self, task: AgentTask):
        manifest = task.payload.get("data_manifest")
        if not isinstance(manifest, dict) or manifest.get("approved") is not True:
            return self.rejected(task, "an approved Data Manifest is required")
        if manifest.get("tenant_id") not in {None, task.tenant_id}:
            raise PermissionError("Data Manifest tenant mismatch")
        observations = task.payload.get("observations", [])
        if not isinstance(observations, list):
            raise TypeError("observations must be a list")
        allowed_sources = set(manifest.get("allowed_sources", []))
        allowed_fields = set(manifest.get("allowed_fields", []))
        requested_fields = set(task.payload.get("requested_fields", []))
        max_age = int(manifest.get("max_age_seconds", 300))
        max_future_skew = int(manifest.get("max_future_skew_seconds", 5))
        clock_mode = str(manifest.get("clock_mode", "LIVE"))
        if clock_mode == "PAPER_SNAPSHOT":
            now = _aware_time(manifest.get("simulated_as_of"))
            if now > task.created_at.astimezone(UTC):
                raise ValueError("paper snapshot clock cannot exceed task creation time")
        elif clock_mode == "LIVE":
            now = task.created_at.astimezone(UTC)
        else:
            raise ValueError("unsupported Data Manifest clock mode")
        normalized: list[dict[str, Any]] = []
        stale: list[str] = []
        conflicts: list[dict[str, Any]] = []
        seen: dict[tuple[str, str], Any] = {}
        for raw in observations:
            if not isinstance(raw, dict):
                raise TypeError("each observation must be an object")
            source_id = str(raw.get("source_id", ""))
            field = str(raw.get("field", ""))
            if allowed_sources and source_id not in allowed_sources:
                raise PermissionError(f"source is not admitted: {source_id}")
            if allowed_fields and field not in allowed_fields:
                raise PermissionError(f"field is not admitted: {field}")
            event_time = _aware_time(raw.get("event_time"))
            age = (now - event_time).total_seconds()
            if age < -max_future_skew:
                raise ValueError("market event time exceeds admitted future clock skew")
            item = {**raw, "event_time": event_time.isoformat(), "freshness": "STALE" if age > max_age else "FRESH", "age_seconds": max(0.0, age)}
            normalized.append(item)
            if age > max_age:
                stale.append(field)
            key = (str(raw.get("instrument_id", "")), field)
            if key in seen and seen[key] != raw.get("value"):
                conflicts.append({"instrument_id": key[0], "field": field, "values": [seen[key], raw.get("value")]})
            seen[key] = raw.get("value")
        returned_fields = {str(item.get("field", "")) for item in normalized}
        missing_fields = sorted(requested_fields - returned_fields)
        market_data_status = (
            "UNAVAILABLE"
            if not normalized
            else "QUALIFIED"
            if missing_fields or stale or conflicts
            else "PAPER_SNAPSHOT_CURRENT"
            if clock_mode == "PAPER_SNAPSHOT"
            else "CURRENT"
        )
        data = {
            "status": "DATA_ABSTENTION" if not normalized else ("PARTIAL" if missing_fields or stale or conflicts else "SUCCESS"),
            "market_data_status": market_data_status,
            "data_mode": clock_mode,
            "normalized_request": {"objective": task.objective, "requested_fields": sorted(requested_fields)},
            "observations": normalized,
            "freshness_summary": {"max_age_seconds": max_age, "stale_count": len(stale), "evaluated_at": now.isoformat()},
            "quality_summary": {"observation_count": len(normalized), "conflict_count": len(conflicts)},
            "missing_fields": missing_fields,
            "stale_fields": sorted(set(stale)),
            "conflicts": conflicts,
            "source_snapshot_register": sorted({str(item.get("source_id")) for item in normalized}),
            "downstream_restrictions": ["Descriptive observation only", "No strategy, Risk, trade, portfolio, or execution implication"],
        }
        missing = tuple(missing_fields) + (("fresh observations",) if stale else ()) + (("conflict resolution",) if conflicts else ())
        if not normalized:
            missing = missing or ("authorized market observations",)
        return self.partial(task, data, missing=missing) if missing else self.complete(task, data)
