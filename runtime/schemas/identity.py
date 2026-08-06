"""Canonical type-prefixed identities and tenant scope."""

from datetime import UTC, datetime
from typing import Annotated, Literal
from uuid import uuid4

from pydantic import BaseModel, ConfigDict, Field, field_validator

Identifier = Annotated[str, Field(pattern=r"^[a-z][a-z0-9_]*_[A-Za-z0-9-]+$")]


def new_id(prefix: str) -> str:
    if not prefix or not prefix.replace("_", "").isalnum() or not prefix[0].isalpha():
        raise ValueError("invalid ID prefix")
    return f"{prefix}_{uuid4().hex}"


class ScopedIdentity(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    tenant_id: Identifier
    user_id: Identifier
    session_id: Identifier | None = None


class AgentIdentity(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    agent_id: str = Field(pattern=r"^AGT-[A-Z]+-\d{3}$")
    agent_version: str = Field(pattern=r"^\d+\.\d+\.\d+$")
    kind: Literal["agent"] = "agent"


class PrincipalIdentity(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    principal_id: Identifier
    tenant_id: Identifier
    kind: Literal["human", "service", "runtime"]
    authenticated_at: datetime = Field(default_factory=lambda: datetime.now(UTC))

    @field_validator("authenticated_at")
    @classmethod
    def require_timezone(cls, value: datetime) -> datetime:
        if value.tzinfo is None:
            raise ValueError("authenticated_at must be timezone-aware")
        return value
