"""Replaceable vector-store port."""

from typing import Protocol
from .models import VectorRecord, VectorSearchQuery, VectorSearchResult


class VectorStore(Protocol):
    def upsert(self, record: VectorRecord) -> None: ...
    def delete(self, *, tenant_id: str, record_id: str) -> bool: ...
    def search(self, query: VectorSearchQuery) -> tuple[VectorSearchResult, ...]: ...
    def search_lexical(
        self,
        query: VectorSearchQuery,
        text: str,
    ) -> tuple[VectorSearchResult, ...]: ...
