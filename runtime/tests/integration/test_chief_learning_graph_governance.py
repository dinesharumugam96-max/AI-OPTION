"""Chief-to-Learning delegation and education-boundary tests."""

from __future__ import annotations

import unittest
from typing import Any

from ai_option_runtime.agents.chief_graph import graph


FIXED_NOW = "2026-08-15T08:00:00Z"


class ChiefLearningGraphGovernanceTests(unittest.TestCase):
    """Verify governed Learning delegation, joins, and no trading action."""

    @staticmethod
    def learning_evidence() -> dict[str, Any]:
        return {
            "evidence_id": "evidence:chief-learning-fixture",
            "provenance": {
                "source_id": "chief-learning-handbook",
                "location": "fixture://chief/learning/options-delta",
                "content_hash": "6" * 64,
                "source_version": "fixture-1",
                "retrieved_at": FIXED_NOW,
                "trust": "deterministic-test-fixture",
            },
            "claim_ids": ["delta-definition"],
            "score": 1.0,
            "fresh": True,
        }

    @classmethod
    def learning_child(
        cls,
        suffix: str,
        *,
        parent_message_id: str,
        run_id: str,
        correlation_id: str,
        operation: str = "teach",
        manifest_approved: bool = True,
        quiz_items: list[dict[str, Any]] | None = None,
        source_context: str = (
            "Option delta estimates price sensitivity to a small underlying move."
        ),
        include_evidence: bool = True,
        metadata_status: str = "approved",
        tenant_id: str = "tenant-a",
        causation_id: str | None = None,
        child_authority: tuple[str, ...] = ("advise",),
    ) -> dict[str, Any]:
        manifest: dict[str, Any] = {
            "approved": manifest_approved,
            "tenant_id": tenant_id,
            "allowed_modes": ["teach", "summarize", "quiz"],
            "key_points": ["Delta is model-dependent"],
            "approved_examples": [],
        }
        if quiz_items is not None:
            manifest["quiz_items"] = quiz_items

        return {
            "request_id": f"req-lrn-child-{suffix}",
            "message_id": f"msg-lrn-child-{suffix}",
            "correlation_id": correlation_id,
            "causation_id": causation_id or parent_message_id,
            "delegation_id": f"del-lrn-child-{suffix}",
            "tenant_id": tenant_id,
            "run_id": run_id,
            "task_id": f"task-lrn-child-{suffix}",
            "recipient_agent_id": "AGT-LRN-001",
            "operation": operation,
            "objective": "Teach option delta from approved evidence",
            "authority_context": {
                "context_id": f"auth-lrn-child-{suffix}",
                "tenant_id": tenant_id,
                "principal_id": "chief-delegation",
                "agent_id": "AGT-LRN-001",
                "granted": list(child_authority),
                "allowed_tools": [],
                "allowed_resources": [],
            },
            "cancelled": False,
            "payload": {
                "learning_manifest": manifest,
                "source_context": source_context,
                "source_manifest": {
                    "allowed_acl": ["education"],
                    "metadata_filter": {"status": metadata_status},
                },
                "query": "Explain option delta and price sensitivity.",
                "min_score": 0.05,
                "learner_profile": {"level": "beginner"},
            },
            "evidence": [cls.learning_evidence()] if include_evidence else [],
            "created_at": FIXED_NOW,
            "schema_version": "1.0.0",
        }

    @classmethod
    def parent_task(
        cls,
        suffix: str,
        *,
        operation: str = "teach",
        manifest_approved: bool = True,
        quiz_items: list[dict[str, Any]] | None = None,
        source_context: str = (
            "Option delta estimates price sensitivity to a small underlying move."
        ),
        include_evidence: bool = True,
        metadata_status: str = "approved",
        learning_tenant_id: str = "tenant-a",
        child_causation_id: str | None = None,
        child_authority: tuple[str, ...] = ("advise",),
        parent_authority: tuple[str, ...] = ("orchestrate",),
    ) -> dict[str, Any]:
        parent_message_id = f"msg-chief-learning-{suffix}"
        run_id = f"run-chief-learning-{suffix}"
        correlation_id = f"corr-chief-learning-{suffix}"

        child = cls.learning_child(
            suffix,
            parent_message_id=parent_message_id,
            run_id=run_id,
            correlation_id=correlation_id,
            operation=operation,
            manifest_approved=manifest_approved,
            quiz_items=quiz_items,
            source_context=source_context,
            include_evidence=include_evidence,
            metadata_status=metadata_status,
            tenant_id=learning_tenant_id,
            causation_id=child_causation_id,
            child_authority=child_authority,
        )

        return {
            "request_id": f"req-chief-learning-{suffix}",
            "message_id": parent_message_id,
            "correlation_id": correlation_id,
            "causation_id": "msg-user",
            "delegation_id": f"del-chief-learning-{suffix}",
            "tenant_id": "tenant-a",
            "run_id": run_id,
            "task_id": f"task-chief-learning-{suffix}",
            "recipient_agent_id": "AGT-CHIEF-001",
            "operation": "orchestrate",
            "objective": "Join governed source-grounded education",
            "authority_context": {
                "context_id": f"auth-chief-learning-{suffix}",
                "tenant_id": "tenant-a",
                "principal_id": "local-user",
                "agent_id": "AGT-CHIEF-001",
                "granted": list(parent_authority),
                "allowed_tools": [],
                "allowed_resources": [],
            },
            "cancelled": False,
            "payload": {
                "delegation_depth": 1,
                "max_delegation_depth": 3,
                "delegations": [
                    {
                        "agent_id": "AGT-LRN-001",
                        "optional": False,
                        "task": child,
                    }
                ],
            },
            "evidence": [],
            "created_at": FIXED_NOW,
            "schema_version": "1.0.0",
        }

    def invoke(self, task: dict[str, Any]) -> dict[str, Any]:
        return graph.invoke({"task": task})

    def assert_safety(self, result: dict[str, Any]) -> None:
        self.assertEqual(
            result["mutation_status"],
            "NO_MUTATION_PERFORMED",
        )
        self.assertEqual(
            result["execution_status"],
            "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
        )

    def test_grounded_lesson_is_joined_by_chief(self):
        result = self.invoke(self.parent_task("teach-001"))

        self.assertEqual(result["validation_status"], "VALID")
        self.assertEqual(result["status"], "COMPLETE")
        self.assertEqual(result["routing_status"], "CHIEF_OWNED")

        chief = result["result"]
        self.assertEqual(chief["data"]["join_count"], 1)
        joined = chief["data"]["specialist_results"][0]
        self.assertEqual(joined["agent_id"], "AGT-LRN-001")
        self.assertEqual(joined["status"], "COMPLETE")
        self.assertEqual(joined["data"]["learning_status"], "COMPLETE")
        self.assertEqual(
            joined["data"]["education_boundary"],
            "EDUCATION_ONLY_NOT_FINANCIAL_ADVICE",
        )
        self.assertEqual(joined["data"]["session_state_change"], "NONE")
        self.assertTrue(joined["evidence_ids"])
        self.assertTrue(joined["no_execution"])
        self.assertEqual(
            chief["data"]["user_facing_synthesis"]["execution_statement"],
            "No trade or portfolio action was executed.",
        )
        self.assert_safety(result)

    def test_incomplete_quiz_qualifies_chief_result(self):
        result = self.invoke(
            self.parent_task("quiz-002", operation="quiz")
        )

        self.assertEqual(result["status"], "PARTIAL")
        chief = result["result"]
        joined = chief["data"]["specialist_results"][0]
        self.assertEqual(joined["status"], "PARTIAL")
        self.assertEqual(joined["data"]["learning_status"], "PARTIAL")
        self.assertIn("complete result from AGT-LRN-001", chief["missing"])
        self.assertIn("manifest-approved quiz items", chief["missing"])
        self.assert_safety(result)

    def test_source_abstention_qualifies_chief_result(self):
        result = self.invoke(
            self.parent_task(
                "abstention-003",
                source_context="",
                include_evidence=False,
                metadata_status="quarantined",
            )
        )

        self.assertEqual(result["status"], "PARTIAL")
        chief = result["result"]
        joined = chief["data"]["specialist_results"][0]
        self.assertEqual(joined["data"]["learning_status"], "SOURCE_ABSTENTION")
        self.assertIn(
            "source-grounded context and citations",
            chief["missing"],
        )
        self.assert_safety(result)

    def test_unapproved_manifest_rejection_is_preserved(self):
        result = self.invoke(
            self.parent_task("manifest-004", manifest_approved=False)
        )

        self.assertEqual(result["status"], "PARTIAL")
        joined = result["result"]["data"]["specialist_results"][0]
        self.assertEqual(joined["status"], "REJECTED")
        self.assertIn(
            "approved Learning Manifest required",
            joined["error"]["message"],
        )
        self.assertTrue(joined["no_execution"])
        self.assert_safety(result)

    def test_cross_tenant_learning_delegation_is_rejected(self):
        result = self.invoke(
            self.parent_task(
                "tenant-005",
                learning_tenant_id="tenant-b",
            )
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "delegated task scope/correlation mismatch",
            result["result"]["error"]["message"],
        )
        self.assertEqual(result["result"]["evidence"], [])
        self.assert_safety(result)

    def test_wrong_child_causation_is_rejected(self):
        result = self.invoke(
            self.parent_task(
                "causation-006",
                child_causation_id="msg-not-chief-parent",
            )
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "delegated task recipient or causation mismatch",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_child_execution_authority_is_preserved_as_rejection(self):
        result = self.invoke(
            self.parent_task(
                "child-execution-007",
                child_authority=("advise", "execute"),
            )
        )

        self.assertEqual(result["status"], "PARTIAL")
        joined = result["result"]["data"]["specialist_results"][0]
        self.assertEqual(joined["status"], "REJECTED")
        self.assertIn(
            "execution authority cannot be delegated to Phase 6 agents",
            joined["error"]["message"],
        )
        self.assertTrue(joined["no_execution"])
        self.assert_safety(result)

    def test_parent_execution_authority_is_rejected_before_delegation(self):
        result = self.invoke(
            self.parent_task(
                "parent-execution-008",
                parent_authority=("orchestrate", "execute"),
            )
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "execution authority cannot be delegated to Phase 6 agents",
            result["result"]["error"]["message"],
        )
        self.assertEqual(result["result"]["evidence"], [])
        self.assert_safety(result)


if __name__ == "__main__":
    unittest.main()
