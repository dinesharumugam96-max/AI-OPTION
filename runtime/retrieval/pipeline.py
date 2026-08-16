"""Dependency-light retrieval pipeline with replaceable embedding and store ports."""

from __future__ import annotations

from hashlib import sha256
from math import sqrt
from typing import Protocol

from ..vector_store.interfaces import VectorStore
from ..vector_store.models import VectorSearchResult
from .filters import vector_query
from .query import RetrievalQuery
from .result_builder import ResultBuilder, RetrievalResult


class Embedder(Protocol):
    version: str
    def embed(self, text: str) -> tuple[float, ...]: ...


class HashingEmbedder:
    """Stable token hashing for mocks/tests; not a production semantic model."""
    version = "hashing-64-v1"

    def embed(self, text: str) -> tuple[float, ...]:
        values = [0.0] * 64
        for token in text.casefold().split():
            digest = sha256(token.encode("utf-8")).digest()
            values[int.from_bytes(digest[:2], "big") % 64] += 1.0 if digest[2] % 2 else -1.0
        norm = sqrt(sum(value * value for value in values))
        return tuple(values if norm == 0 else (value / norm for value in values))


def _hybrid_matches(
    semantic_matches: tuple[VectorSearchResult, ...],
    lexical_matches: tuple[VectorSearchResult, ...],
) -> tuple[VectorSearchResult, ...]:
    candidates: dict[str, dict[str, object]] = {}
    for match in semantic_matches:
        candidates[match.record.record_id] = {
            "record": match.record,
            "semantic": max(0.0, match.score),
            "lexical": 0.0,
        }
    for match in lexical_matches:
        candidate = candidates.setdefault(
            match.record.record_id,
            {"record": match.record, "semantic": 0.0, "lexical": 0.0},
        )
        candidate["lexical"] = max(float(candidate["lexical"]), match.score)

    combined = [
        VectorSearchResult(
            record=candidate["record"],
            score=min(
                1.0,
                (0.4 * float(candidate["semantic"]))
                + (0.6 * float(candidate["lexical"])),
            ),
        )
        for candidate in candidates.values()
    ]
    combined.sort(key=lambda item: (-item.score, item.record.record_id))
    return tuple(combined)


class RetrievalPipeline:
    def __init__(self, store: VectorStore, embedder: Embedder | None = None, builder: ResultBuilder | None = None) -> None:
        self.store = store
        self.embedder = embedder or HashingEmbedder()
        self.builder = builder or ResultBuilder()

    def retrieve(self, request: RetrievalQuery) -> RetrievalResult:
        embedding = self.embedder.embed(request.text)
        scoped_query = vector_query(request, embedding, self.embedder.version)
        semantic_matches = self.store.search(scoped_query)
        lexical_matches = self.store.search_lexical(scoped_query, request.text)
        matches = _hybrid_matches(semantic_matches, lexical_matches)
        return self.builder.build(query_id=request.query_id, matches=matches, result_k=request.result_k, min_score=request.min_score, max_context_chars=request.max_context_chars)
