"""Chief-to-Greeks delegation and non-decision governance tests."""

from __future__ import annotations

import unittest
from typing import Any

from ai_option_runtime.agents.chief_graph import graph


FIXED_NOW = "2026-08-15T08:00:00Z"


class ChiefGreeksGraphGovernanceTests(unittest.TestCase):
    """Verify governed Greeks delegation, joins, and calculation boundaries."""

    @staticmethod
    def greeks_evidence() -> dict[str, Any]:
        return {
            "evidence_id": "evidence:chief-greeks-fixture",
            "provenance": {
                "source_id": "chief-greeks-fixture",
                "location": "fixture://chief/greeks/option-inputs",
                "content_hash": "8" * 64,
                "source_version": "fixture-1",
                "retrieved_at": FIXED_NOW,
                "trust": "deterministic-test-fixture",
            },
            "claim_ids": ["option-input-snapshot"],
            "score": 1.0,
            "fresh": True,
        }

    @staticmethod
    def instrument(*, quantity: Any = 1) -> dict[str, Any]:
        return {
            "instrument_id": "NIFTY50-CALL",
            "contract_id": "contract-nifty50-call",
            "exercise_style": "EUROPEAN",
            "spot": 100.0,
            "strike": 100.0,
            "time_years": 1.0,
            "volatility": 0.2,
            "rate": 0.05,
            "dividend_yield": 0.0,
            "option_type": "call",
            "quantity": quantity,
            "multiplier": 100,
            "position_side": "LONG",
        }

    @classmethod
    def greeks_child(
        cls,
        suffix: str,
        *,
        parent_message_id: str,
        run_id: str,
        correlation_id: str,
        manifest_approved: bool = True,
        allowed_models: list[str] | None = None,
        quantity: Any = 1,
        tenant_id: str = "tenant-a",
        causation_id: str | None = None,
        child_authority: tuple[str, ...] = ("advise",),
    ) -> dict[str, Any]:
        return {
            "request_id": f"req-grk-child-{suffix}",
            "message_id": f"msg-grk-child-{suffix}",
            "correlation_id": correlation_id,
            "causation_id": causation_id or parent_message_id,
            "delegation_id": f"del-grk-child-{suffix}",
            "tenant_id": tenant_id,
            "run_id": run_id,
            "task_id": f"task-grk-child-{suffix}",
            "recipient_agent_id": "AGT-GRK-001",
            "operation": "calculate_greeks",
            "objective": "Calculate model-qualified option sensitivities",
            "authority_context": {
                "context_id": f"auth-grk-child-{suffix}",
                "tenant_id": tenant_id,
                "principal_id": "chief-delegation",
                "agent_id": "AGT-GRK-001",
                "granted": list(child_authority),
                "allowed_tools": [],
                "allowed_resources": [],
            },
            "cancelled": False,
            "payload": {
                "model_manifest": {
                    "approved": manifest_approved,
                    "tenant_id": tenant_id,
                    "manifest_id": "model-chief-greeks-fixture",
                    "allowed_models": allowed_models or ["BSM"],
                    "model_version": "reference-1",
                    "theta_day_count": 365.0,
                },
                "instruments": [cls.instrument(quantity=quantity)],
            },
            "evidence": [cls.greeks_evidence()],
            "created_at": FIXED_NOW,
            "schema_version": "1.0.0",
        }

    @classmethod
    def parent_task(
        cls,
        suffix: str,
        *,
        manifest_approved: bool = True,
        allowed_models: list[str] | None = None,
        quantity: Any = 1,
        greeks_tenant_id: str = "tenant-a",
        child_causation_id: str | None = None,
        child_authority: tuple[str, ...] = ("advise",),
        parent_authority: tuple[str, ...] = ("orchestrate",),
    ) -> dict[str, Any]:
        parent_message_id = f"msg-chief-greeks-{suffix}"
        run_id = f"run-chief-greeks-{suffix}"
        correlation_id = f"corr-chief-greeks-{suffix}"

        child = cls.greeks_child(
            suffix,
            parent_message_id=parent_message_id,
            run_id=run_id,
            correlation_id=correlation_id,
            manifest_approved=manifest_approved,
            allowed_models=allowed_models,
            quantity=quantity,
            tenant_id=greeks_tenant_id,
            causation_id=child_causation_id,
            child_authority=child_authority,
        )

        return {
            "request_id": f"req-chief-greeks-{suffix}",
            "message_id": parent_message_id,
            "correlation_id": correlation_id,
            "causation_id": "msg-user",
            "delegation_id": f"del-chief-greeks-{suffix}",
            "tenant_id": "tenant-a",
            "run_id": run_id,
            "task_id": f"task-chief-greeks-{suffix}",
            "recipient_agent_id": "AGT-CHIEF-001",
            "operation": "orchestrate",
            "objective": "Join governed model-qualified sensitivities",
            "authority_context": {
                "context_id": f"auth-chief-greeks-{suffix}",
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
                        "agent_id": "AGT-GRK-001",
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

    def test_complete_greeks_are_joined_by_chief(self):
        result = self.invoke(self.parent_task("complete-001"))

        self.assertEqual(result["validation_status"], "VALID")
        self.assertEqual(result["status"], "COMPLETE")
        self.assertEqual(result["routing_status"], "CHIEF_OWNED")

        chief = result["result"]
        self.assertEqual(chief["data"]["join_count"], 1)
        joined = chief["data"]["specialist_results"][0]
        self.assertEqual(joined["agent_id"], "AGT-GRK-001")
        self.assertEqual(joined["status"], "COMPLETE")
        self.assertEqual(joined["data"]["calculation_status"], "SUCCESS")
        self.assertEqual(joined["data"]["strategy_status"], "NOT_EVALUATED")
        self.assertEqual(joined["data"]["risk_status"], "NOT_VALIDATED")
        self.assertTrue(joined["evidence_ids"])
        self.assertTrue(joined["no_execution"])
        self.assertEqual(
            chief["data"]["user_facing_synthesis"]["execution_statement"],
            "No trade or portfolio action was executed.",
        )
        self.assert_safety(result)

    def test_invalid_quantity_qualifies_chief_result(self):
        result = self.invoke(
            self.parent_task("partial-002", quantity=1.5)
        )

        self.assertEqual(result["status"], "PARTIAL")
        chief = result["result"]
        joined = chief["data"]["specialist_results"][0]
        self.assertEqual(joined["status"], "PARTIAL")
        self.assertEqual(
            joined["data"]["calculation_status"],
            "CALCULATION_ABSTENTION",
        )
        self.assertIn("complete result from AGT-GRK-001", chief["missing"])
        self.assert_safety(result)

    def test_unapproved_manifest_qualifies_chief_result(self):
        result = self.invoke(
            self.parent_task("manifest-003", manifest_approved=False)
        )

        self.assertEqual(result["status"], "PARTIAL")
        joined = result["result"]["data"]["specialist_results"][0]
        self.assertEqual(joined["status"], "PARTIAL")
        self.assertIn("approved model manifest", joined["missing"])
        self.assert_safety(result)

    def test_unadmitted_model_qualifies_chief_result(self):
        result = self.invoke(
            self.parent_task("model-004", allowed_models=["OTHER"])
        )

        self.assertEqual(result["status"], "PARTIAL")
        joined = result["result"]["data"]["specialist_results"][0]
        self.assertEqual(
            joined["data"]["calculation_status"],
            "CALCULATION_ABSTENTION",
        )
        self.assertIn("admitted BSM model", joined["missing"])
        self.assert_safety(result)

    def test_cross_tenant_greeks_delegation_is_rejected(self):
        result = self.invoke(
            self.parent_task("tenant-005", greeks_tenant_id="tenant-b")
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
