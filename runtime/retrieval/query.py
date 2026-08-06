"""Online retrieval request contract."""

from typing import Any
from pydantic import BaseModel, ConfigDict, Field


class RetrievalQuery(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    query_id: str = Field(min_length=1)
    tenant_id: str = Field(min_length=1)
    text: str = Field(min_length=1)
    allowed_acl: frozenset[str] = frozenset()
    metadata_filter: dict[str, Any] = {}
    candidate_k: int = Field(default=20, ge=1, le=100)
    result_k: int = Field(default=5, ge=1, le=20)
    min_score: float = Field(default=0.15, ge=-1, le=1)
    max_context_chars: int = Field(default=12_000, ge=256)
