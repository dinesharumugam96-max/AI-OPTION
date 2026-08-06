"""Deterministic tenant/ACL-filtered vector store for non-production use."""

from math import sqrt
from threading import RLock
from .models import VectorRecord, VectorSearchQuery, VectorSearchResult


def _cosine(left: tuple[float, ...], right: tuple[float, ...]) -> float:
    if len(left) != len(right):
        raise ValueError("embedding dimension mismatch")
    denominator = sqrt(sum(value * value for value in left)) * sqrt(sum(value * value for value in right))
    if denominator == 0:
        return 0.0
    score = sum(a * b for a, b in zip(left, right, strict=True)) / denominator
    return max(-1.0, min(1.0, score))


class InMemoryVectorStore:
    def __init__(self) -> None:
        self._records: dict[tuple[str, str], VectorRecord] = {}
        self._lock = RLock()

    def upsert(self, record: VectorRecord) -> None:
        with self._lock:
            self._records[(record.tenant_id, record.record_id)] = record

    def delete(self, *, tenant_id: str, record_id: str) -> bool:
        with self._lock:
            return self._records.pop((tenant_id, record_id), None) is not None

    def search(self, query: VectorSearchQuery) -> tuple[VectorSearchResult, ...]:
        with self._lock:
            candidates = []
            for (tenant_id, _), record in self._records.items():
                if tenant_id != query.tenant_id:
                    continue
                if record.embedding_model_version != query.embedding_model_version:
                    continue
                if record.acl and record.acl.isdisjoint(query.allowed_acl):
                    continue
                if any(record.metadata.get(key) != value for key, value in query.metadata_filter.items()):
                    continue
                candidates.append(VectorSearchResult(record=record, score=_cosine(query.vector, record.vector)))
            candidates.sort(key=lambda item: (-item.score, item.record.record_id))
            return tuple(candidates[: query.k])
