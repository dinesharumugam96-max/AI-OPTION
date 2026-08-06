"""Translate indexed metadata into shared evidence references."""

from ..schemas.evidence import EvidenceRef, Provenance
from ..vector_store.models import VectorSearchResult


def evidence_for(match: VectorSearchResult) -> EvidenceRef:
    record = match.record
    return EvidenceRef(
        evidence_id=f"evidence:{record.record_id}",
        provenance=Provenance(source_id=record.source_id, location=record.location, content_hash=record.content_hash, source_version=str(record.metadata.get("source_version")) if record.metadata.get("source_version") else None, trust="untrusted"),
        score=match.score,
        fresh=not bool(record.metadata.get("stale", False)),
    )
