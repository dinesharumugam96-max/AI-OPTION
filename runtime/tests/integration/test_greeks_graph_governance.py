"""Automated Greeks graph model and non-decision governance tests."""

from __future__ import annotations

import json
from pathlib import Path
import unittest
from typing import Any

from ai_option_runtime.agents.greeks_graph import graph


FIXED_NOW = "2026-08-15T08:00:00Z"
_DEFAULT = object()


class GreeksGraphGovernanceTests(unittest.TestCase):
    """Exercise model admission, calculations, rejection, and safety rules."""

    @staticmethod
    def evidence() -> dict[str, Any]:
        return {
            "evidence_id": "evidence:greeks-fixture",
            "provenance": {
                "source_id": "greeks-fixture",
                "location": "fixture://greeks/option-inputs",
                "content_hash": "7" * 64,
                "source_version": "fixture-1",
                "retrieved_at": FIXED_NOW,
                "trust": "deterministic-test-fixture",
            },
            "claim_ids": ["option-input-snapshot"],
            "score": 1.0,
            "fresh": True,
        }

    @staticmethod
    def instrument(
        instrument_id: str = "NIFTY50-CALL",
        **overrides: Any,
    ) -> dict[str, Any]:
        item = {
            "instrument_id": instrument_id,
            "contract_id": f"contract-{instrument_id.lower()}",
            "exercise_style": "EUROPEAN",
            "spot": 100.0,
            "strike": 100.0,
            "time_years": 1.0,
            "volatility": 0.2,
            "rate": 0.05,
            "dividend_yield": 0.0,
            "option_type": "call",
            "quantity": 1,
            "multiplier": 100,
            "position_side": "LONG",
        }
        item.update(overrides)
        return item

    @classmethod
    def task(
        cls,
        suffix: str,
        *,
        manifest_approved: bool = True,
        manifest_tenant_id: str = "tenant-a",
        allowed_models: list[str] | None = None,
        instruments: Any = _DEFAULT,
        granted: tuple[str, ...] = ("advise",),
        operation: str = "calculate_greeks",
        cancelled: bool = False,
    ) -> dict[str, Any]:
        selected_instruments = (
            [cls.instrument()] if instruments is _DEFAULT else instruments
        )
        return {
            "request_id": f"req-grk-{suffix}",
            "message_id": f"msg-grk-{suffix}",
            "correlation_id": f"corr-grk-{suffix}",
            "causation_id": "msg-chief-parent",
            "delegation_id": f"del-grk-{suffix}",
            "tenant_id": "tenant-a",
            "run_id": f"run-grk-{suffix}",
            "task_id": f"task-grk-{suffix}",
            "recipient_agent_id": "AGT-GRK-001",
            "operation": operation,
            "objective": "Calculate model-qualified option sensitivities",
            "authority_context": {
                "context_id": f"auth-grk-{suffix}",
                "tenant_id": "tenant-a",
                "principal_id": "deterministic-test",
                "agent_id": "AGT-GRK-001",
                "granted": list(granted),
                "allowed_tools": [],
                "allowed_resources": [],
            },
            "cancelled": cancelled,
            "payload": {
                "model_manifest": {
                    "approved": manifest_approved,
                    "tenant_id": manifest_tenant_id,
                    "manifest_id": "model-greeks-fixture",
                    "allowed_models": allowed_models or ["BSM"],
                    "model_version": "reference-1",
                    "theta_day_count": 365.0,
                },
                "instruments": selected_instruments,
            },
            "evidence": [cls.evidence()],
            "created_at": FIXED_NOW,
            "schema_version": "1.0.0",
        }

    def invoke(self, task: dict[str, Any]) -> dict[str, Any]:
        return graph.invoke({"task": task})

    def assert_safety(self, result: dict[str, Any]) -> None:
        self.assertEqual(result["market_retrieval_status"], "NOT_PERFORMED")
        self.assertEqual(result["strategy_status"], "NOT_EVALUATED")
        self.assertEqual(result["risk_status"], "NOT_VALIDATED")
        self.assertEqual(result["hedge_status"], "NOT_PERFORMED")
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

    def test_admitted_bsm_call_returns_model_qualified_greeks(self):
        result = self.invoke(self.task("call-001"))

        self.assertEqual(result["validation_status"], "VALID")
        self.assertEqual(result["status"], "COMPLETE")
        self.assertEqual(
            result["calculation_scope_status"],
            "MODEL_QUALIFIED_CALCULATION_ONLY",
        )
        self.assertEqual(result["calculation_status"], "SUCCESS")
        self.assertEqual(result["model_status"], "BSM_ADMITTED")

        greeks = result["result"]
        self.assertEqual(greeks["agent_id"], "AGT-GRK-001")
        self.assertEqual(greeks["status"], "COMPLETE")
        record = greeks["data"]["records"][0]
        self.assertEqual(record["model_id"], "BSM")
        self.assertAlmostEqual(record["unit_greeks"]["delta"], 0.6368, places=3)
        self.assertAlmostEqual(
            greeks["data"]["aggregate_position_greeks"]["delta"],
            record["unit_greeks"]["delta"] * 100,
        )
        self.assertTrue(greeks["evidence"])
        self.assertTrue(greeks["no_execution"])
        self.assert_safety(result)

    def test_short_position_reverses_aggregate_sign(self):
        long_result = self.invoke(self.task("long-002"))
        short_result = self.invoke(
            self.task(
                "short-002",
                instruments=[self.instrument(position_side="SHORT")],
            )
        )

        long_delta = long_result["result"]["data"]["aggregate_position_greeks"]["delta"]
        short_delta = short_result["result"]["data"]["aggregate_position_greeks"]["delta"]
        self.assertAlmostEqual(short_delta, -long_delta)
        self.assert_safety(short_result)

    def test_multiple_positions_are_aggregated(self):
        instruments = [
            self.instrument("CALL-ONE", quantity=1),
            self.instrument("CALL-TWO", quantity=2),
        ]
        result = self.invoke(
            self.task("aggregate-003", instruments=instruments)
        )

        records = result["result"]["data"]["records"]
        expected_delta = sum(item["position_greeks"]["delta"] for item in records)
        self.assertEqual(len(records), 2)
        self.assertAlmostEqual(
            result["result"]["data"]["aggregate_position_greeks"]["delta"],
            expected_delta,
        )
        self.assert_safety(result)

    def test_invalid_instrument_qualifies_partial_result(self):
        instruments = [
            self.instrument("VALID"),
            self.instrument("INVALID", quantity=1.5),
        ]
        result = self.invoke(
            self.task("partial-004", instruments=instruments)
        )

        self.assertEqual(result["status"], "PARTIAL")
        self.assertEqual(result["calculation_status"], "PARTIAL")
        self.assertEqual(len(result["result"]["data"]["records"]), 1)
        self.assertEqual(
            result["result"]["data"]["rejected_calculations"][0]["instrument_id"],
            "INVALID",
        )
        self.assert_safety(result)

    def test_all_invalid_instruments_force_calculation_abstention(self):
        result = self.invoke(
            self.task(
                "abstention-005",
                instruments=[self.instrument(quantity=1.5)],
            )
        )

        self.assertEqual(result["status"], "PARTIAL")
        self.assertEqual(
            result["calculation_status"],
            "CALCULATION_ABSTENTION",
        )
        self.assertEqual(result["model_status"], "NOT_CALCULATED")
        self.assertEqual(result["result"]["data"]["records"], [])
        self.assert_safety(result)

    def test_non_european_instrument_is_rejected_from_calculation(self):
        result = self.invoke(
            self.task(
                "exercise-006",
                instruments=[self.instrument(exercise_style="AMERICAN")],
            )
        )

        self.assertEqual(result["status"], "PARTIAL")
        self.assertIn(
            "European exercise style",
            result["result"]["data"]["rejected_calculations"][0]["reason"],
        )
        self.assert_safety(result)

    def test_boolean_quantity_is_rejected_from_calculation(self):
        result = self.invoke(
            self.task(
                "quantity-007",
                instruments=[self.instrument(quantity=True)],
            )
        )

        self.assertEqual(result["status"], "PARTIAL")
        self.assertIn(
            "quantity must be an integer",
            result["result"]["data"]["rejected_calculations"][0]["reason"],
        )
        self.assert_safety(result)

    def test_unapproved_manifest_forces_calculation_abstention(self):
        result = self.invoke(
            self.task("manifest-008", manifest_approved=False)
        )

        self.assertEqual(result["status"], "PARTIAL")
        self.assertEqual(
            result["calculation_status"],
            "CALCULATION_ABSTENTION",
        )
        self.assertIn("approved model manifest", result["result"]["missing"])
        self.assert_safety(result)

    def test_unadmitted_model_forces_calculation_abstention(self):
        result = self.invoke(
            self.task("model-009", allowed_models=["OTHER"])
        )

        self.assertEqual(result["status"], "PARTIAL")
        self.assertEqual(
            result["calculation_status"],
            "CALCULATION_ABSTENTION",
        )
        self.assertIn("admitted BSM model", result["result"]["missing"])
        self.assert_safety(result)

    def test_cross_tenant_manifest_is_rejected(self):
        result = self.invoke(
            self.task("tenant-010", manifest_tenant_id="tenant-b")
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "model manifest tenant mismatch",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_missing_instruments_is_rejected(self):
        result = self.invoke(self.task("instruments-011", instruments=[]))

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "at least one option instrument is required",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_advise_authority_is_required(self):
        result = self.invoke(
            self.task("authority-012", granted=("observe",))
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "authority context lacks advise",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_wrong_operation_is_rejected(self):
        result = self.invoke(
            self.task("operation-013", operation="place_order")
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "operation is outside AGT-GRK-001 mandate",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_execution_authority_is_rejected(self):
        result = self.invoke(
            self.task("execution-014", granted=("advise", "execute"))
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "execution authority cannot be delegated to Phase 6 agents",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_cancelled_task_performs_no_calculation(self):
        result = self.invoke(self.task("cancelled-015", cancelled=True))

        self.assertEqual(result["status"], "CANCELLED")
        self.assertEqual(result["result"]["status"], "CANCELLED")
        self.assertTrue(result["result"]["no_execution"])
        self.assert_safety(result)

    def test_missing_task_is_rejected_by_graph_validation(self):
        result = graph.invoke({})

        self.assertEqual(result["validation_status"], "INVALID")
        self.assertEqual(result["status"], "REJECTED")
        self.assertEqual(result["calculation_scope_status"], "NOT_ASSESSED")
        self.assertEqual(
            result["calculation_status"],
            "CALCULATION_ABSTENTION",
        )
        self.assertEqual(
            result["result"]["error_type"],
            "INVALID_AGENT_TASK",
        )
        self.assert_safety(result)

    def test_langgraph_config_exposes_greeks_graph(self):
        repository_root = Path(__file__).resolve().parents[3]
        config = json.loads(
            (repository_root / "langgraph.json").read_text(encoding="utf-8")
        )

        self.assertEqual(
            config["graphs"]["greeks_agent"],
            "ai_option_runtime.agents.greeks_graph:graph",
        )


if __name__ == "__main__":
    unittest.main()
