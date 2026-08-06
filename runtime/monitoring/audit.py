"""Append-only, tenant-scoped, tamper-evident audit chain."""

from __future__ import annotations

import json
from datetime import UTC, datetime
from hashlib import sha256
from threading import RLock
from typing import Any
from pydantic import BaseModel, ConfigDict, Field
from ..schemas.identity import new_id
from .redaction import redact


class AuditEvent(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    event_id: str
    sequence: int = Field(ge=1)
    tenant_id: str
    actor_id: str
    action: str
    target_id: str | None = None
    outcome: str
    details: dict[str, Any]
    previous_hash: str
    event_hash: str
    created_at: datetime
    schema_version: int = 1


class AuditLog:
    GENESIS = "0" * 64

    def __init__(self) -> None:
        self._events: list[AuditEvent] = []
        self._lock = RLock()

    @staticmethod
    def _hash(payload: dict[str, Any]) -> str:
        encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"), default=str).encode("utf-8")
        return sha256(encoded).hexdigest()

    def append(self, *, tenant_id: str, actor_id: str, action: str, outcome: str, target_id: str | None = None, details: dict[str, Any] | None = None) -> AuditEvent:
        with self._lock:
            created_at = datetime.now(UTC)
            payload = {
                "event_id": new_id("audit"), "sequence": len(self._events) + 1,
                "tenant_id": tenant_id, "actor_id": actor_id, "action": action,
                "target_id": target_id, "outcome": outcome, "details": redact(details or {}),
                "previous_hash": self._events[-1].event_hash if self._events else self.GENESIS,
                "created_at": created_at, "schema_version": 1,
            }
            event = AuditEvent(**payload, event_hash=self._hash(payload))
            self._events.append(event)
            return event

    def list(self, *, tenant_id: str) -> tuple[AuditEvent, ...]:
        with self._lock:
            return tuple(event for event in self._events if event.tenant_id == tenant_id)

    def verify(self) -> bool:
        previous = self.GENESIS
        for event in self._events:
            payload = event.model_dump(exclude={"event_hash"})
            if event.previous_hash != previous or self._hash(payload) != event.event_hash:
                return False
            previous = event.event_hash
        return True
