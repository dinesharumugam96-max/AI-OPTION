"""Chief-to-Trade-Planner delegation and non-execution governance tests."""

from __future__ import annotations

import unittest
from typing import Any

from ai_option_runtime.agents.chief_graph import graph


FIXED_NOW = "2026-08-15T08:00:00Z"


class ChiefTradePlannerGraphGovernanceTests(unittest.TestCase):
    """Verify governed Planner delegation, joins, and Risk abstention."""

    @staticmethod
    def planner_evidence() -> dict[str, Any]:
        return {
            "evidence_id": "evidence:chief-planner-fixture",
            "provenance": {
                "source_id": "chief-planner-fixture",
                "location": "fixture://chief/planner/inputs",
                "content_hash": "2" * 64,
                "source_version": "fixture-1",
                "retrieved_at": FIXED_NOW,
                "trust": "deterministic-test-fixture",
            },
            "claim_ids": ["strategy-result", "risk-result", "contract-selection"],
            "score": 1.0,
            "fresh": True,
        }

    @classmethod
    def planner_child(
        cls,
        suffix: str,
        *,
        parent_message_id: str,
        run_id: str,
        correlation_id: str,
        risk_decision: str = "PASS",
        manifest_approved: bool = True,
        tenant_id: str = "tenant-a",
        causation_id: str | None = None,
        child_authority: tuple[str, ...] = ("plan",),
    ) -> dict[str, Any]:
        return {
            "request_id": f"req-pln-child-{suffix}",
            "message_id": f"msg-pln-child-{suffix}",
            "correlation_id": correlation_id,
            "causation_id": causation_id or parent_message_id,
            "delegation_id": f"del-pln-child-{suffix}",
            "tenant_id": tenant_id,
            "run_id": run_id,
            "task_id": f"task-pln-child-{suffix}",
            "recipient_agent_id": "AGT-PLN-001",
            "operation": "build_trade_plan",
            "objective": "Document a bounded non-executable trade plan",
            "authority_context": {
                "context_id": f"auth-pln-child-{suffix}",
                "tenant_id": tenant_id,
                "principal_id": "chief-delegation",
                "agent_id": "AGT-PLN-001",
                "granted": list(child_authority),
                "allowed_tools": [],
                "allowed_resources": [],
            },
            "cancelled": False,
            "payload": {
                "planning_manifest": {
                    "approved": manifest_approved,
                    "tenant_id": tenant_id,
                    "required_rules": ["entry", "exit", "invalidation"],
                    "human_approval_required": True,
                    "allow_preliminary_review_plan": False,
                },
                "strategy_result": {
                    "result_id": "strategy-result-chief-fixture",
                    "strategy_id": "defined-risk-call-spread",
                    "strategy_status": "ADVISORY_COMPARISON",
                    "eligibility": "ELIGIBLE",
                },
                "risk_result": {
                    "result_id": "risk-result-chief-fixture",
                    "risk_decision": risk_decision,
                    "warnings": [],
                },
                "plan_id": f"plan-chief-{suffix}",
                "selected_contracts": [
                    {
                        "instrument_id": "NIFTY50-OPTION",
                        "contract_id": "NIFTY50-CALL-SPREAD",
                        "side": "BUY",
                        "quantity": 1,
                        "ratio": 1,
                        "multiplier": 25,
                        "limit_price": 120.0,
                    }
                ],
                "rules": {
                    "entry": "Limit price 120 or better",
                    "exit": "Defined target or time exit",
                    "invalidation": "Bullish thesis no longer holds",
                },
                "capital_required": 3000.0,
                "margin_required": 3000.0,
                "greeks_impact": {"delta": 5.0, "theta": -2.0},
                "projected_concentration": 0.1,
                "order_intent": {
                    "order_type": "LIMIT",
                    "time_in_force": "DAY",
                },
            },
            "evidence": [cls.planner_evidence()],
            "created_at": FIXED_NOW,
            "schema_version": "1.0.0",
        }

    @classmethod
    def parent_task(
        cls,
        suffix: str,
        *,
        risk_decision: str = "PASS",
        manifest_approved: bool = True,
        planner_tenant_id: str = "tenant-a",
        child_causation_id: str | None = None,
        child_authority: tuple[str, ...] = ("plan",),
        parent_authority: tuple[str, ...] = ("orchestrate",),
    ) -> dict[str, Any]:
        parent_message_id = f"msg-chief-planner-{suffix}"
        run_id = f"run-chief-planner-{suffix}"
        correlation_id = f"corr-chief-planner-{suffix}"

        child = cls.planner_child(
            suffix,
            parent_message_id=parent_message_id,
            run_id=run_id,
            correlation_id=correlation_id,
            risk_decision=risk_decision,
            manifest_approved=manifest_approved,
            tenant_id=planner_tenant_id,
            causation_id=child_causation_id,
            child_authority=child_authority,
        )

        return {
            "request_id": f"req-chief-planner-{suffix}",
            "message_id": parent_message_id,
            "correlation_id": correlation_id,
            "causation_id": "msg-user",
            "delegation_id": f"del-chief-planner-{suffix}",
            "tenant_id": "tenant-a",
            "run_id": run_id,
            "task_id": f"task-chief-planner-{suffix}",
            "recipient_agent_id": "AGT-CHIEF-001",
            "operation": "orchestrate",
            "objective": "Join governed non-executable plan documentation",
            "authority_context": {
                "context_id": f"auth-chief-planner-{suffix}",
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
                        "agent_id": "AGT-PLN-001",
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

    def test_non_executable_plan_is_joined_by_chief(self):
        result = self.invoke(self.parent_task("complete-001"))

        self.assertEqual(result["validation_status"], "VALID")
        self.assertEqual(result["status"], "COMPLETE")
        self.assertEqual(result["routing_status"], "CHIEF_OWNED")

        chief = result["result"]
        self.assertEqual(chief["data"]["join_count"], 1)
        joined = chief["data"]["specialist_results"][0]
        self.assertEqual(joined["agent_id"], "AGT-PLN-001")
        self.assertEqual(joined["status"], "COMPLETE")
        self.assertEqual(joined["data"]["plan_status"], "COMPLETE")
        self.assertEqual(
            joined["data"]["order_intent"]["transmission_status"],
            "NOT_TRANSMITTED",
        )
        self.assertFalse(joined["data"]["order_intent"]["executable"])
        self.assertIsNone(joined["data"]["broker_route"])
        self.assertEqual(joined["data"]["execution_status"], "NOT_EXECUTABLE")
        self.assertTrue(joined["evidence_ids"])
        self.assertTrue(joined["no_execution"])
        self.assertEqual(
            chief["data"]["user_facing_synthesis"]["execution_statement"],
            "No trade or portfolio action was executed.",
        )
        self.assert_safety(result)

    def test_risk_veto_forces_planner_and_chief_abstention(self):
        result = self.invoke(
            self.parent_task("veto-002", risk_decision="VETO")
        )

        self.assertEqual(result["status"], "PARTIAL")
        chief = result["result"]
        self.assertEqual(
            chief["data"]["orchestration_status"],
            "RISK_VETOED",
        )
        joined = chief["data"]["specialist_results"][0]
        self.assertEqual(joined["status"], "PARTIAL")
        self.assertEqual(
            joined["data"]["plan_status"],
            "RISK_VETOED_ABSTENTION",
        )
        self.assertEqual(joined["data"]["legs"], [])
        self.assertEqual(
            chief["data"]["risk_override_status"],
            "NO_OVERRIDE_PERFORMED",
        )
        self.assertIn("Risk clearance", chief["missing"])
        self.assertTrue(joined["no_execution"])
        self.assert_safety(result)

    def test_unapproved_manifest_abstention_qualifies_chief(self):
        result = self.invoke(
            self.parent_task("manifest-003", manifest_approved=False)
        )

        self.assertEqual(result["status"], "PARTIAL")
        chief = result["result"]
        joined = chief["data"]["specialist_results"][0]
        self.assertEqual(joined["status"], "PARTIAL")
        self.assertEqual(joined["data"]["plan_status"], "PLANNING_ABSTENTION")
        self.assertIn("complete result from AGT-PLN-001", chief["missing"])
        self.assertIn("approved Planning Manifest", chief["missing"])
        self.assert_safety(result)

    def test_cross_tenant_planner_delegation_is_rejected(self):
        result = self.invoke(
            self.parent_task(
                "tenant-004",
                planner_tenant_id="tenant-b",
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
                child_authority=("plan", "execute"),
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
