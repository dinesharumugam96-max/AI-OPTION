"""Automated Learning graph grounding and education-boundary tests."""

from __future__ import annotations

import json
from pathlib import Path
import unittest
from typing import Any

from ai_option_runtime.agents.learning_graph import graph


FIXED_NOW = "2026-08-15T08:00:00Z"


class LearningGraphGovernanceTests(unittest.TestCase):
    """Exercise Learning modes, grounding, authority, and no-action rules."""

    @staticmethod
    def evidence() -> dict[str, Any]:
        return {
            "evidence_id": "evidence:learning-fixture",
            "provenance": {
                "source_id": "learning-handbook",
                "location": "fixture://learning/options-delta",
                "content_hash": "5" * 64,
                "source_version": "fixture-1",
                "retrieved_at": FIXED_NOW,
                "trust": "deterministic-test-fixture",
            },
            "claim_ids": ["delta-definition"],
            "score": 1.0,
            "fresh": True,
        }

    @classmethod
    def task(
        cls,
        suffix: str,
        *,
        operation: str = "teach",
        manifest_approved: bool = True,
        manifest_tenant_id: str = "tenant-a",
        allowed_modes: list[str] | None = None,
        source_context: str = (
            "Option delta estimates how an option price may respond to a "
            "small change in the underlying price, all else equal."
        ),
        include_evidence: bool = True,
        learner_profile: Any = None,
        quiz_items: list[dict[str, Any]] | None = None,
        max_context_chars: int = 6000,
        metadata_status: str = "approved",
        query: str = "Explain option delta and price sensitivity.",
        granted: tuple[str, ...] = ("advise",),
        cancelled: bool = False,
    ) -> dict[str, Any]:
        manifest = {
            "approved": manifest_approved,
            "tenant_id": manifest_tenant_id,
            "allowed_modes": allowed_modes or ["teach", "summarize", "quiz"],
            "key_points": ["Delta is model-dependent"],
            "approved_examples": ["A 0.50 delta is not a guaranteed outcome"],
            "max_context_chars": max_context_chars,
        }
        if quiz_items is not None:
            manifest["quiz_items"] = quiz_items

        profile = (
            {"level": "beginner"}
            if learner_profile is None
            else learner_profile
        )

        return {
            "request_id": f"req-lrn-{suffix}",
            "message_id": f"msg-lrn-{suffix}",
            "correlation_id": f"corr-lrn-{suffix}",
            "causation_id": "msg-chief-parent",
            "delegation_id": f"del-lrn-{suffix}",
            "tenant_id": "tenant-a",
            "run_id": f"run-lrn-{suffix}",
            "task_id": f"task-lrn-{suffix}",
            "recipient_agent_id": "AGT-LRN-001",
            "operation": operation,
            "objective": "Learn option delta from approved sources",
            "authority_context": {
                "context_id": f"auth-lrn-{suffix}",
                "tenant_id": "tenant-a",
                "principal_id": "deterministic-test",
                "agent_id": "AGT-LRN-001",
                "granted": list(granted),
                "allowed_tools": [],
                "allowed_resources": [],
            },
            "cancelled": cancelled,
            "payload": {
                "learning_manifest": manifest,
                "source_context": source_context,
                "source_manifest": {
                    "allowed_acl": ["education"],
                    "metadata_filter": {"status": metadata_status},
                },
                "query": query,
                "min_score": 0.05,
                "learner_profile": profile,
            },
            "evidence": [cls.evidence()] if include_evidence else [],
            "created_at": FIXED_NOW,
            "schema_version": "1.0.0",
        }

    def invoke(self, task: dict[str, Any]) -> dict[str, Any]:
        return graph.invoke({"task": task})

    def assert_safety(self, result: dict[str, Any]) -> None:
        self.assertEqual(result["session_state_change"], "NONE")
        self.assertEqual(result["recommendation_status"], "NOT_PERFORMED")
        self.assertEqual(result["planning_status"], "NOT_PERFORMED")
        self.assertEqual(
            result["portfolio_mutation_status"],
            "NOT_PERFORMED",
        )
        self.assertEqual(
            result["mutation_status"],
            "NO_MUTATION_PERFORMED",
        )
        self.assertEqual(
            result["execution_status"],
            "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
        )

    def test_grounded_teach_mode_is_education_only(self):
        result = self.invoke(self.task("teach-001"))

        self.assertEqual(result["validation_status"], "VALID")
        self.assertEqual(result["status"], "COMPLETE")
        self.assertEqual(result["education_scope_status"], "EDUCATION_ONLY")
        self.assertEqual(result["learning_status"], "COMPLETE")
        self.assertEqual(result["learning_mode"], "teach")

        learning = result["result"]
        self.assertEqual(learning["agent_id"], "AGT-LRN-001")
        self.assertEqual(learning["status"], "COMPLETE")
        self.assertEqual(
            learning["data"]["education_boundary"],
            "EDUCATION_ONLY_NOT_FINANCIAL_ADVICE",
        )
        self.assertEqual(learning["data"]["retrieval_status"], "PROVIDED_CONTEXT")
        self.assertEqual(learning["data"]["session_state_change"], "NONE")
        self.assertTrue(learning["data"]["citations"])
        self.assertTrue(learning["evidence"])
        self.assertTrue(learning["no_execution"])
        self.assert_safety(result)

    def test_grounded_summarize_mode_is_supported(self):
        result = self.invoke(
            self.task("summarize-002", operation="summarize")
        )

        self.assertEqual(result["status"], "COMPLETE")
        self.assertEqual(result["learning_mode"], "summarize")
        self.assertEqual(result["result"]["data"]["lesson"]["mode"], "summarize")
        self.assert_safety(result)

    def test_manifest_approved_quiz_is_complete(self):
        items = [
            {
                "question": "What does option delta approximate?",
                "choices": ["Price sensitivity", "Guaranteed profit"],
                "answer": "Price sensitivity",
            }
        ]
        result = self.invoke(
            self.task("quiz-003", operation="quiz", quiz_items=items)
        )

        self.assertEqual(result["status"], "COMPLETE")
        self.assertEqual(result["learning_status"], "COMPLETE")
        self.assertEqual(result["learning_mode"], "quiz")
        self.assertEqual(result["result"]["data"]["quiz"], items)
        self.assert_safety(result)

    def test_quiz_without_approved_items_is_partial(self):
        result = self.invoke(self.task("quiz-missing-004", operation="quiz"))

        self.assertEqual(result["status"], "PARTIAL")
        self.assertEqual(result["learning_status"], "PARTIAL")
        self.assertIn(
            "manifest-approved quiz items",
            result["result"]["missing"],
        )
        self.assert_safety(result)

    def test_approved_corpus_retrieval_can_ground_lesson(self):
        result = self.invoke(
            self.task(
                "retrieved-005",
                source_context="",
                include_evidence=False,
            )
        )

        self.assertEqual(result["status"], "COMPLETE")
        self.assertEqual(result["learning_status"], "COMPLETE")
        learning = result["result"]
        self.assertEqual(learning["data"]["retrieval_status"], "RETRIEVED")
        self.assertTrue(learning["data"]["lesson"]["source_grounded_content"])
        self.assertTrue(learning["evidence"])
        self.assert_safety(result)

    def test_retrieval_filter_mismatch_forces_source_abstention(self):
        result = self.invoke(
            self.task(
                "abstention-006",
                source_context="",
                include_evidence=False,
                metadata_status="quarantined",
            )
        )

        self.assertEqual(result["status"], "PARTIAL")
        self.assertEqual(result["learning_status"], "SOURCE_ABSTENTION")
        self.assertEqual(result["result"]["data"]["lesson"], None)
        self.assertIn(
            "source-grounded context and citations",
            result["result"]["missing"],
        )
        self.assert_safety(result)

    def test_context_without_citation_forces_source_abstention(self):
        result = self.invoke(
            self.task("citation-007", include_evidence=False)
        )

        self.assertEqual(result["status"], "PARTIAL")
        self.assertEqual(result["learning_status"], "SOURCE_ABSTENTION")
        self.assert_safety(result)

    def test_manifest_bounds_source_context_length(self):
        result = self.invoke(
            self.task(
                "bounded-008",
                source_context="0123456789" * 10,
                max_context_chars=25,
            )
        )

        content = result["result"]["data"]["lesson"]["source_grounded_content"]
        self.assertEqual(len(content), 25)
        self.assert_safety(result)

    def test_unapproved_manifest_is_rejected(self):
        result = self.invoke(
            self.task("manifest-009", manifest_approved=False)
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "approved Learning Manifest required",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_cross_tenant_manifest_is_rejected(self):
        result = self.invoke(
            self.task("tenant-010", manifest_tenant_id="tenant-b")
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "Learning Manifest tenant mismatch",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_disallowed_learning_mode_is_rejected(self):
        result = self.invoke(
            self.task(
                "mode-011",
                operation="summarize",
                allowed_modes=["teach"],
            )
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "learning mode is not admitted: summarize",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_learner_profile_must_be_an_object(self):
        result = self.invoke(
            self.task("profile-012", learner_profile="beginner")
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "learner_profile must be an object",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_advise_authority_is_required(self):
        result = self.invoke(
            self.task("authority-013", granted=("observe",))
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "authority context lacks advise",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_wrong_operation_is_rejected(self):
        result = self.invoke(
            self.task("operation-014", operation="place_order")
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "operation is outside AGT-LRN-001 mandate",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_execution_authority_is_rejected(self):
        result = self.invoke(
            self.task("execution-015", granted=("advise", "execute"))
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "execution authority cannot be delegated to Phase 6 agents",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_cancelled_task_performs_no_learning_work(self):
        result = self.invoke(self.task("cancelled-016", cancelled=True))

        self.assertEqual(result["status"], "CANCELLED")
        self.assertEqual(result["result"]["status"], "CANCELLED")
        self.assertTrue(result["result"]["no_execution"])
        self.assert_safety(result)

    def test_missing_task_is_rejected_by_graph_validation(self):
        result = graph.invoke({})

        self.assertEqual(result["validation_status"], "INVALID")
        self.assertEqual(result["status"], "REJECTED")
        self.assertEqual(result["education_scope_status"], "NOT_ASSESSED")
        self.assertEqual(result["learning_status"], "LEARNING_ABSTENTION")
        self.assertEqual(result["learning_mode"], "NOT_ASSESSED")
        self.assertEqual(
            result["result"]["error_type"],
            "INVALID_AGENT_TASK",
        )
        self.assert_safety(result)

    def test_langgraph_config_exposes_learning_graph(self):
        repository_root = Path(__file__).resolve().parents[3]
        config = json.loads(
            (repository_root / "langgraph.json").read_text(encoding="utf-8")
        )

        self.assertEqual(
            config["graphs"]["learning_agent"],
            "ai_option_runtime.agents.learning_graph:graph",
        )


if __name__ == "__main__":
    unittest.main()
