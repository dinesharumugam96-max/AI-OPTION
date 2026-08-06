"""Reject stale or future-dated evidence at admission."""

from datetime import UTC, datetime, timedelta
from .base import ValidationOutcome


def validate_freshness(observed_at: datetime, max_age_seconds: int, *, now: datetime | None = None) -> ValidationOutcome:
    current = now or datetime.now(UTC)
    if observed_at.tzinfo is None:
        return ValidationOutcome.fail("freshness", "NAIVE_TIMESTAMP", "freshness timestamps must be timezone-aware")
    if observed_at > current + timedelta(seconds=5):
        return ValidationOutcome.fail("freshness", "FUTURE_TIMESTAMP", "evidence timestamp is in the future")
    age = (current - observed_at).total_seconds()
    if age > max_age_seconds:
        return ValidationOutcome.fail("freshness", "STALE", f"evidence age {age:.1f}s exceeds {max_age_seconds}s")
    return ValidationOutcome.pass_("freshness", age_seconds=age)
