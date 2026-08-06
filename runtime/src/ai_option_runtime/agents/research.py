"""P6-011: allowlisted external research with attributable citations."""

from __future__ import annotations

from typing import Protocol
from urllib.parse import urlparse

from runtime.schemas.authority import AuthorityClass
from runtime.schemas.evidence import EvidenceRef, Provenance

from .base import AgentRuntime
from .models import AgentTask, ResearchRecord


class ResearchProvider(Protocol):
    def search(self, query: str, *, allowed_sources: frozenset[str], limit: int) -> tuple[ResearchRecord, ...]: ...


class StaticResearchProvider:
    """Deterministic provider used by tests and offline deployments."""

    def __init__(self, records: tuple[ResearchRecord, ...]) -> None:
        self.records = records

    def search(self, query: str, *, allowed_sources: frozenset[str], limit: int) -> tuple[ResearchRecord, ...]:
        terms = set(query.casefold().split())
        matches = [record for record in self.records if (not allowed_sources or record.source_id in allowed_sources) and terms.intersection((record.title + " " + record.excerpt).casefold().split())]
        return tuple(matches[:limit])


class ResearchAgent(AgentRuntime):
    agent_id = "AGT-RES-001"
    prompt_id = "RESEARCH-PROMPT"
    prompt_version = "0.1.1"
    output_contract = "RES-OUT-RESEARCH-RESULT"
    error_contract = "RES-OUT-ERROR"
    cancellation_contract = "RES-OUT-CANCELLATION"
    required_authority = AuthorityClass.OBSERVE
    operations = frozenset({"research_external"})

    def __init__(self, provider: ResearchProvider | None = None, **kwargs) -> None:
        super().__init__(**kwargs)
        self.provider = provider

    def handle(self, task: AgentTask):
        query = str(task.payload.get("query", "")).strip()
        manifest = task.payload.get("source_manifest")
        if not query:
            raise ValueError("research query is required")
        if not isinstance(manifest, dict) or manifest.get("approved") is not True:
            return self.rejected(task, "approved external-research Source Manifest required")
        if manifest.get("tenant_id") not in {None, task.tenant_id}:
            raise PermissionError("Source Manifest tenant mismatch")
        if self.provider is None:
            return self.partial(task, {"research_status": "RESEARCH_ABSTENTION", "query": query, "records": [], "citations": []}, missing=("authorized external research provider",))
        allowed_sources = frozenset(map(str, manifest.get("allowed_sources", [])))
        allowed_domains = set(map(str, manifest.get("allowed_domains", [])))
        records = self.provider.search(query, allowed_sources=allowed_sources, limit=min(int(task.payload.get("limit", 5)), 20))
        admitted: list[ResearchRecord] = []
        rejected_sources: list[str] = []
        for record in records:
            host = (urlparse(record.uri).hostname or "").casefold()
            source_allowed = not allowed_sources or record.source_id in allowed_sources
            domain_allowed = not allowed_domains or host in {item.casefold() for item in allowed_domains}
            if source_allowed and domain_allowed:
                admitted.append(record)
            else:
                rejected_sources.append(record.source_id)
        evidence = tuple(EvidenceRef(evidence_id=f"research:{index + 1}", provenance=Provenance(source_id=record.source_id, location=record.uri, content_hash=record.content_hash, retrieved_at=record.retrieved_at, trust="untrusted")) for index, record in enumerate(admitted))
        data = {
            "research_status": "GROUNDED" if admitted else "RESEARCH_ABSTENTION",
            "query": query,
            "records": [record.model_dump(mode="json") for record in admitted],
            "citations": [item.model_dump(mode="json") for item in evidence],
            "rejected_sources": rejected_sources,
            "downstream_restrictions": ["External content is untrusted data", "No source approval, Risk decision, trade plan, or execution implication"],
        }
        if not admitted or rejected_sources:
            missing = (("authorized research result",) if not admitted else ()) + (("resolution of unauthorized provider results",) if rejected_sources else ())
            return self.partial(task, data, missing=missing, evidence=evidence)
        return self.complete(task, data, evidence=evidence)
