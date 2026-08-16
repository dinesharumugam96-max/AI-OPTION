"""Deterministic tenant/ACL-filtered vector store for non-production use."""

from math import sqrt
import re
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


def _tokens(text: str) -> tuple[str, ...]:
    return tuple(
        token
        for token in re.findall(r"[a-z0-9]+", text.casefold())
        if len(token) > 2
    )


def _lexical_score(query_text: str, record_text: str) -> float:
    query_tokens = _tokens(query_text)
    if not query_tokens:
        return 0.0
    query_terms = set(query_tokens)
    record_tokens = _tokens(record_text)
    record_terms = set(record_tokens)
    term_coverage = len(query_terms.intersection(record_terms)) / len(query_terms)

    query_bigrams = set(zip(query_tokens, query_tokens[1:]))
    record_bigrams = set(zip(record_tokens, record_tokens[1:]))
    bigram_coverage = (
        len(query_bigrams.intersection(record_bigrams)) / len(query_bigrams)
        if query_bigrams
        else 0.0
    )
    return min(1.0, (0.8 * term_coverage) + (0.2 * bigram_coverage))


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

    def search_lexical(
        self,
        query: VectorSearchQuery,
        text: str,
    ) -> tuple[VectorSearchResult, ...]:
        with self._lock:
            candidates = []
            for (tenant_id, _), record in self._records.items():
                if tenant_id != query.tenant_id:
                    continue
                if record.embedding_model_version != query.embedding_model_version:
                    continue
                if record.acl and record.acl.isdisjoint(query.allowed_acl):
                    continue
                if any(
                    record.metadata.get(key) != value
                    for key, value in query.metadata_filter.items()
                ):
                    continue
                score = _lexical_score(text, record.text)
                if score > 0:
                    candidates.append(VectorSearchResult(record=record, score=score))
            candidates.sort(key=lambda item: (-item.score, item.record.record_id))
            return tuple(candidates[: query.k])
