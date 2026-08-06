"""Dependency-light retrieval pipeline with replaceable embedding and store ports."""

from __future__ import annotations

from hashlib import sha256
from math import sqrt
from typing import Protocol

from ..vector_store.interfaces import VectorStore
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


class RetrievalPipeline:
    def __init__(self, store: VectorStore, embedder: Embedder | None = None, builder: ResultBuilder | None = None) -> None:
        self.store = store
        self.embedder = embedder or HashingEmbedder()
        self.builder = builder or ResultBuilder()

    def retrieve(self, request: RetrievalQuery) -> RetrievalResult:
        embedding = self.embedder.embed(request.text)
        matches = self.store.search(vector_query(request, embedding, self.embedder.version))
        return self.builder.build(query_id=request.query_id, matches=matches, result_k=request.result_k, min_score=request.min_score, max_context_chars=request.max_context_chars)
