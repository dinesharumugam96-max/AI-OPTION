"""Assemble a bounded citation block or an explicit abstention."""

from pydantic import BaseModel, ConfigDict
from ..schemas.evidence import EvidenceRef
from ..vector_store.models import VectorSearchResult
from .provenance import evidence_for


class RetrievalResult(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    query_id: str
    context: str
    evidence: tuple[EvidenceRef, ...]
    abstained: bool
    reason: str | None = None


class ResultBuilder:
    def build(self, *, query_id: str, matches: tuple[VectorSearchResult, ...], result_k: int, min_score: float, max_context_chars: int) -> RetrievalResult:
        selected: list[VectorSearchResult] = []
        seen_hashes: set[str] = set()
        for match in matches:
            if match.score < min_score or match.record.content_hash in seen_hashes:
                continue
            selected.append(match)
            seen_hashes.add(match.record.content_hash)
            if len(selected) == result_k:
                break
        if not selected:
            return RetrievalResult(query_id=query_id, context="No source met the retrieval threshold.", evidence=(), abstained=True, reason="LOW_CONFIDENCE_OR_EMPTY")
        passages: list[str] = []
        evidence: list[EvidenceRef] = []
        size = 0
        for match in selected:
            marker = f"[{match.record.source_id}:{match.record.location}]"
            passage = f"{marker}\n{match.record.text}"
            remaining = max_context_chars - size
            if remaining <= len(marker) + 2:
                break
            if len(passage) > remaining:
                passage = passage[:remaining]
            passages.append(passage)
            evidence.append(evidence_for(match))
            size += len(passage) + 2
        return RetrievalResult(query_id=query_id, context="\n\n".join(passages), evidence=tuple(evidence), abstained=False)
