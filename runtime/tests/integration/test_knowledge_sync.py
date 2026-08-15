"""Versioned knowledge snapshot and incremental promotion tests."""

from __future__ import annotations

import json
import tempfile
import unittest
from hashlib import sha256
from pathlib import Path

from runtime.retrieval import RetrievalQuery

from ai_option_runtime.knowledge_sync import (
    KnowledgeSyncError,
    VersionedKnowledgeService,
    VersionedRetrievalAdapter,
    get_knowledge_service,
)


def _tree_hash(root: Path, repository_root: Path) -> str:
    digest = sha256()
    for path in sorted(root.glob("*.md"), key=lambda item: item.as_posix()):
        relative = path.relative_to(repository_root).as_posix()
        text = path.read_text(encoding="utf-8").replace("\r\n", "\n").replace("\r", "\n")
        content_hash = sha256(text.encode("utf-8")).hexdigest()
        digest.update(relative.encode("utf-8"))
        digest.update(b"\0")
        digest.update(content_hash.encode("ascii"))
        digest.update(b"\n")
    return digest.hexdigest()


class TemporaryKnowledgeRepository:
    def __init__(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)
        self.sources = self.root / "knowledge"
        self.sources.mkdir(parents=True)
        (self.sources / "delta.md").write_text(
            "# Delta\n\nDelta describes option price sensitivity.",
            encoding="utf-8",
        )
        (self.sources / "risk.md").write_text(
            "# Risk\n\nDefined risk limits hypothetical option exposure.",
            encoding="utf-8",
        )
        (self.root / "knowledge_base").mkdir()
        self.manifest = self.root / "knowledge_base" / "source_manifest.json"
        self.write_manifest("1.0.0")

    def write_manifest(
        self,
        version: str,
        *,
        approved: bool = True,
        tree_hash: str | None = None,
    ) -> None:
        payload = {
            "schema_version": "1.0.0",
            "manifest_id": "KNW-TEST-001",
            "manifest_version": version,
            "tenant_id": "tenant-a",
            "approved": approved,
            "embedding_model_version": "hashing-64-v1",
            "groups": [
                {
                    "group_id": "test-master",
                    "root": "knowledge",
                    "glob": "*.md",
                    "source_version": version,
                    "status": "approved",
                    "corpus": "test",
                    "acl": ["education"],
                    "expected_file_count": 2,
                    "tree_sha256": tree_hash or _tree_hash(self.sources, self.root),
                }
            ],
        }
        self.manifest.write_text(json.dumps(payload), encoding="utf-8")

    def close(self) -> None:
        self.temporary.cleanup()


class KnowledgeSyncTests(unittest.TestCase):
    def setUp(self) -> None:
        self.repository = TemporaryKnowledgeRepository()
        self.service = VersionedKnowledgeService(repository_root=self.repository.root)

    def tearDown(self) -> None:
        self.repository.close()

    def test_repository_manifest_admits_books_masters_and_knowledge_graph(self):
        active = get_knowledge_service().active_snapshot

        self.assertEqual(active.manifest_id, "KNW-SRC-002")
        self.assertEqual(active.source_count, 82)
        self.assertGreater(active.record_count, active.source_count)
        self.assertTrue(
            any(path.startswith("books/") for path in active.source_hashes)
        )
        self.assertTrue(
            any("knowledge_base/Knowledge_graph/" in path for path in active.source_hashes)
        )

    def test_live_adapter_exposes_snapshot_identity_and_retrieves(self):
        adapter = VersionedRetrievalAdapter(self.service)
        result = adapter.retrieve(
            RetrievalQuery(
                query_id="query-001",
                tenant_id="tenant-a",
                text="delta price sensitivity",
                allowed_acl=frozenset({"education"}),
                min_score=-1.0,
            )
        )

        self.assertFalse(result.abstained)
        self.assertTrue(result.evidence)
        self.assertEqual(adapter.knowledge_snapshot_version, self.service.active_version)
        self.assertEqual(adapter.knowledge_snapshot_hash, self.service.active_hash)

    def test_unchanged_manifest_produces_no_change_plan(self):
        plan = self.service.inspect_changes()

        self.assertFalse(plan.has_changes)
        self.assertEqual(len(plan.unchanged_sources), 2)
        self.assertEqual(plan.snapshot_version, self.service.active_version)

    def test_changed_source_is_rebuilt_while_unchanged_records_are_reused(self):
        previous = self.service.active_version
        (self.repository.sources / "risk.md").write_text(
            "# Risk\n\nDefined risk and capital limits are independently validated.",
            encoding="utf-8",
        )
        self.repository.write_manifest("1.1.0")

        plan = self.service.inspect_changes()
        self.assertEqual(plan.changed_sources, ("knowledge/risk.md",))
        self.assertEqual(plan.unchanged_sources, ("knowledge/delta.md",))

        token, candidate = self.service.build_candidate(plan)
        validation = self.service.validate_candidate(token)
        promoted = self.service.promote_candidate(token)

        self.assertEqual(validation["validation_status"], "PASS")
        self.assertGreater(candidate.rebuilt_record_count, 0)
        self.assertGreater(candidate.reused_record_count, 0)
        self.assertNotEqual(promoted.version, previous)
        self.assertEqual(self.service.active_version, promoted.version)

    def test_manifest_version_change_builds_metadata_only_candidate(self):
        self.repository.write_manifest("1.0.1")

        plan = self.service.inspect_changes()
        self.assertTrue(plan.has_changes)
        self.assertTrue(plan.metadata_changed)
        self.assertEqual(plan.changed_sources, ())
        self.assertEqual(len(plan.unchanged_sources), 2)

        token, candidate = self.service.build_candidate(plan)
        self.service.validate_candidate(token)
        promoted = self.service.promote_candidate(token)

        self.assertEqual(candidate.rebuilt_record_count, 0)
        self.assertGreater(candidate.reused_record_count, 0)
        self.assertEqual(promoted.manifest_version, "1.0.1")

    def test_promoted_snapshot_is_visible_through_existing_adapter(self):
        adapter = VersionedRetrievalAdapter(self.service)
        previous = adapter.knowledge_snapshot_version
        (self.repository.sources / "risk.md").write_text(
            "# Risk\n\nUpdated approved risk knowledge.",
            encoding="utf-8",
        )
        self.repository.write_manifest("1.2.0")
        plan = self.service.inspect_changes()
        token, _ = self.service.build_candidate(plan)
        self.service.validate_candidate(token)
        self.service.promote_candidate(token)

        self.assertNotEqual(adapter.knowledge_snapshot_version, previous)
        self.assertEqual(adapter.knowledge_snapshot_version, plan.snapshot_version)


if __name__ == "__main__":
    unittest.main()
