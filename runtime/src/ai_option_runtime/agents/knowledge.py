"""P6-002: source-grounded internal knowledge retrieval runtime."""

from runtime.retrieval import RetrievalPipeline, RetrievalQuery
from runtime.schemas.authority import AuthorityClass

from .base import AgentRuntime
from .models import AgentTask


class KnowledgeAgent(AgentRuntime):
    agent_id = "AGT-KNW-001"
    prompt_id = "KNOWLEDGE-PROMPT"
    output_contract = "KNW-OUT-KNOWLEDGE-RESULT"
    error_contract = "KNW-OUT-ERROR"
    cancellation_contract = "KNW-OUT-CANCELLATION"
    required_authority = AuthorityClass.OBSERVE
    operations = frozenset({"retrieve_knowledge"})

    def __init__(self, retrieval: RetrievalPipeline | None = None, **kwargs) -> None:
        super().__init__(**kwargs)
        self.retrieval = retrieval

    def handle(self, task: AgentTask):
        query = str(task.payload.get("query", "")).strip()
        if not query:
            raise ValueError("query is required")
        manifest = task.payload.get("source_manifest")
        if not isinstance(manifest, dict) or manifest.get("approved") is not True:
            return self.rejected(task, "an approved source manifest is required")
        if manifest.get("tenant_id") not in {None, task.tenant_id}:
            raise PermissionError("source manifest tenant mismatch")
        if self.retrieval is None:
            return self.partial(
                task,
                {
                    "knowledge_status": "RETRIEVAL_ABSTENTION",
                    "knowledge_snapshot_version": "UNAVAILABLE",
                    "knowledge_snapshot_hash": "UNAVAILABLE",
                    "query": query,
                    "claim_groups": [],
                    "citation_package": [],
                },
                missing=("registered retrieval adapter",),
            )
        request = RetrievalQuery(
            query_id=task.request_id,
            tenant_id=task.tenant_id,
            text=query,
            allowed_acl=frozenset(manifest.get("allowed_acl", [])),
            metadata_filter=dict(manifest.get("metadata_filter", {})),
            candidate_k=int(task.payload.get("candidate_k", 20)),
            result_k=int(task.payload.get("result_k", 5)),
            min_score=float(task.payload.get("min_score", 0.15)),
        )
        retrieved = self.retrieval.retrieve(request)
        data = {
            "knowledge_status": "SOURCE_ABSTENTION" if retrieved.abstained else "GROUNDED",
            "knowledge_snapshot_version": getattr(
                self.retrieval,
                "knowledge_snapshot_version",
                "UNVERSIONED",
            ),
            "knowledge_snapshot_hash": getattr(
                self.retrieval,
                "knowledge_snapshot_hash",
                "UNAVAILABLE",
            ),
            "normalized_query": query,
            "grounded_context": retrieved.context,
            "claim_groups": [{"claim_group_id": f"claim-{index + 1}", "evidence_id": item.evidence_id, "source_id": item.provenance.source_id} for index, item in enumerate(retrieved.evidence)],
            "citation_package": [item.model_dump(mode="json") for item in retrieved.evidence],
            "source_manifest_reference": manifest.get("manifest_id", "UNSPECIFIED"),
            "downstream_restrictions": ["No current-market implication", "No strategy, Risk, planning, or execution approval"],
        }
        if retrieved.abstained:
            return self.partial(task, data, missing=("source above relevance threshold",), evidence=retrieved.evidence)
        return self.complete(task, data, evidence=retrieved.evidence)
