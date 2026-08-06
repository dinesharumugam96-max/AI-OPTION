"""Scoped vector-store interface and in-memory adapter."""

from .in_memory_store import InMemoryVectorStore
from .models import VectorRecord, VectorSearchQuery, VectorSearchResult

__all__ = ["InMemoryVectorStore", "VectorRecord", "VectorSearchQuery", "VectorSearchResult"]
