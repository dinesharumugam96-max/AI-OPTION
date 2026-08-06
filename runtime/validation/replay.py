"""Scope-bound idempotency and changed-payload detection."""

import json
from hashlib import sha256
from threading import RLock
from typing import Any
from .base import ValidationOutcome


class ReplayGuard:
    def __init__(self) -> None:
        self._seen: dict[tuple[str, str], str] = {}
        self._lock = RLock()

    def validate(self, *, scope: str, idempotency_key: str, payload: Any) -> ValidationOutcome:
        digest = sha256(json.dumps(payload, sort_keys=True, separators=(",", ":"), default=str).encode("utf-8")).hexdigest()
        key = (scope, idempotency_key)
        with self._lock:
            previous = self._seen.get(key)
            if previous is None:
                self._seen[key] = digest
                return ValidationOutcome.pass_("replay", duplicate=False, payload_hash=digest)
            if previous != digest:
                return ValidationOutcome.fail("replay", "REPLAY_CONFLICT", "idempotency key was reused with a changed payload")
            return ValidationOutcome.pass_("replay", duplicate=True, payload_hash=digest)
