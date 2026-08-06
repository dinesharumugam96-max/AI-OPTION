"""Authority assignments are evidence; they never grant themselves."""

from enum import StrEnum

from pydantic import BaseModel, ConfigDict, Field


class AuthorityClass(StrEnum):
    OBSERVE = "observe"
    ADVISE = "advise"
    PLAN = "plan"
    VALIDATE = "validate"
    ORCHESTRATE = "orchestrate"
    PROPOSE_WRITE = "propose_write"
    EXECUTE = "execute"


class AuthorityStatus(StrEnum):
    ASSIGNED = "assigned"
    LIMITED = "limited"
    PROHIBITED = "prohibited"
    CONFLICTING = "conflicting"


class AuthorityContext(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    context_id: str = Field(min_length=1)
    tenant_id: str = Field(min_length=1)
    principal_id: str = Field(min_length=1)
    agent_id: str = Field(pattern=r"^AGT-[A-Z]+-\d{3}$")
    granted: frozenset[AuthorityClass] = frozenset()
    allowed_tools: frozenset[str] = frozenset()
    allowed_resources: frozenset[str] = frozenset()


class AuthorityDecision(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    allowed: bool
    authority: AuthorityClass
    reason: str = Field(min_length=1)
    policy_version: str = "1.0.0"
