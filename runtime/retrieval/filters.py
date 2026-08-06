"""Build scope filters before search; post-filtering is intentionally absent."""

from .query import RetrievalQuery
from ..vector_store.models import VectorSearchQuery


def vector_query(request: RetrievalQuery, vector: tuple[float, ...], model_version: str) -> VectorSearchQuery:
    return VectorSearchQuery(tenant_id=request.tenant_id, vector=vector, k=request.candidate_k, allowed_acl=request.allowed_acl, metadata_filter=request.metadata_filter, embedding_model_version=model_version)
