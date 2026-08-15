"""Fail-closed tests for knowledge source admission and promotion."""

from __future__ import annotations

import json
import tempfile
import unittest
from hashlib import sha256
from pathlib import Path
from unittest.mock import patch

from ai_option_runtime import knowledge_sync_graph
from ai_option_runtime.knowledge_sync import KnowledgeSyncError, VersionedKnowledgeService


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

    def write_manifest(self, version: str, *, approved: bool = True) -> None:
        payload = {
            "schema_version": "1.0.0",
            "manifest_id": "KNW-TEST-FAIL-CLOSED",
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
                    "tree_sha256": _tree_hash(self.sources, self.root),
                }
            ],
        }
        self.manifest.write_text(json.dumps(payload), encoding="utf-8")

    def close(self) -> None:
        self.temporary.cleanup()


class KnowledgeSyncFailClosedTests(unittest.TestCase):
    def setUp(self) -> None:
        self.repository = TemporaryKnowledgeRepository()
        self.service = VersionedKnowledgeService(repository_root=self.repository.root)
        self.original_version = self.service.active_version
        self.original_hash = self.service.active_hash

    def tearDown(self) -> None:
        self.repository.close()

    def assert_active_retained(self) -> None:
        self.assertEqual(self.service.active_version, self.original_version)
        self.assertEqual(self.service.active_hash, self.original_hash)

    def test_tampered_source_without_manifest_approval_is_rejected(self):
        (self.repository.sources / "risk.md").write_text(
            "tampered and not approved",
            encoding="utf-8",
        )

        with self.assertRaisesRegex(KnowledgeSyncError, "tree hash mismatch"):
            self.service.inspect_changes()
        self.assert_active_retained()

    def test_changed_content_requires_new_manifest_version(self):
        (self.repository.sources / "risk.md").write_text(
            "approved content but version was not advanced",
            encoding="utf-8",
        )
        self.repository.write_manifest("1.0.0")

        with self.assertRaisesRegex(KnowledgeSyncError, "manifest_version must change"):
            self.service.inspect_changes()
        self.assert_active_retained()

    def test_unapproved_manifest_is_rejected(self):
        self.repository.write_manifest("1.1.0", approved=False)

        with self.assertRaisesRegex(KnowledgeSyncError, "not approved"):
            self.service.inspect_changes()
        self.assert_active_retained()

    def test_candidate_validation_failure_retains_active_snapshot(self):
        (self.repository.sources / "risk.md").write_text("  \n", encoding="utf-8")
        self.repository.write_manifest("1.1.0")
        plan = self.service.inspect_changes()
        token, _ = self.service.build_candidate(plan)

        with self.assertRaisesRegex(KnowledgeSyncError, "produced no unique records"):
            self.service.validate_candidate(token)
        self.service.discard_candidate(token)
        self.assert_active_retained()

    def test_missing_source_fails_count_validation(self):
        (self.repository.sources / "risk.md").unlink()

        with self.assertRaisesRegex(KnowledgeSyncError, "source count mismatch"):
            self.service.inspect_changes()
        self.assert_active_retained()

    def test_graph_rejects_invalid_and_cross_tenant_requests(self):
        invalid = knowledge_sync_graph.graph.invoke({})
        cross_tenant = knowledge_sync_graph.graph.invoke(
            {
                "sync_request": {
                    "operation": "sync_knowledge",
                    "tenant_id": "tenant-b",
                    "requested_by": "test",
                    "approve_promotion": True,
                }
            }
        )

        for result in (invalid, cross_tenant):
            self.assertEqual(result["status"], "FAILED_CLOSED")
            self.assertEqual(result["sync_status"], "FAILED")
            self.assertEqual(
                result["index_mutation_status"],
                "LAST_VALID_SNAPSHOT_RETAINED",
            )
            self.assertEqual(result["source_mutation_status"], "NO_SOURCE_FILES_CHANGED")
            self.assertEqual(
                result["execution_status"],
                "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
            )

    def test_graph_reports_no_changes_without_rebuilding(self):
        with patch.object(knowledge_sync_graph, "service", self.service):
            result = knowledge_sync_graph.graph.invoke(
                {
                    "sync_request": {
                        "operation": "sync_knowledge",
                        "tenant_id": "tenant-a",
                        "requested_by": "knowledge-engineering-test",
                        "approve_promotion": True,
                    }
                }
            )

        self.assertEqual(result["status"], "COMPLETE")
        self.assertEqual(result["sync_status"], "NO_CHANGES")
        self.assertEqual(result["index_mutation_status"], "NO_ACTIVE_INDEX_MUTATION")
        self.assertEqual(result["active_snapshot_version"], self.original_version)

    def test_graph_promotes_valid_candidate_atomically(self):
        (self.repository.sources / "risk.md").write_text(
            "# Risk\n\nA newly approved source revision.",
            encoding="utf-8",
        )
        self.repository.write_manifest("2.0.0")

        with patch.object(knowledge_sync_graph, "service", self.service):
            result = knowledge_sync_graph.graph.invoke(
                {
                    "sync_request": {
                        "operation": "sync_knowledge",
                        "tenant_id": "tenant-a",
                        "requested_by": "knowledge-engineering-test",
                        "reason": "approved source update",
                        "approve_promotion": True,
                    }
                }
            )

        self.assertEqual(result["status"], "COMPLETE")
        self.assertEqual(result["sync_status"], "PROMOTED")
        self.assertEqual(
            result["index_mutation_status"],
            "ACTIVE_INDEX_ATOMICALLY_REPLACED",
        )
        self.assertNotEqual(result["active_snapshot_version"], self.original_version)
        self.assertEqual(result["result"]["rollback_status"], "NOT_REQUIRED")

    def test_graph_withholds_candidate_without_explicit_promotion_approval(self):
        (self.repository.sources / "risk.md").write_text(
            "# Risk\n\nCandidate content awaiting approval.",
            encoding="utf-8",
        )
        self.repository.write_manifest("2.1.0")

        with patch.object(knowledge_sync_graph, "service", self.service):
            result = knowledge_sync_graph.graph.invoke(
                {
                    "sync_request": {
                        "operation": "sync_knowledge",
                        "tenant_id": "tenant-a",
                        "requested_by": "knowledge-engineering-test",
                        "approve_promotion": False,
                    }
                }
            )

        self.assertEqual(result["status"], "FAILED_CLOSED")
        self.assertEqual(result["sync_status"], "FAILED")
        self.assertEqual(result["result"]["failed_stage"], "promote_candidate_snapshot")
        self.assertEqual(
            result["result"]["rollback_status"],
            "LAST_VALID_SNAPSHOT_RETAINED",
        )
        self.assert_active_retained()

    def test_manifest_cannot_escape_repository(self):
        payload = json.loads(self.repository.manifest.read_text(encoding="utf-8"))
        payload["groups"][0]["root"] = "../outside"
        self.repository.manifest.write_text(json.dumps(payload), encoding="utf-8")

        with self.assertRaisesRegex(KnowledgeSyncError, "escapes repository"):
            self.service.inspect_changes()
        self.assert_active_retained()


if __name__ == "__main__":
    unittest.main()
