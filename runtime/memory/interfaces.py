"""Memory ports. Durable implementations can replace the default adapter."""

from __future__ import annotations

from datetime import UTC, datetime
from typing import Any, Protocol
from pydantic import BaseModel, ConfigDict, Field, model_validator


class TurnRecord(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    message_id: str = Field(min_length=1)
    tenant_id: str = Field(min_length=1)
    user_id: str = Field(min_length=1)
    session_id: str = Field(min_length=1)
    role: str = Field(pattern=r"^(system|user|assistant|tool)$")
    content: str | dict[str, Any]
    trust: str = Field(pattern=r"^(trusted|untrusted)$")
    provenance: str | None = None
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    schema_version: int = 1

    @model_validator(mode="after")
    def enforce_untrusted_origin(self) -> "TurnRecord":
        if self.role in {"user", "tool"} and self.trust != "untrusted":
            raise ValueError("user and tool turns must be marked untrusted")
        return self


class MemoryReader(Protocol):
    def list_turns(self, *, tenant_id: str, user_id: str, session_id: str) -> tuple[TurnRecord, ...]: ...


class MemoryWriter(Protocol):
    def append_turn(self, turn: TurnRecord) -> None: ...
    def delete_session(self, *, tenant_id: str, user_id: str, session_id: str) -> int: ...


class MemoryAdapter(MemoryReader, MemoryWriter, Protocol):
    pass
