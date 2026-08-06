"""Vector records keep tenant and source metadata beside every embedding."""

from typing import Any
from pydantic import BaseModel, ConfigDict, Field, field_validator


class VectorRecord(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    record_id: str = Field(min_length=1)
    tenant_id: str = Field(min_length=1)
    source_id: str = Field(min_length=1)
    location: str = Field(min_length=1)
    text: str = Field(min_length=1)
    vector: tuple[float, ...] = Field(min_length=1)
    acl: frozenset[str] = frozenset()
    metadata: dict[str, Any] = {}
    content_hash: str = Field(min_length=1)
    embedding_model_version: str = Field(min_length=1)
    schema_version: int = Field(default=1, ge=1)


class VectorSearchQuery(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    tenant_id: str = Field(min_length=1)
    vector: tuple[float, ...] = Field(min_length=1)
    k: int = Field(default=5, ge=1, le=100)
    allowed_acl: frozenset[str] = frozenset()
    metadata_filter: dict[str, Any] = {}
    embedding_model_version: str = Field(min_length=1)


class VectorSearchResult(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    record: VectorRecord
    score: float = Field(ge=-1, le=1)
