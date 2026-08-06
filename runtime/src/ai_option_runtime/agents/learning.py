"""P6-010: source-grounded educational content without advice authority."""

from runtime.retrieval import RetrievalPipeline, RetrievalQuery
from runtime.schemas.authority import AuthorityClass
from runtime.schemas.evidence import EvidenceRef

from .base import AgentRuntime
from .models import AgentTask


class LearningAgent(AgentRuntime):
    agent_id = "AGT-LRN-001"
    prompt_id = "LEARNING-PROMPT"
    output_contract = "LRN-OUT-LEARNING-RESULT"
    error_contract = "LRN-OUT-ERROR"
    cancellation_contract = "LRN-OUT-CANCELLATION"
    required_authority = AuthorityClass.ADVISE
    operations = frozenset({"teach", "summarize", "quiz"})

    def __init__(self, retrieval: RetrievalPipeline | None = None, **kwargs) -> None:
        super().__init__(**kwargs)
        self.retrieval = retrieval

    def handle(self, task: AgentTask):
        manifest = task.payload.get("learning_manifest")
        if not isinstance(manifest, dict) or manifest.get("approved") is not True:
            return self.rejected(task, "approved Learning Manifest required")
        if manifest.get("tenant_id") not in {None, task.tenant_id}:
            raise PermissionError("Learning Manifest tenant mismatch")
        mode = task.operation
        allowed_modes = set(manifest.get("allowed_modes", ["teach", "summarize", "quiz"]))
        if mode not in allowed_modes:
            raise PermissionError(f"learning mode is not admitted: {mode}")
        evidence: tuple[EvidenceRef, ...] = task.evidence
        context = str(task.payload.get("source_context", "")).strip()
        retrieval_status = "PROVIDED_CONTEXT"
        if not context and self.retrieval is not None:
            source_manifest = task.payload.get("source_manifest", {})
            retrieved = self.retrieval.retrieve(RetrievalQuery(query_id=task.request_id, tenant_id=task.tenant_id, text=str(task.payload.get("query", task.objective)), allowed_acl=frozenset(source_manifest.get("allowed_acl", [])), metadata_filter=dict(source_manifest.get("metadata_filter", {})), min_score=float(task.payload.get("min_score", 0.15))))
            context = "" if retrieved.abstained else retrieved.context
            evidence = retrieved.evidence
            retrieval_status = "SOURCE_ABSTENTION" if retrieved.abstained else "RETRIEVED"
        if not context or not evidence:
            return self.partial(task, {"learning_status": "SOURCE_ABSTENTION", "mode": mode, "lesson": None, "quiz": []}, missing=("source-grounded context and citations",), evidence=evidence)
        learner = task.payload.get("learner_profile", {})
        if not isinstance(learner, dict):
            raise TypeError("learner_profile must be an object")
        level = str(learner.get("level", "unspecified"))
        quiz_items = manifest.get("quiz_items", []) if mode == "quiz" else []
        missing: tuple[str, ...] = ()
        if mode == "quiz" and not quiz_items:
            missing = ("manifest-approved quiz items",)
        lesson = {
            "title": task.objective,
            "mode": mode,
            "learner_level": level,
            "source_grounded_content": context[: int(manifest.get("max_context_chars", 6000))],
            "key_points": list(manifest.get("key_points", [])),
            "examples": list(manifest.get("approved_examples", [])),
        }
        data = {
            "learning_status": "PARTIAL" if missing else "COMPLETE",
            "mode": mode,
            "retrieval_status": retrieval_status,
            "lesson": lesson,
            "quiz": quiz_items,
            "citations": [item.model_dump(mode="json") for item in evidence],
            "session_state_change": "NONE",
            "education_boundary": "EDUCATION_ONLY_NOT_FINANCIAL_ADVICE",
            "downstream_restrictions": ["No personalized trade recommendation", "No certification, profile mutation, persistent learning write, or execution"],
        }
        return self.partial(task, data, missing=missing, evidence=evidence) if missing else self.complete(task, data, evidence=evidence)
