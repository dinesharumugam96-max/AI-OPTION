"""Evidence and provenance records used by every result."""

from datetime import UTC, datetime
from pydantic import BaseModel, ConfigDict, Field


class Provenance(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    source_id: str = Field(min_length=1)
    location: str = Field(min_length=1)
    content_hash: str | None = None
    source_version: str | None = None
    retrieved_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    trust: str = "untrusted"


class EvidenceRef(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    evidence_id: str = Field(min_length=1)
    provenance: Provenance
    claim_ids: tuple[str, ...] = ()
    score: float | None = Field(default=None, ge=-1, le=1)
    fresh: bool = True
