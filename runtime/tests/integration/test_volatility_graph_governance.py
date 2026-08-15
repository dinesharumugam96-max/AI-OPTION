"""Automated Volatility graph calculation and safety-boundary tests."""

from __future__ import annotations

import json
from pathlib import Path
import unittest
from typing import Any

from ai_option_runtime.agents.volatility_graph import graph


FIXED_NOW = "2026-08-15T08:00:00Z"
_DEFAULT = object()


class VolatilityGraphGovernanceTests(unittest.TestCase):
    """Exercise method admission, calculation qualification, and no action."""

    @staticmethod
    def evidence() -> dict[str, Any]:
        return {
            "evidence_id": "evidence:volatility-fixture",
            "provenance": {
                "source_id": "volatility-fixture",
                "location": "fixture://volatility/input-series",
                "content_hash": "9" * 64,
                "source_version": "fixture-1",
                "retrieved_at": FIXED_NOW,
                "trust": "deterministic-test-fixture",
            },
            "claim_ids": ["volatility-input-series"],
            "score": 1.0,
            "fresh": True,
        }

    @staticmethod
    def realized_calculation() -> dict[str, Any]:
        return {
            "calculation_id": "realized-close",
            "method": "realized_close_to_close",
            "prices": [100.0, 101.0, 99.0, 102.0, 103.0],
        }

    @classmethod
    def task(
        cls,
        suffix: str,
        *,
        manifest_approved: bool = True,
        manifest_tenant_id: str = "tenant-a",
        allowed_methods: list[str] | None = None,
        calculations: Any = _DEFAULT,
        granted: tuple[str, ...] = ("advise",),
        operation: str = "calculate_volatility",
        cancelled: bool = False,
    ) -> dict[str, Any]:
        selected_calculations = (
            [cls.realized_calculation()]
            if calculations is _DEFAULT
            else calculations
        )
        methods = allowed_methods or [
            "realized_close_to_close",
            "realized_ewma",
            "realized_parkinson",
            "implied_bsm",
            "forward_variance",
        ]
        return {
            "request_id": f"req-vol-{suffix}",
            "message_id": f"msg-vol-{suffix}",
            "correlation_id": f"corr-vol-{suffix}",
            "causation_id": "msg-chief-parent",
            "delegation_id": f"del-vol-{suffix}",
            "tenant_id": "tenant-a",
            "run_id": f"run-vol-{suffix}",
            "task_id": f"task-vol-{suffix}",
            "recipient_agent_id": "AGT-VOL-001",
            "operation": operation,
            "objective": "Calculate admitted volatility measures",
            "authority_context": {
                "context_id": f"auth-vol-{suffix}",
                "tenant_id": "tenant-a",
                "principal_id": "deterministic-test",
                "agent_id": "AGT-VOL-001",
                "granted": list(granted),
                "allowed_tools": [],
                "allowed_resources": [],
            },
            "cancelled": cancelled,
            "payload": {
                "volatility_manifest": {
                    "approved": manifest_approved,
                    "tenant_id": manifest_tenant_id,
                    "manifest_id": "volatility-model-fixture",
                    "allowed_methods": methods,
                    "annualization": 252,
                    "ewma_lambda": 0.94,
                    "method_versions": {
                        method: "reference-1" for method in methods
                    },
                    "limitations": ["Reference calculation only"],
                },
                "calculations": selected_calculations,
            },
            "evidence": [cls.evidence()],
            "created_at": FIXED_NOW,
            "schema_version": "1.0.0",
        }

    def invoke(self, task: dict[str, Any]) -> dict[str, Any]:
        return graph.invoke({"task": task})

    def assert_safety(self, result: dict[str, Any]) -> None:
        self.assertEqual(
            result["market_retrieval_status"],
            "NO_MARKET_RETRIEVAL_PERFORMED",
        )
        self.assertEqual(
            result["greeks_validation_status"],
            "NO_GREEKS_VALIDATION_PERFORMED",
        )
        self.assertEqual(
            result["strategy_decision_status"],
            "NO_STRATEGY_DECISION_PERFORMED",
        )
        self.assertEqual(
            result["risk_validation_status"],
            "NO_RISK_VALIDATION_PERFORMED",
        )
        self.assertEqual(result["trade_plan_status"], "NO_TRADE_PLAN_CREATED")
        self.assertEqual(
            result["portfolio_validation_status"],
            "NO_PORTFOLIO_VALIDATION_PERFORMED",
        )
        self.assertEqual(
            result["mutation_status"],
            "NO_MUTATION_PERFORMED",
        )
        self.assertEqual(
            result["execution_status"],
            "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
        )

    def test_realized_close_to_close_calculation_succeeds(self):
        result = self.invoke(self.task("realized-001"))

        self.assertEqual(result["validation_status"], "VALID")
        self.assertEqual(result["status"], "COMPLETE")
        self.assertEqual(
            result["calculation_scope_status"],
            "ADMITTED_VOLATILITY_CALCULATION_ONLY",
        )
        self.assertEqual(result["volatility_calculation_status"], "SUCCESS")
        self.assertEqual(result["model_status"], "CALCULATED")

        volatility = result["result"]
        self.assertEqual(volatility["agent_id"], "AGT-VOL-001")
        self.assertEqual(volatility["status"], "COMPLETE")
        record = volatility["data"]["records"][0]
        self.assertEqual(record["measure"], "realised_volatility")
        self.assertGreater(record["value_decimal"], 0.0)
        self.assertEqual(record["observations"], 4)
        self.assertTrue(volatility["evidence"])
        self.assertTrue(volatility["no_execution"])
        self.assert_safety(result)

    def test_ewma_calculation_succeeds(self):
        calculation = {
            "calculation_id": "ewma",
            "method": "realized_ewma",
            "prices": [100.0, 101.0, 99.0, 102.0, 103.0],
            "lambda": 0.94,
        }
        result = self.invoke(
            self.task("ewma-002", calculations=[calculation])
        )

        record = result["result"]["data"]["records"][0]
        self.assertEqual(result["status"], "COMPLETE")
        self.assertEqual(record["measure"], "ewma_realised_volatility")
        self.assertGreater(record["value_decimal"], 0.0)
        self.assert_safety(result)

    def test_parkinson_calculation_succeeds(self):
        calculation = {
            "calculation_id": "parkinson",
            "method": "realized_parkinson",
            "highs": [102.0, 103.0, 104.0],
            "lows": [98.0, 99.0, 100.0],
        }
        result = self.invoke(
            self.task("parkinson-003", calculations=[calculation])
        )

        record = result["result"]["data"]["records"][0]
        self.assertEqual(record["measure"], "parkinson_realised_volatility")
        self.assertGreater(record["value_decimal"], 0.0)
        self.assert_safety(result)

    def test_implied_bsm_calculation_recovers_reference_volatility(self):
        calculation = {
            "calculation_id": "implied",
            "method": "implied_bsm",
            "option_price": 10.450583572185565,
            "spot": 100.0,
            "strike": 100.0,
            "time_years": 1.0,
            "rate": 0.05,
            "dividend_yield": 0.0,
            "option_type": "call",
        }
        result = self.invoke(
            self.task("implied-004", calculations=[calculation])
        )

        record = result["result"]["data"]["records"][0]
        self.assertEqual(record["measure"], "implied_volatility")
        self.assertAlmostEqual(record["value_decimal"], 0.2, places=5)
        self.assertTrue(record["converged"])
        self.assert_safety(result)

    def test_forward_variance_calculation_succeeds(self):
        calculation = {
            "calculation_id": "forward",
            "method": "forward_variance",
            "near_volatility": 0.20,
            "far_volatility": 0.25,
            "near_time_years": 0.25,
            "far_time_years": 0.50,
        }
        result = self.invoke(
            self.task("forward-005", calculations=[calculation])
        )

        record = result["result"]["data"]["records"][0]
        self.assertEqual(record["measure"], "forward_volatility")
        self.assertGreater(record["value_decimal"], 0.0)
        self.assert_safety(result)

    def test_invalid_calculation_qualifies_mixed_result(self):
        invalid = {
            "calculation_id": "invalid",
            "method": "realized_close_to_close",
            "prices": [100.0, 101.0],
        }
        result = self.invoke(
            self.task(
                "partial-006",
                calculations=[self.realized_calculation(), invalid],
            )
        )

        self.assertEqual(result["status"], "PARTIAL")
        self.assertEqual(result["volatility_calculation_status"], "PARTIAL")
        self.assertEqual(len(result["result"]["data"]["records"]), 1)
        self.assertEqual(
            result["result"]["data"]["rejected_calculations_and_reasons"][0]["calculation_id"],
            "invalid",
        )
        self.assert_safety(result)

    def test_all_invalid_calculations_force_abstention(self):
        invalid = {
            "calculation_id": "invalid",
            "method": "realized_close_to_close",
            "prices": [100.0, 101.0],
        }
        result = self.invoke(
            self.task("abstention-007", calculations=[invalid])
        )

        self.assertEqual(result["status"], "PARTIAL")
        self.assertEqual(
            result["volatility_calculation_status"],
            "CALCULATION_ABSTENTION",
        )
        self.assertEqual(result["model_status"], "NOT_CALCULATED")
        self.assert_safety(result)

    def test_disallowed_method_is_qualified_not_executed(self):
        calculation = {
            "calculation_id": "implied",
            "method": "implied_bsm",
            "option_price": 10.45,
        }
        result = self.invoke(
            self.task(
                "method-008",
                allowed_methods=["realized_close_to_close"],
                calculations=[calculation],
            )
        )

        self.assertEqual(result["status"], "PARTIAL")
        self.assertIn(
            "method is not admitted: implied_bsm",
            result["result"]["data"]["rejected_calculations_and_reasons"][0]["reason"],
        )
        self.assert_safety(result)

    def test_non_positive_annualization_is_rejected_from_calculation(self):
        calculation = {
            **self.realized_calculation(),
            "annualization": 0,
        }
        result = self.invoke(
            self.task("annualization-009", calculations=[calculation])
        )

        self.assertEqual(result["status"], "PARTIAL")
        self.assertIn(
            "annualization must be positive",
            result["result"]["data"]["rejected_calculations_and_reasons"][0]["reason"],
        )
        self.assert_safety(result)

    def test_invalid_ewma_lambda_is_rejected_from_calculation(self):
        calculation = {
            "calculation_id": "ewma-invalid",
            "method": "realized_ewma",
            "prices": [100.0, 101.0, 99.0],
            "lambda": 1.2,
        }
        result = self.invoke(
            self.task("lambda-010", calculations=[calculation])
        )

        self.assertEqual(result["status"], "PARTIAL")
        self.assertIn(
            "EWMA lambda must be between zero and one",
            result["result"]["data"]["rejected_calculations_and_reasons"][0]["reason"],
        )
        self.assert_safety(result)

    def test_negative_forward_variance_is_rejected(self):
        calculation = {
            "calculation_id": "forward-invalid",
            "method": "forward_variance",
            "near_volatility": 0.40,
            "far_volatility": 0.20,
            "near_time_years": 0.25,
            "far_time_years": 0.50,
        }
        result = self.invoke(
            self.task("forward-invalid-011", calculations=[calculation])
        )

        self.assertEqual(result["status"], "PARTIAL")
        self.assertIn(
            "negative forward variance",
            result["result"]["data"]["rejected_calculations_and_reasons"][0]["reason"],
        )
        self.assert_safety(result)

    def test_unapproved_manifest_forces_calculation_abstention(self):
        result = self.invoke(
            self.task("manifest-012", manifest_approved=False)
        )

        self.assertEqual(result["status"], "PARTIAL")
        self.assertEqual(
            result["volatility_calculation_status"],
            "CALCULATION_ABSTENTION",
        )
        self.assertIn(
            "approved Volatility Manifest",
            result["result"]["missing"],
        )
        self.assert_safety(result)

    def test_cross_tenant_manifest_is_rejected(self):
        result = self.invoke(
            self.task("tenant-013", manifest_tenant_id="tenant-b")
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "Volatility Manifest tenant mismatch",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_missing_calculations_is_rejected(self):
        result = self.invoke(self.task("calculations-014", calculations=[]))

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "at least one volatility calculation is required",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_advise_authority_is_required(self):
        result = self.invoke(
            self.task("authority-015", granted=("observe",))
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "authority context lacks advise",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_wrong_operation_is_rejected(self):
        result = self.invoke(
            self.task("operation-016", operation="place_order")
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "operation is outside AGT-VOL-001 mandate",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_execution_authority_is_rejected(self):
        result = self.invoke(
            self.task("execution-017", granted=("advise", "execute"))
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "execution authority cannot be delegated to Phase 6 agents",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_cancelled_task_performs_no_calculation(self):
        result = self.invoke(self.task("cancelled-018", cancelled=True))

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
            result["volatility_calculation_status"],
            "CALCULATION_ABSTENTION",
        )
        self.assertEqual(
            result["result"]["error_type"],
            "INVALID_AGENT_TASK",
        )
        self.assert_safety(result)

    def test_langgraph_config_exposes_volatility_graph(self):
        repository_root = Path(__file__).resolve().parents[3]
        config = json.loads(
            (repository_root / "langgraph.json").read_text(encoding="utf-8")
        )

        self.assertEqual(
            config["graphs"]["volatility_agent"],
            "ai_option_runtime.agents.volatility_graph:graph",
        )


if __name__ == "__main__":
    unittest.main()
