"""Chief-to-Risk delegation and veto-preservation governance tests."""

from __future__ import annotations

import unittest
from typing import Any

from ai_option_runtime.agents.chief_graph import graph


FIXED_NOW = "2026-08-15T08:00:00Z"


class ChiefRiskGraphGovernanceTests(unittest.TestCase):
    """Verify governed Risk delegation, joining, and non-override behavior."""

    @staticmethod
    def risk_evidence() -> dict[str, Any]:
        return {
            "evidence_id": "evidence:chief-risk-fixture",
            "provenance": {
                "source_id": "chief-risk-fixture",
                "location": "fixture://chief/risk/proposal",
                "content_hash": "f" * 64,
                "source_version": "fixture-1",
                "retrieved_at": FIXED_NOW,
                "trust": "deterministic-test-fixture",
            },
            "claim_ids": ["proposal-max-loss"],
            "score": 1.0,
            "fresh": True,
        }

    @classmethod
    def risk_child(
        cls,
        suffix: str,
        *,
        parent_message_id: str,
        run_id: str,
        correlation_id: str,
        max_loss: float = 500.0,
        policy_approved: bool = True,
        tenant_id: str = "tenant-a",
        causation_id: str | None = None,
        child_authority: tuple[str, ...] = ("validate",),
    ) -> dict[str, Any]:
        return {
            "request_id": f"req-rsk-child-{suffix}",
            "message_id": f"msg-rsk-child-{suffix}",
            "correlation_id": correlation_id,
            "causation_id": causation_id or parent_message_id,
            "delegation_id": f"del-rsk-child-{suffix}",
            "tenant_id": tenant_id,
            "run_id": run_id,
            "task_id": f"task-rsk-child-{suffix}",
            "recipient_agent_id": "AGT-RSK-001",
            "operation": "validate_risk",
            "objective": "Validate a proposal against an approved Risk Policy",
            "authority_context": {
                "context_id": f"auth-rsk-child-{suffix}",
                "tenant_id": tenant_id,
                "principal_id": "chief-delegation",
                "agent_id": "AGT-RSK-001",
                "granted": list(child_authority),
                "allowed_tools": [],
                "allowed_resources": [],
            },
            "cancelled": False,
            "payload": {
                "risk_policy": {
                    "approved": policy_approved,
                    "tenant_id": tenant_id,
                    "policy_id": "risk-policy-chief-fixture",
                    "version": "1",
                    "scope": {"instrument_id": "NIFTY50-OPTION"},
                    "limits": {
                        "max_loss": {
                            "max": 1000.0,
                            "severity": "veto",
                            "rule_id": "RSK-MAX-LOSS",
                        }
                    },
                },
                "proposal": {
                    "proposal_id": f"proposal-chief-{suffix}",
                    "proposal_version": "1",
                    "tenant_id": tenant_id,
                    "risk_metrics": {"max_loss": max_loss},
                    "warnings": [],
                },
            },
            "evidence": [cls.risk_evidence()],
            "created_at": FIXED_NOW,
            "schema_version": "1.0.0",
        }

    @classmethod
    def parent_task(
        cls,
        suffix: str,
        *,
        max_loss: float = 500.0,
        policy_approved: bool = True,
        risk_tenant_id: str = "tenant-a",
        child_causation_id: str | None = None,
        child_authority: tuple[str, ...] = ("validate",),
        parent_authority: tuple[str, ...] = ("orchestrate",),
    ) -> dict[str, Any]:
        parent_message_id = f"msg-chief-risk-{suffix}"
        run_id = f"run-chief-risk-{suffix}"
        correlation_id = f"corr-chief-risk-{suffix}"

        child = cls.risk_child(
            suffix,
            parent_message_id=parent_message_id,
            run_id=run_id,
            correlation_id=correlation_id,
            max_loss=max_loss,
            policy_approved=policy_approved,
            tenant_id=risk_tenant_id,
            causation_id=child_causation_id,
            child_authority=child_authority,
        )

        return {
            "request_id": f"req-chief-risk-{suffix}",
            "message_id": parent_message_id,
            "correlation_id": correlation_id,
            "causation_id": "msg-user",
            "delegation_id": f"del-chief-risk-{suffix}",
            "tenant_id": "tenant-a",
            "run_id": run_id,
            "task_id": f"task-chief-risk-{suffix}",
            "recipient_agent_id": "AGT-CHIEF-001",
            "operation": "orchestrate",
            "objective": "Join governed Risk validation without override",
            "authority_context": {
                "context_id": f"auth-chief-risk-{suffix}",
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
                        "agent_id": "AGT-RSK-001",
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

    def test_risk_pass_is_joined_by_chief(self):
        result = self.invoke(self.parent_task("pass-001"))

        self.assertEqual(result["validation_status"], "VALID")
        self.assertEqual(result["status"], "COMPLETE")
        self.assertEqual(result["routing_status"], "CHIEF_OWNED")

        chief = result["result"]
        self.assertEqual(chief["data"]["join_count"], 1)
        joined = chief["data"]["specialist_results"][0]
        self.assertEqual(joined["agent_id"], "AGT-RSK-001")
        self.assertEqual(joined["status"], "COMPLETE")
        self.assertEqual(joined["data"]["risk_decision"], "PASS")
        self.assertEqual(
            joined["data"]["override_status"],
            "NO_OVERRIDE_PERFORMED",
        )
        self.assertEqual(chief["data"]["risk_veto_references"], [])
        self.assertTrue(joined["evidence_ids"])
        self.assertTrue(joined["no_execution"])
        self.assert_safety(result)

    def test_risk_veto_is_preserved_and_never_overridden(self):
        result = self.invoke(
            self.parent_task("veto-002", max_loss=1500.0)
        )

        self.assertEqual(result["status"], "PARTIAL")
        chief = result["result"]
        self.assertEqual(
            chief["data"]["orchestration_status"],
            "RISK_VETOED",
        )
        joined = chief["data"]["specialist_results"][0]
        self.assertEqual(joined["data"]["risk_decision"], "VETO")
        self.assertEqual(
            chief["data"]["risk_override_status"],
            "NO_OVERRIDE_PERFORMED",
        )
        self.assertEqual(
            chief["data"]["risk_veto_references"],
            [joined["result_id"]],
        )
        self.assertIn("Risk clearance", chief["missing"])
        self.assertTrue(joined["no_execution"])
        self.assert_safety(result)

    def test_unapproved_policy_no_decision_qualifies_chief(self):
        result = self.invoke(
            self.parent_task("policy-003", policy_approved=False)
        )

        self.assertEqual(result["status"], "PARTIAL")
        chief = result["result"]
        joined = chief["data"]["specialist_results"][0]
        self.assertEqual(joined["status"], "PARTIAL")
        self.assertEqual(joined["data"]["risk_decision"], "NO_DECISION")
        self.assertIn("complete result from AGT-RSK-001", chief["missing"])
        self.assertIn("approved Risk Policy", chief["missing"])
        self.assert_safety(result)

    def test_cross_tenant_risk_delegation_is_rejected(self):
        result = self.invoke(
            self.parent_task(
                "tenant-004",
                risk_tenant_id="tenant-b",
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
                child_authority=("validate", "execute"),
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
