"""Chief-to-Research delegation and provider-admission governance tests."""

from __future__ import annotations

import unittest
from typing import Any

from ai_option_runtime.agents.chief_graph import graph


FIXED_NOW = "2026-08-15T08:00:00Z"


class ChiefResearchGraphGovernanceTests(unittest.TestCase):
    """Verify governed Research delegation and fail-closed provider handling."""

    @classmethod
    def research_child(
        cls,
        suffix: str,
        *,
        parent_message_id: str,
        run_id: str,
        correlation_id: str,
        query: str = "options market",
        manifest_approved: bool = True,
        tenant_id: str = "tenant-a",
        causation_id: str | None = None,
        child_authority: tuple[str, ...] = ("observe",),
    ) -> dict[str, Any]:
        return {
            "request_id": f"req-res-child-{suffix}",
            "message_id": f"msg-res-child-{suffix}",
            "correlation_id": correlation_id,
            "causation_id": causation_id or parent_message_id,
            "delegation_id": f"del-res-child-{suffix}",
            "tenant_id": tenant_id,
            "run_id": run_id,
            "task_id": f"task-res-child-{suffix}",
            "recipient_agent_id": "AGT-RES-001",
            "operation": "research_external",
            "objective": "Research external options market information",
            "authority_context": {
                "context_id": f"auth-res-child-{suffix}",
                "tenant_id": tenant_id,
                "principal_id": "chief-delegation",
                "agent_id": "AGT-RES-001",
                "granted": list(child_authority),
                "allowed_tools": [],
                "allowed_resources": [],
            },
            "cancelled": False,
            "payload": {
                "query": query,
                "source_manifest": {
                    "approved": manifest_approved,
                    "tenant_id": tenant_id,
                    "manifest_id": "research-chief-fixture",
                    "allowed_sources": ["exchange"],
                    "allowed_domains": ["example.test"],
                },
                "limit": 5,
            },
            "evidence": [],
            "created_at": FIXED_NOW,
            "schema_version": "1.0.0",
        }

    @classmethod
    def parent_task(
        cls,
        suffix: str,
        *,
        query: str = "options market",
        manifest_approved: bool = True,
        research_tenant_id: str = "tenant-a",
        child_causation_id: str | None = None,
        child_authority: tuple[str, ...] = ("observe",),
        parent_authority: tuple[str, ...] = ("orchestrate",),
    ) -> dict[str, Any]:
        parent_message_id = f"msg-chief-research-{suffix}"
        run_id = f"run-chief-research-{suffix}"
        correlation_id = f"corr-chief-research-{suffix}"

        child = cls.research_child(
            suffix,
            parent_message_id=parent_message_id,
            run_id=run_id,
            correlation_id=correlation_id,
            query=query,
            manifest_approved=manifest_approved,
            tenant_id=research_tenant_id,
            causation_id=child_causation_id,
            child_authority=child_authority,
        )

        return {
            "request_id": f"req-chief-research-{suffix}",
            "message_id": parent_message_id,
            "correlation_id": correlation_id,
            "causation_id": "msg-user",
            "delegation_id": f"del-chief-research-{suffix}",
            "tenant_id": "tenant-a",
            "run_id": run_id,
            "task_id": f"task-chief-research-{suffix}",
            "recipient_agent_id": "AGT-CHIEF-001",
            "operation": "orchestrate",
            "objective": "Join governed external research",
            "authority_context": {
                "context_id": f"auth-chief-research-{suffix}",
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
                        "agent_id": "AGT-RES-001",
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

    def test_missing_injected_provider_forces_chief_qualified_abstention(self):
        result = self.invoke(self.parent_task("provider-001"))

        self.assertEqual(result["validation_status"], "VALID")
        self.assertEqual(result["status"], "PARTIAL")
        self.assertEqual(result["routing_status"], "CHIEF_OWNED")

        chief = result["result"]
        self.assertEqual(chief["data"]["join_count"], 1)
        joined = chief["data"]["specialist_results"][0]
        self.assertEqual(joined["agent_id"], "AGT-RES-001")
        self.assertEqual(joined["status"], "PARTIAL")
        self.assertEqual(joined["data"]["research_status"], "RESEARCH_ABSTENTION")
        self.assertEqual(joined["data"]["records"], [])
        self.assertIn(
            "authorized external research provider",
            joined["missing"],
        )
        self.assertIn("complete result from AGT-RES-001", chief["missing"])
        self.assertTrue(joined["no_execution"])
        self.assertEqual(
            chief["data"]["user_facing_synthesis"]["execution_statement"],
            "No trade or portfolio action was executed.",
        )
        self.assert_safety(result)

    def test_unapproved_manifest_rejection_is_preserved(self):
        result = self.invoke(
            self.parent_task("manifest-002", manifest_approved=False)
        )

        self.assertEqual(result["status"], "PARTIAL")
        joined = result["result"]["data"]["specialist_results"][0]
        self.assertEqual(joined["status"], "REJECTED")
        self.assertIn(
            "approved external-research Source Manifest required",
            joined["error"]["message"],
        )
        self.assertTrue(joined["no_execution"])
        self.assert_safety(result)

    def test_empty_query_rejection_is_preserved(self):
        result = self.invoke(self.parent_task("query-003", query=""))

        self.assertEqual(result["status"], "PARTIAL")
        joined = result["result"]["data"]["specialist_results"][0]
        self.assertEqual(joined["status"], "REJECTED")
        self.assertIn("research query is required", joined["error"]["message"])
        self.assert_safety(result)

    def test_cross_tenant_research_delegation_is_rejected(self):
        result = self.invoke(
            self.parent_task("tenant-004", research_tenant_id="tenant-b")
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
                "causation-005",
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
                "child-execution-006",
                child_authority=("observe", "execute"),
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
                "parent-execution-007",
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
