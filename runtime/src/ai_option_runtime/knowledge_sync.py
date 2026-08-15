"""Governed, versioned and atomically promoted local knowledge snapshots."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
from threading import RLock
from typing import Any

from runtime.retrieval import HashingEmbedder, RetrievalPipeline, RetrievalQuery
from runtime.vector_store import InMemoryVectorStore, VectorRecord


class KnowledgeSyncError(RuntimeError):
    """Raised when a candidate snapshot cannot be safely admitted."""


@dataclass(frozen=True)
class ApprovedSource:
    path: str
    source_id: str
    group_id: str
    source_version: str
    corpus: str
    acl: frozenset[str]
    content_hash: str
    text: str


@dataclass(frozen=True)
class SyncPlan:
    manifest_id: str
    manifest_version: str
    tenant_id: str
    snapshot_version: str
    snapshot_hash: str
    sources: tuple[ApprovedSource, ...]
    added_sources: tuple[str, ...]
    changed_sources: tuple[str, ...]
    removed_sources: tuple[str, ...]
    unchanged_sources: tuple[str, ...]
    metadata_changed: bool

    @property
    def has_changes(self) -> bool:
        return bool(
            self.added_sources
            or self.changed_sources
            or self.removed_sources
            or self.metadata_changed
        )


@dataclass(frozen=True)
class KnowledgeSnapshot:
    version: str
    snapshot_hash: str
    manifest_id: str
    manifest_version: str
    tenant_id: str
    source_hashes: dict[str, str]
    records_by_source: dict[str, tuple[VectorRecord, ...]]
    pipeline: RetrievalPipeline
    source_count: int
    record_count: int
    duplicate_chunk_count: int
    rebuilt_record_count: int
    reused_record_count: int


def _chunk_markdown(text: str, *, max_chars: int = 1_800):
    current: list[str] = []
    current_size = 0

    for paragraph in text.split("\n\n"):
        paragraph = paragraph.strip()
        if not paragraph:
            continue
        if len(paragraph) > max_chars:
            if current:
                yield "\n\n".join(current)
                current = []
                current_size = 0
            for start in range(0, len(paragraph), max_chars):
                yield paragraph[start : start + max_chars]
            continue
        added_size = len(paragraph) + (2 if current else 0)
        if current and current_size + added_size > max_chars:
            yield "\n\n".join(current)
            current = [paragraph]
            current_size = len(paragraph)
        else:
            current.append(paragraph)
            current_size += added_size

    if current:
        yield "\n\n".join(current)


def _source_id(path: str) -> str:
    readable = re.sub(r"[^a-z0-9]+", "-", Path(path).stem.casefold()).strip("-")
    return f"{readable[:40]}-{sha256(path.encode('utf-8')).hexdigest()[:10]}"


class VersionedKnowledgeService:
    """Build candidates off-line and swap the active retrieval snapshot atomically."""

    def __init__(
        self,
        *,
        repository_root: Path,
        tenant_id: str = "tenant-a",
        manifest_path: Path | None = None,
    ) -> None:
        self.repository_root = repository_root.resolve()
        self.tenant_id = tenant_id
        self.manifest_path = (
            manifest_path.resolve()
            if manifest_path is not None
            else self.repository_root / "knowledge_base" / "source_manifest.json"
        )
        self.embedder = HashingEmbedder()
        self._lock = RLock()
        self._active: KnowledgeSnapshot | None = None
        self._candidates: dict[str, KnowledgeSnapshot] = {}
        self._startup_error: str | None = None

        try:
            plan = self.inspect_changes()
            token, _ = self.build_candidate(plan)
            self.validate_candidate(token)
            self.promote_candidate(token)
        except Exception as exc:  # fail closed without breaking graph import
            self._startup_error = f"{type(exc).__name__}: {exc}"

    @property
    def active_snapshot(self) -> KnowledgeSnapshot:
        with self._lock:
            if self._active is None:
                detail = self._startup_error or "no candidate has been promoted"
                raise KnowledgeSyncError(f"no valid active knowledge snapshot: {detail}")
            return self._active

    @property
    def active_version(self) -> str:
        return self.active_snapshot.version

    @property
    def active_hash(self) -> str:
        return self.active_snapshot.snapshot_hash

    def retrieve(self, request: RetrievalQuery):
        snapshot = self.active_snapshot
        return snapshot.pipeline.retrieve(request)

    def _safe_root(self, relative_root: str) -> Path:
        if not relative_root or Path(relative_root).is_absolute():
            raise KnowledgeSyncError("source group root must be repository-relative")
        resolved = (self.repository_root / relative_root).resolve()
        if resolved != self.repository_root and self.repository_root not in resolved.parents:
            raise KnowledgeSyncError("source group root escapes repository")
        if not resolved.is_dir():
            raise KnowledgeSyncError(f"source group root is missing: {relative_root}")
        return resolved

    def _load_sources(self) -> tuple[dict[str, Any], tuple[ApprovedSource, ...]]:
        try:
            manifest = json.loads(self.manifest_path.read_text(encoding="utf-8"))
        except Exception as exc:
            raise KnowledgeSyncError(f"source manifest is unreadable: {exc}") from exc

        if manifest.get("schema_version") != "1.0.0":
            raise KnowledgeSyncError("unsupported source manifest schema")
        if manifest.get("approved") is not True:
            raise KnowledgeSyncError("source manifest is not approved")
        if manifest.get("tenant_id") != self.tenant_id:
            raise KnowledgeSyncError("source manifest tenant mismatch")
        if manifest.get("embedding_model_version") != self.embedder.version:
            raise KnowledgeSyncError("embedding model version requires an approved rebuild")
        if not str(manifest.get("manifest_id", "")).strip():
            raise KnowledgeSyncError("manifest_id is required")
        if not str(manifest.get("manifest_version", "")).strip():
            raise KnowledgeSyncError("manifest_version is required")

        groups = manifest.get("groups")
        if not isinstance(groups, list) or not groups:
            raise KnowledgeSyncError("at least one approved source group is required")

        sources: list[ApprovedSource] = []
        seen_paths: set[str] = set()

        for group in groups:
            if not isinstance(group, dict) or group.get("status") != "approved":
                raise KnowledgeSyncError("every source group must be approved")
            group_id = str(group.get("group_id", "")).strip()
            pattern = str(group.get("glob", "")).strip()
            corpus = str(group.get("corpus", "")).strip()
            source_version = str(group.get("source_version", "")).strip()
            acl = frozenset(str(item) for item in group.get("acl", []) if str(item))
            if not all((group_id, pattern, corpus, source_version)) or not acl:
                raise KnowledgeSyncError(f"source group is incomplete: {group_id or 'UNNAMED'}")
            if Path(pattern).is_absolute() or ".." in Path(pattern).parts:
                raise KnowledgeSyncError(f"unsafe source glob in group: {group_id}")

            root = self._safe_root(str(group.get("root", "")))
            files = sorted(
                (path for path in root.glob(pattern) if path.is_file()),
                key=lambda path: path.relative_to(self.repository_root).as_posix(),
            )
            expected_count = int(group.get("expected_file_count", -1))
            if len(files) != expected_count:
                raise KnowledgeSyncError(
                    f"source count mismatch for {group_id}: expected {expected_count}, found {len(files)}"
                )

            tree_hasher = sha256()
            group_sources: list[ApprovedSource] = []
            for path in files:
                relative = path.relative_to(self.repository_root).as_posix()
                if relative in seen_paths:
                    raise KnowledgeSyncError(f"duplicate approved source path: {relative}")
                seen_paths.add(relative)
                raw = path.read_bytes()
                try:
                    text = raw.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")
                except UnicodeDecodeError as exc:
                    raise KnowledgeSyncError(f"approved source is not UTF-8: {relative}") from exc
                content_hash = sha256(text.encode("utf-8")).hexdigest()
                tree_hasher.update(relative.encode("utf-8"))
                tree_hasher.update(b"\0")
                tree_hasher.update(content_hash.encode("ascii"))
                tree_hasher.update(b"\n")
                group_sources.append(
                    ApprovedSource(
                        path=relative,
                        source_id=_source_id(relative),
                        group_id=group_id,
                        source_version=source_version,
                        corpus=corpus,
                        acl=acl,
                        content_hash=content_hash,
                        text=text,
                    )
                )

            if tree_hasher.hexdigest() != group.get("tree_sha256"):
                raise KnowledgeSyncError(
                    f"approved tree hash mismatch for {group_id}; update and reapprove the manifest"
                )
            sources.extend(group_sources)

        return manifest, tuple(sources)

    def inspect_changes(self) -> SyncPlan:
        manifest, sources = self._load_sources()
        source_hashes = {source.path: source.content_hash for source in sources}
        digest = sha256()
        digest.update(str(manifest["manifest_id"]).encode("utf-8"))
        digest.update(b"\0")
        digest.update(str(manifest["manifest_version"]).encode("utf-8"))
        digest.update(b"\0")
        digest.update(self.embedder.version.encode("utf-8"))
        for path, content_hash in sorted(source_hashes.items()):
            digest.update(path.encode("utf-8"))
            digest.update(b"\0")
            digest.update(content_hash.encode("ascii"))
            digest.update(b"\n")
        snapshot_hash = digest.hexdigest()
        snapshot_version = f"{manifest['manifest_version']}+{snapshot_hash[:12]}"

        with self._lock:
            active = self._active
        previous = active.source_hashes if active is not None else {}
        added = sorted(path for path in source_hashes if path not in previous)
        changed = sorted(
            path for path, value in source_hashes.items()
            if path in previous and previous[path] != value
        )
        removed = sorted(path for path in previous if path not in source_hashes)
        unchanged = sorted(
            path for path, value in source_hashes.items()
            if previous.get(path) == value
        )

        if active is not None and snapshot_hash != active.snapshot_hash:
            if str(manifest["manifest_version"]) == active.manifest_version:
                raise KnowledgeSyncError(
                    "manifest_version must change before modified sources can be promoted"
                )

        metadata_changed = active is not None and (
            str(manifest["manifest_id"]) != active.manifest_id
            or str(manifest["manifest_version"]) != active.manifest_version
        )

        return SyncPlan(
            manifest_id=str(manifest["manifest_id"]),
            manifest_version=str(manifest["manifest_version"]),
            tenant_id=self.tenant_id,
            snapshot_version=snapshot_version,
            snapshot_hash=snapshot_hash,
            sources=sources,
            added_sources=tuple(added),
            changed_sources=tuple(changed),
            removed_sources=tuple(removed),
            unchanged_sources=tuple(unchanged),
            metadata_changed=metadata_changed,
        )

    def build_candidate(self, plan: SyncPlan) -> tuple[str, KnowledgeSnapshot]:
        with self._lock:
            active = self._active

        unchanged = set(plan.unchanged_sources)
        records_by_source: dict[str, tuple[VectorRecord, ...]] = {}
        rebuilt_record_count = 0
        reused_record_count = 0
        duplicate_chunk_count = 0
        seen_chunks: set[str] = set()

        for source in plan.sources:
            prior_records = (
                active.records_by_source.get(source.path, ())
                if active is not None and source.path in unchanged
                else ()
            )
            source_records: list[VectorRecord] = []
            if prior_records:
                for record in prior_records:
                    if record.content_hash in seen_chunks:
                        duplicate_chunk_count += 1
                        continue
                    seen_chunks.add(record.content_hash)
                    metadata = dict(record.metadata)
                    metadata.update(
                        {
                            "manifest_id": plan.manifest_id,
                            "manifest_version": plan.manifest_version,
                            "knowledge_snapshot_version": plan.snapshot_version,
                        }
                    )
                    source_records.append(record.model_copy(update={"metadata": metadata}))
                    reused_record_count += 1
            else:
                for index, chunk in enumerate(_chunk_markdown(source.text), start=1):
                    chunk_hash = sha256(chunk.encode("utf-8")).hexdigest()
                    if chunk_hash in seen_chunks:
                        duplicate_chunk_count += 1
                        continue
                    seen_chunks.add(chunk_hash)
                    source_records.append(
                        VectorRecord(
                            record_id=f"{source.source_id}-{index:04d}",
                            tenant_id=self.tenant_id,
                            source_id=source.source_id,
                            location=f"{source.path}#chunk-{index}",
                            text=chunk,
                            vector=self.embedder.embed(chunk),
                            acl=source.acl,
                            metadata={
                                "status": "approved",
                                "corpus": source.corpus,
                                "group_id": source.group_id,
                                "source_path": source.path,
                                "source_version": source.source_version,
                                "manifest_id": plan.manifest_id,
                                "manifest_version": plan.manifest_version,
                                "knowledge_snapshot_version": plan.snapshot_version,
                            },
                            content_hash=chunk_hash,
                            embedding_model_version=self.embedder.version,
                        )
                    )
                    rebuilt_record_count += 1
            records_by_source[source.path] = tuple(source_records)

        store = InMemoryVectorStore()
        record_count = 0
        for records in records_by_source.values():
            for record in records:
                store.upsert(record)
                record_count += 1
        candidate = KnowledgeSnapshot(
            version=plan.snapshot_version,
            snapshot_hash=plan.snapshot_hash,
            manifest_id=plan.manifest_id,
            manifest_version=plan.manifest_version,
            tenant_id=plan.tenant_id,
            source_hashes={source.path: source.content_hash for source in plan.sources},
            records_by_source=records_by_source,
            pipeline=RetrievalPipeline(store=store, embedder=self.embedder),
            source_count=len(plan.sources),
            record_count=record_count,
            duplicate_chunk_count=duplicate_chunk_count,
            rebuilt_record_count=rebuilt_record_count,
            reused_record_count=reused_record_count,
        )
        token = plan.snapshot_hash
        with self._lock:
            self._candidates[token] = candidate
        return token, candidate

    def validate_candidate(self, token: str) -> dict[str, Any]:
        with self._lock:
            candidate = self._candidates.get(token)
        if candidate is None:
            raise KnowledgeSyncError("candidate snapshot token is unknown")
        if candidate.source_count < 1 or candidate.record_count < 1:
            raise KnowledgeSyncError("candidate snapshot is empty")
        empty_sources = sorted(
            path for path, records in candidate.records_by_source.items() if not records
        )
        if empty_sources:
            raise KnowledgeSyncError(
                f"approved sources produced no unique records: {', '.join(empty_sources[:3])}"
            )
        smoke = candidate.pipeline.retrieve(
            RetrievalQuery(
                query_id="knowledge-sync-smoke",
                tenant_id=self.tenant_id,
                text="option risk volatility strategy",
                allowed_acl=frozenset({"education"}),
                candidate_k=20,
                result_k=3,
                min_score=-1.0,
            )
        )
        if smoke.abstained or not smoke.evidence:
            raise KnowledgeSyncError("candidate retrieval smoke test failed")
        return {
            "validation_status": "PASS",
            "source_count": candidate.source_count,
            "record_count": candidate.record_count,
            "duplicate_chunk_count": candidate.duplicate_chunk_count,
            "smoke_evidence_count": len(smoke.evidence),
        }

    def promote_candidate(self, token: str) -> KnowledgeSnapshot:
        with self._lock:
            candidate = self._candidates.pop(token, None)
            if candidate is None:
                raise KnowledgeSyncError("candidate snapshot token is unknown")
            self._active = candidate
            self._startup_error = None
            self._candidates.clear()
            return candidate

    def discard_candidate(self, token: str) -> None:
        with self._lock:
            self._candidates.pop(token, None)


class VersionedRetrievalAdapter:
    """Stable dependency injected into agents while active snapshots can change."""

    def __init__(self, service: VersionedKnowledgeService) -> None:
        self.service = service

    @property
    def knowledge_snapshot_version(self) -> str:
        return self.service.active_version

    @property
    def knowledge_snapshot_hash(self) -> str:
        return self.service.active_hash

    def retrieve(self, request: RetrievalQuery):
        return self.service.retrieve(request)


_SERVICES: dict[tuple[str, str], VersionedKnowledgeService] = {}
_SERVICES_LOCK = RLock()


def get_knowledge_service(
    *,
    tenant_id: str = "tenant-a",
    repository_root: Path | None = None,
) -> VersionedKnowledgeService:
    root = (repository_root or Path(__file__).resolve().parents[3]).resolve()
    key = (str(root), tenant_id)
    with _SERVICES_LOCK:
        service = _SERVICES.get(key)
        if service is None:
            service = VersionedKnowledgeService(repository_root=root, tenant_id=tenant_id)
            _SERVICES[key] = service
        return service


__all__ = [
    "ApprovedSource",
    "KnowledgeSnapshot",
    "KnowledgeSyncError",
    "SyncPlan",
    "VersionedKnowledgeService",
    "VersionedRetrievalAdapter",
    "get_knowledge_service",
]
