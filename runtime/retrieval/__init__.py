"""Scoped retrieval, ranking, provenance, and context assembly."""

from .pipeline import HashingEmbedder, RetrievalPipeline
from .query import RetrievalQuery
from .result_builder import RetrievalResult

__all__ = ["HashingEmbedder", "RetrievalPipeline", "RetrievalQuery", "RetrievalResult"]
