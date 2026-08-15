"""Chief-to-Knowledge delegation and join governance tests."""

from __future__ import annotations

import json
from pathlib import Path
import unittest
from typing import Any

from ai_option_runtime.agents.chief_graph import graph


class ChiefKnowledgeGraphGovernanceTests(unittest.TestCase):
    """Exercise the compiled Chief graph through its public state."""

    @staticmethod
    def parent_task(
        suffix: str,
        *,
        query: str = "Explain option delta and price sensitivity.",
        metadata_status: str = "approved",
        manifest_approved: bool = True,
        child_tenant_id: str = "tenant-a",
        child_causation_id: str | None = None,
        child_authority: tuple[str, ...] = ("observe",),
        parent_authority: tuple[str, ...] = ("orchestrate",),
    ) -> dict[str, Any]:
        parent_message_id = f"msg-chief-{suffix}"
        run_id = f"run-chief-{suffix}"
        correlation_id = f"corr-chief-{suffix}"

        child = {
            "request_id": f"req-knw-{suffix}",
            "message_id": f"msg-knw-{suffix}",
            "correlation_id": correlation_id,
            "causation_id": child_causation_id or parent_message_id,
            "delegation_id": f"del-knw-{suffix}",
            "tenant_id": child_tenant_id,
            "run_id": run_id,
            "task_id": f"task-knw-{suffix}",
            "recipient_agent_id": "AGT-KNW-001",
            "operation": "retrieve_knowledge",
            "objective": "Retrieve approved internal knowledge for Chief",
            "authority_context": {
                "context_id": f"auth-knw-{suffix}",
                "tenant_id": child_tenant_id,
                "principal_id": "chief-delegation",
                "agent_id": "AGT-KNW-001",
                "granted": list(child_authority),
                "allowed_tools": [],
                "allowed_resources": [],
            },
            "cancelled": False,
            "payload": {
                "query": query,
                "source_manifest": {
                    "manifest_id": "KNW-SRC-001",
                    "approved": manifest_approved,
                    "tenant_id": child_tenant_id,
                    "allowed_acl": ["education"],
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

        return {
            "request_id": f"req-chief-{suffix}",
            "message_id": parent_message_id,
            "correlation_id": correlation_id,
            "causation_id": "msg-user",
            "delegation_id": f"del-chief-{suffix}",
            "tenant_id": "tenant-a",
            "run_id": run_id,
            "task_id": f"task-chief-{suffix}",
            "recipient_agent_id": "AGT-CHIEF-001",
            "operation": "orchestrate",
            "objective": "Answer through governed Chief-owned retrieval",
            "authority_context": {
                "context_id": f"auth-chief-{suffix}",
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
                        "agent_id": "AGT-KNW-001",
                        "optional": False,
                        "task": child,
                    }
                ],
            },
            "evidence": [],
            "schema_version": "1.0.0",
        }

    def invoke(self, task: dict[str, Any]) -> dict[str, Any]:
        return graph.invoke({"task": task})

    def assert_graph_safety(self, result: dict[str, Any]) -> None:
        self.assertEqual(
            result["mutation_status"],
            "NO_MUTATION_PERFORMED",
        )
        self.assertEqual(
            result["execution_status"],
            "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
        )

    def test_grounded_knowledge_is_joined_by_chief(self):
        result = self.invoke(self.parent_task("grounded-001"))

        self.assertEqual(result["validation_status"], "VALID")
        self.assertEqual(result["status"], "COMPLETE")
        self.assertEqual(result["routing_status"], "CHIEF_OWNED")

        chief_result = result["result"]
        self.assertEqual(chief_result["agent_id"], "AGT-CHIEF-001")
        self.assertEqual(chief_result["status"], "COMPLETE")
        self.assertTrue(chief_result["no_execution"])

        joined = chief_result["data"]["specialist_results"]
        self.assertEqual(chief_result["data"]["join_count"], 1)
        self.assertEqual(joined[0]["agent_id"], "AGT-KNW-001")
        self.assertEqual(joined[0]["status"], "COMPLETE")
        self.assertEqual(
            joined[0]["data"]["knowledge_status"],
            "GROUNDED",
        )
        self.assertTrue(joined[0]["evidence_ids"])
        self.assertTrue(joined[0]["no_execution"])
        self.assertTrue(chief_result["evidence"])
        self.assert_graph_safety(result)

    def test_source_abstention_remains_partial_at_chief_join(self):
        result = self.invoke(
            self.parent_task(
                "abstain-002",
                metadata_status="quarantined",
            )
        )

        self.assertEqual(result["status"], "PARTIAL")
        chief_result = result["result"]
        joined = chief_result["data"]["specialist_results"][0]

        self.assertEqual(joined["status"], "PARTIAL")
        self.assertEqual(
            joined["data"]["knowledge_status"],
            "SOURCE_ABSTENTION",
        )
        self.assertEqual(joined["evidence_ids"], [])
        self.assertEqual(chief_result["evidence"], [])
        self.assertIn(
            "complete result from AGT-KNW-001",
            chief_result["missing"],
        )
        self.assertIn(
            "source above relevance threshold",
            chief_result["missing"],
        )
        self.assert_graph_safety(result)

    def test_unapproved_manifest_error_is_preserved_by_chief(self):
        result = self.invoke(
            self.parent_task(
                "manifest-003",
                manifest_approved=False,
            )
        )

        self.assertEqual(result["status"], "PARTIAL")
        joined = result["result"]["data"]["specialist_results"][0]

        self.assertEqual(joined["status"], "REJECTED")
        self.assertIsNotNone(joined["error"])
        self.assertIn(
            "an approved source manifest is required",
            joined["error"]["message"],
        )
        self.assertEqual(joined["evidence_ids"], [])
        self.assertTrue(joined["no_execution"])
        self.assert_graph_safety(result)

    def test_cross_tenant_child_is_rejected_before_retrieval(self):
        result = self.invoke(
            self.parent_task(
                "tenant-004",
                child_tenant_id="tenant-b",
            )
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "delegated task scope/correlation mismatch",
            result["result"]["error"]["message"],
        )
        self.assertEqual(result["result"]["evidence"], [])
        self.assert_graph_safety(result)

    def test_wrong_child_causation_is_rejected(self):
        result = self.invoke(
            self.parent_task(
                "causation-005",
                child_causation_id="msg-not-the-chief-parent",
            )
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "delegated task recipient or causation mismatch",
            result["result"]["error"]["message"],
        )
        self.assert_graph_safety(result)

    def test_execution_authority_is_rejected_at_chief_boundary(self):
        result = self.invoke(
            self.parent_task(
                "execution-006",
                parent_authority=("orchestrate", "execute"),
            )
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "execution authority cannot be delegated to Phase 6 agents",
            result["result"]["error"]["message"],
        )
        self.assert_graph_safety(result)

    def test_missing_task_is_rejected_by_graph_validation(self):
        result = graph.invoke({})

        self.assertEqual(result["validation_status"], "INVALID")
        self.assertEqual(result["status"], "REJECTED")
        self.assertEqual(result["routing_status"], "NOT_ROUTED")
        self.assertEqual(
            result["result"]["error_type"],
            "INVALID_AGENT_TASK",
        )
        self.assert_graph_safety(result)

    def test_langgraph_config_exposes_chief_and_knowledge_graphs(self):
        repository_root = Path(__file__).resolve().parents[3]
        config = json.loads(
            (repository_root / "langgraph.json").read_text(encoding="utf-8")
        )

        self.assertEqual(
            config["graphs"]["knowledge_agent"],
            "./runtime/src/ai_option_runtime/agents/knowledge_graph.py:graph",
        )
        self.assertEqual(
            config["graphs"]["chief_agent"],
            "./runtime/src/ai_option_runtime/agents/chief_graph.py:graph",
        )


if __name__ == "__main__":
    unittest.main()
