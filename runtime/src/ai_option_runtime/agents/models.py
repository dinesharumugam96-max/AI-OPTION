"""Shared execution task and externally supplied research records."""

from __future__ import annotations

from datetime import UTC, datetime
from typing import Any

from pydantic import AwareDatetime, BaseModel, ConfigDict, Field, model_validator

from runtime.schemas.authority import AuthorityContext
from runtime.schemas.evidence import EvidenceRef
from runtime.schemas.lifecycle import RunState


class AgentTask(BaseModel):
    """A fully attributed, task-scoped request admitted by an agent runtime."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    request_id: str = Field(min_length=1)
    message_id: str = Field(min_length=1)
    correlation_id: str = Field(min_length=1)
    causation_id: str = Field(min_length=1)
    delegation_id: str = Field(min_length=1)
    tenant_id: str = Field(min_length=1)
    run_id: str = Field(min_length=1)
    task_id: str = Field(min_length=1)
    recipient_agent_id: str = Field(pattern=r"^AGT-[A-Z]+-\d{3}$")
    operation: str = Field(min_length=1)
    objective: str = Field(min_length=1)
    authority_context: AuthorityContext
    lifecycle_state: RunState = RunState.RUNNING
    deadline: AwareDatetime | None = None
    cancelled: bool = False
    payload: dict[str, Any] = Field(default_factory=dict)
    evidence: tuple[EvidenceRef, ...] = ()
    created_at: AwareDatetime = Field(default_factory=lambda: datetime.now(UTC))
    schema_version: str = "1.0.0"

    @model_validator(mode="after")
    def scope_matches_authority_context(self) -> "AgentTask":
        if self.authority_context.tenant_id != self.tenant_id:
            raise ValueError("task and authority context tenant differ")
        if self.authority_context.agent_id != self.recipient_agent_id:
            raise ValueError("authority context is for a different agent")
        return self


class ResearchRecord(BaseModel):
    """Untrusted external record returned by an injected authorized provider."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    source_id: str = Field(min_length=1)
    uri: str = Field(min_length=1)
    title: str = Field(min_length=1)
    excerpt: str = Field(min_length=1)
    published_at: AwareDatetime | None = None
    retrieved_at: AwareDatetime = Field(default_factory=lambda: datetime.now(UTC))
    content_hash: str = Field(pattern=r"^[0-9a-f]{64}$")
