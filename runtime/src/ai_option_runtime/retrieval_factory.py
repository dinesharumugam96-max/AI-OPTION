"""Build the live, versioned retrieval adapter for AGT-KNW-001."""

from pathlib import Path

from ai_option_runtime.knowledge_sync import (
    VersionedKnowledgeService,
    VersionedRetrievalAdapter,
    get_knowledge_service,
)


def build_retrieval_pipeline(
    tenant_id: str = "tenant-a",
) -> VersionedRetrievalAdapter:
    """Return an adapter that always reads the active approved snapshot."""

    service: VersionedKnowledgeService = get_knowledge_service(
        tenant_id=tenant_id,
        repository_root=Path(__file__).resolve().parents[3],
    )
    return VersionedRetrievalAdapter(service)


__all__ = ["build_retrieval_pipeline"]
