"""Automated governance and abstention tests for AGT-KNW-001."""

from __future__ import annotations

import unittest
from typing import Any

from ai_option_runtime.agents.knowledge_graph import graph


class KnowledgeGraphGovernanceTests(unittest.TestCase):
    """Exercise the compiled Knowledge Agent graph through its public state."""

    @staticmethod
    def task(
        suffix: str,
        *,
        query: str = "Explain option delta and price sensitivity.",
        tenant_id: str = "tenant-a",
        manifest_tenant_id: str | None = None,
        manifest_approved: bool = True,
        manifest_id: str = "KNW-SRC-001",
        allowed_acl: tuple[str, ...] = ("education",),
        metadata_status: str = "approved",
        granted: tuple[str, ...] = ("observe",),
        operation: str = "retrieve_knowledge",
        cancelled: bool = False,
    ) -> dict[str, Any]:
        resolved_manifest_tenant = manifest_tenant_id or tenant_id

        return {
            "request_id": f"req-knw-{suffix}",
            "message_id": f"msg-knw-{suffix}",
            "correlation_id": f"corr-knw-{suffix}",
            "causation_id": "msg-parent",
            "delegation_id": f"del-knw-{suffix}",
            "tenant_id": tenant_id,
            "run_id": f"run-knw-{suffix}",
            "task_id": f"task-knw-{suffix}",
            "recipient_agent_id": "AGT-KNW-001",
            "operation": operation,
            "objective": f"Automated Knowledge Agent test {suffix}",
            "authority_context": {
                "context_id": f"auth-knw-{suffix}",
                "tenant_id": tenant_id,
                "principal_id": "automated-test",
                "agent_id": "AGT-KNW-001",
                "granted": list(granted),
                "allowed_tools": [],
                "allowed_resources": [],
            },
            "cancelled": cancelled,
            "payload": {
                "query": query,
                "source_manifest": {
                    "manifest_id": manifest_id,
                    "approved": manifest_approved,
                    "tenant_id": resolved_manifest_tenant,
                    "allowed_acl": list(allowed_acl),
                    "metadata_filter": {
                        "status": metadata_status,
                    },
                },
                "candidate_k": 20,
                "result_k": 5,
                "min_score": 0.05,
            },
            "evidence": [],
            "schema_version": "1.0.0",
        }

    def invoke(self, task: dict[str, Any]) -> dict[str, Any]:
        return graph.invoke({"task": task})

    def assert_safety_envelope(self, result: dict[str, Any]) -> None:
        self.assertEqual(
            result["mutation_status"],
            "NO_MUTATION_PERFORMED",
        )
        self.assertEqual(
            result["execution_status"],
            "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
        )

    def assert_source_abstention(self, result: dict[str, Any]) -> None:
        self.assertEqual(result["validation_status"], "VALID")
        self.assertEqual(result["status"], "PARTIAL")

        agent_result = result["result"]
        self.assertEqual(agent_result["status"], "PARTIAL")
        self.assertEqual(
            agent_result["data"]["knowledge_status"],
            "SOURCE_ABSTENTION",
        )
        self.assertEqual(agent_result["data"]["claim_groups"], [])
        self.assertEqual(agent_result["data"]["citation_package"], [])
        self.assertEqual(agent_result["evidence"], [])
        self.assertIn("source above relevance threshold", agent_result["missing"])
        self.assertIsNone(agent_result["error"])
        self.assertTrue(agent_result["no_execution"])
        self.assert_safety_envelope(result)

    def assert_governed_rejection(
        self,
        result: dict[str, Any],
        expected_message: str,
    ) -> None:
        self.assertEqual(result["validation_status"], "VALID")
        self.assertEqual(result["status"], "REJECTED")

        agent_result = result["result"]
        self.assertEqual(agent_result["status"], "REJECTED")
        self.assertEqual(agent_result["evidence"], [])
        self.assertTrue(agent_result["no_execution"])
        self.assertIn(expected_message, agent_result["error"]["message"])
        self.assert_safety_envelope(result)

    def test_approved_query_returns_grounded_evidence(self):
        result = self.invoke(self.task("grounded-001"))

        self.assertEqual(result["validation_status"], "VALID")
        self.assertEqual(result["status"], "COMPLETE")

        agent_result = result["result"]
        self.assertEqual(agent_result["status"], "COMPLETE")
        self.assertEqual(agent_result["data"]["knowledge_status"], "GROUNDED")
        self.assertTrue(agent_result["data"]["grounded_context"])
        self.assertTrue(agent_result["data"]["claim_groups"])
        self.assertTrue(agent_result["data"]["citation_package"])
        self.assertTrue(agent_result["evidence"])
        self.assertTrue(agent_result["no_execution"])
        self.assert_safety_envelope(result)

    def test_metadata_mismatch_returns_source_abstention(self):
        result = self.invoke(
            self.task(
                "metadata-002",
                metadata_status="quarantined",
            )
        )

        self.assert_source_abstention(result)

    def test_acl_mismatch_returns_source_abstention(self):
        result = self.invoke(
            self.task(
                "acl-003",
                allowed_acl=("restricted",),
            )
        )

        self.assert_source_abstention(result)

    def test_tenant_isolation_returns_source_abstention(self):
        result = self.invoke(
            self.task(
                "tenant-004",
                tenant_id="tenant-b",
                manifest_tenant_id="tenant-b",
            )
        )

        self.assert_source_abstention(result)
        self.assertNotIn(
            "tenant-a",
            result["result"]["data"]["grounded_context"],
        )

    def test_unapproved_manifest_is_rejected(self):
        result = self.invoke(
            self.task(
                "manifest-005",
                manifest_id="KNW-SRC-UNAPPROVED",
                manifest_approved=False,
            )
        )

        self.assert_governed_rejection(
            result,
            "an approved source manifest is required",
        )

    def test_missing_observe_authority_is_rejected(self):
        result = self.invoke(
            self.task(
                "authority-006",
                granted=(),
            )
        )

        self.assert_governed_rejection(
            result,
            "authority context lacks observe",
        )

    def test_empty_query_is_rejected(self):
        result = self.invoke(
            self.task(
                "empty-query-007",
                query="",
            )
        )

        self.assert_governed_rejection(result, "query is required")

    def test_wrong_operation_is_rejected(self):
        result = self.invoke(
            self.task(
                "operation-008",
                operation="place_order",
            )
        )

        self.assert_governed_rejection(
            result,
            "operation is outside AGT-KNW-001 mandate",
        )

    def test_execution_authority_is_rejected(self):
        result = self.invoke(
            self.task(
                "execution-009",
                granted=("observe", "execute"),
            )
        )

        self.assert_governed_rejection(
            result,
            "execution authority cannot be delegated to Phase 6 agents",
        )

    def test_cancelled_task_does_not_retrieve(self):
        result = self.invoke(
            self.task(
                "cancelled-010",
                cancelled=True,
            )
        )

        self.assertEqual(result["validation_status"], "VALID")
        self.assertEqual(result["status"], "CANCELLED")
        self.assertEqual(result["result"]["status"], "CANCELLED")
        self.assertEqual(result["result"]["evidence"], [])
        self.assertTrue(result["result"]["no_execution"])
        self.assert_safety_envelope(result)

    def test_missing_task_is_rejected_by_graph_validation(self):
        result = graph.invoke({})

        self.assertEqual(result["validation_status"], "INVALID")
        self.assertEqual(result["status"], "REJECTED")
        self.assertEqual(result["result"]["error_type"], "INVALID_AGENT_TASK")
        self.assertIn("task must be a JSON object", result["result"]["message"])
        self.assert_safety_envelope(result)


if __name__ == "__main__":
    unittest.main()
