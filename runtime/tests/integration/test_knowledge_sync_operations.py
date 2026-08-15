"""Operational skill, CLI and scheduled knowledge-governance tests."""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

from ai_option_runtime.knowledge_sync_cli import calculate_tree_hashes, validate_repository


REPOSITORY_ROOT = Path(__file__).resolve().parents[3]


class KnowledgeSyncOperationsTests(unittest.TestCase):
    def test_cli_validation_reports_active_snapshot_and_safety(self):
        result = validate_repository(REPOSITORY_ROOT)

        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["manifest_id"], "KNW-SRC-002")
        self.assertEqual(result["source_count"], 82)
        self.assertGreater(result["record_count"], 82)
        self.assertEqual(result["retrieval_smoke_status"], "PASS")
        self.assertEqual(
            result["execution_status"],
            "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
        )
        self.assertEqual(result["source_mutation_status"], "NO_SOURCE_FILES_CHANGED")

    def test_tree_hash_command_matches_every_manifest_group(self):
        result = calculate_tree_hashes(REPOSITORY_ROOT)

        self.assertEqual(result["manifest_id"], "KNW-SRC-002")
        self.assertEqual(len(result["groups"]), 3)
        self.assertTrue(all(item["count_matches"] for item in result["groups"]))
        self.assertTrue(all(item["hash_matches"] for item in result["groups"]))

    def test_module_cli_returns_machine_readable_pass(self):
        completed = subprocess.run(
            [
                sys.executable,
                "-m",
                "ai_option_runtime.knowledge_sync_cli",
                "validate",
                "--repository-root",
                str(REPOSITORY_ROOT),
            ],
            check=False,
            capture_output=True,
            text=True,
        )

        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertEqual(json.loads(completed.stdout)["status"], "PASS")

    def test_operational_skill_preserves_knowledge_agent_read_only_boundary(self):
        skill = (REPOSITORY_ROOT / "agents" / "Knowledge_Agent" / "SKILL.md").read_text(
            encoding="utf-8"
        )

        self.assertIn("name: knowledge-engineering-sync", skill)
        self.assertIn("read-only", skill)
        self.assertIn("LAST_VALID_SNAPSHOT_RETAINED", skill)
        self.assertNotIn("place_order", skill)

    def test_automation_has_event_nightly_and_friday_triggers(self):
        workflow = (
            REPOSITORY_ROOT / ".github" / "workflows" / "knowledge-sync.yml"
        ).read_text(encoding="utf-8")

        self.assertIn('knowledge_base/**', workflow)
        self.assertIn('books/*/masters/**', workflow)
        self.assertIn('cron: "30 20 * * *"', workflow)
        self.assertIn('cron: "30 15 * * 5"', workflow)
        self.assertIn("knowledge_sync_cli validate", workflow)
        self.assertIn("test_chief_knowledge_graph_governance.py", workflow)
        self.assertIn("contents: read", workflow)


if __name__ == "__main__":
    unittest.main()
