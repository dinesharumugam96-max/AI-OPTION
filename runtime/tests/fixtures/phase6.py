"""Shared deterministic fixtures for the Phase 6 agent runtime tests."""

from __future__ import annotations

from datetime import UTC, datetime
from hashlib import sha256
from pathlib import Path
import sys
from typing import Any


RUNTIME_ROOT = Path(__file__).resolve().parents[2]
SOURCE_ROOT = RUNTIME_ROOT / "src"
if str(SOURCE_ROOT) not in sys.path:
    sys.path.insert(0, str(SOURCE_ROOT))

from ai_option_runtime.agents import AgentTask  # noqa: E402
from runtime.retrieval import HashingEmbedder, RetrievalPipeline  # noqa: E402
from runtime.schemas.authority import AuthorityClass, AuthorityContext  # noqa: E402
from runtime.schemas.evidence import EvidenceRef, Provenance  # noqa: E402
from runtime.vector_store import InMemoryVectorStore, VectorRecord  # noqa: E402


NOW = datetime.now(UTC)


def evidence(*, fresh: bool = True, source_id: str = "fixture-source") -> EvidenceRef:
    return EvidenceRef(
        evidence_id=f"evidence:{source_id}",
        provenance=Provenance(
            source_id=source_id,
            location=f"fixture://{source_id}",
            content_hash=sha256(source_id.encode()).hexdigest(),
            retrieved_at=NOW,
            trust="test-fixture",
        ),
        claim_ids=("fixture-claim",),
        fresh=fresh,
    )


def task(
    agent_id: str,
    operation: str,
    authority: AuthorityClass,
    payload: dict[str, Any],
    *,
    objective: str = "Evaluate the bounded fixture request",
    tenant_id: str = "tenant-a",
    run_id: str = "run-phase6",
    correlation_id: str = "corr-phase6",
    message_id: str | None = None,
    cancelled: bool = False,
    evidence_refs: tuple[EvidenceRef, ...] = (),
) -> AgentTask:
    suffix = agent_id.lower().replace("agt-", "").replace("-", "_")
    msg = message_id or f"msg-{suffix}-{operation}"
    return AgentTask(
        request_id=f"req-{suffix}-{operation}",
        message_id=msg,
        correlation_id=correlation_id,
        causation_id="msg-parent",
        delegation_id=f"del-{suffix}-{operation}",
        tenant_id=tenant_id,
        run_id=run_id,
        task_id=f"task-{suffix}-{operation}",
        recipient_agent_id=agent_id,
        operation=operation,
        objective=objective,
        authority_context=AuthorityContext(
            context_id=f"auth-{suffix}",
            tenant_id=tenant_id,
            principal_id="user-fixture",
            agent_id=agent_id,
            granted=frozenset({authority}),
        ),
        cancelled=cancelled,
        payload=payload,
        evidence=evidence_refs,
        created_at=NOW,
    )


def retrieval_fixture(text: str = "Options delta measures price sensitivity") -> RetrievalPipeline:
    store = InMemoryVectorStore()
    embedder = HashingEmbedder()
    store.upsert(
        VectorRecord(
            record_id="record-1",
            tenant_id="tenant-a",
            source_id="internal-handbook",
            location="handbook/options#delta",
            text=text,
            vector=embedder.embed(text),
            acl=frozenset({"education"}),
            metadata={"status": "approved"},
            content_hash=sha256(text.encode()).hexdigest(),
            embedding_model_version=embedder.version,
        )
    )
    return RetrievalPipeline(store, embedder=embedder)
