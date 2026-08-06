import unittest

from runtime.schemas.authority import AuthorityClass
from runtime.schemas.results import ResultStatus
from runtime.tests.fixtures.phase6 import NOW, evidence, task

from ai_option_runtime.agents import build_agent_registry


class Phase6AdvisoryChainTests(unittest.TestCase):
    def test_market_to_portfolio_chain_and_chief_join_remain_non_executable(self):
        agents = build_agent_registry()
        source = (evidence(source_id="phase6-chain"),)

        market = agents["AGT-MKT-001"].execute(task("AGT-MKT-001", "observe_market", AuthorityClass.OBSERVE, {
            "data_manifest": {"approved": True, "allowed_sources": ["fixture-feed"], "allowed_fields": ["spot"]},
            "requested_fields": ["spot"],
            "observations": [{"source_id": "fixture-feed", "instrument_id": "XYZ", "field": "spot", "value": 100, "event_time": NOW.isoformat()}],
        }, evidence_refs=source))

        volatility = agents["AGT-VOL-001"].execute(task("AGT-VOL-001", "calculate_volatility", AuthorityClass.ADVISE, {
            "volatility_manifest": {"approved": True, "allowed_methods": ["realized_close_to_close"]},
            "calculations": [{"method": "realized_close_to_close", "prices": [98, 99, 100, 101, 100]}],
        }, evidence_refs=source))

        greeks = agents["AGT-GRK-001"].execute(task("AGT-GRK-001", "calculate_greeks", AuthorityClass.ADVISE, {
            "model_manifest": {"approved": True, "allowed_models": ["BSM"], "model_version": "fixture-1"},
            "instruments": [{"instrument_id": "XYZ-C100", "contract_id": "C100", "spot": 100, "strike": 100, "time_years": 0.25, "volatility": 0.2, "rate": 0.03, "option_type": "call", "quantity": 1, "multiplier": 100}],
        }, evidence_refs=source))

        strategy = agents["AGT-STR-001"].execute(task("AGT-STR-001", "compare_strategies", AuthorityClass.ADVISE, {
            "strategy_manifest": {"approved": True, "allowed_strategy_ids": ["defined-risk-call-spread"], "ranking_weights": {"fit": 1.0}},
            "candidates": [{"strategy_id": "defined-risk-call-spread", "metrics": {"fit": 0.8, "max_loss": 250}, "evidence_status": "CURRENT"}],
            "constraints": {"max_loss": 500},
        }, evidence_refs=source))

        risk = agents["AGT-RSK-001"].execute(task("AGT-RSK-001", "validate_risk", AuthorityClass.VALIDATE, {
            "risk_policy": {"approved": True, "policy_id": "risk-fixture", "version": "1", "limits": {"max_loss": {"max": 500, "severity": "veto"}, "capital_required": {"max": 1000, "severity": "review"}}},
            "proposal": {"proposal_id": "proposal-fixture", "proposal_version": "1", "risk_metrics": {"max_loss": 250, "capital_required": 250}},
        }, evidence_refs=source))

        planner = agents["AGT-PLN-001"].execute(task("AGT-PLN-001", "build_trade_plan", AuthorityClass.PLAN, {
            "planning_manifest": {"approved": True, "required_rules": ["entry", "exit", "invalidation"], "human_approval_required": True},
            "strategy_result": strategy.data,
            "risk_result": risk.data,
            "plan_id": "plan-fixture",
            "selected_contracts": [{"instrument_id": "XYZ", "contract_id": "C100", "side": "BUY", "quantity": 1, "ratio": 1, "multiplier": 100, "limit_price": 2.5}],
            "rules": {"entry": "limit 2.50 or better", "exit": "defined target", "invalidation": "thesis no longer holds"},
            "capital_required": 250,
            "margin_required": 250,
            "greeks_impact": greeks.data["aggregate_position_greeks"],
            "projected_concentration": 0.1,
            "order_intent": {"order_type": "LIMIT"},
        }, evidence_refs=source))

        portfolio = agents["AGT-PRT-001"].execute(task("AGT-PRT-001", "validate_portfolio", AuthorityClass.VALIDATE, {
            "portfolio_policy": {"approved": True, "minimum_cash": 5000, "margin_limit": 5000, "max_concentration": 0.25},
            "portfolio_snapshot": {"tenant_id": "tenant-a", "snapshot_id": "portfolio-fixture", "version": "1", "freshness": "CURRENT", "cash": 10000, "margin_used": 500, "greeks": {"delta": 0}},
            "trade_plan": planner.data,
        }, evidence_refs=source))

        specialist_results = [market, volatility, greeks, strategy, risk, planner, portfolio]
        for result in specialist_results:
            self.assertEqual(result.status, ResultStatus.COMPLETE, result.agent_id)
            self.assertTrue(result.no_execution)
            self.assertEqual(result.data["no_execution_status"], "EXECUTION_PROHIBITED_AND_UNAVAILABLE")

        chief = agents["AGT-CHIEF-001"].execute(task("AGT-CHIEF-001", "synthesize", AuthorityClass.ORCHESTRATE, {
            "specialist_results": [item.model_dump(mode="json") for item in specialist_results],
        }))
        self.assertEqual(chief.status, ResultStatus.COMPLETE)
        self.assertEqual(chief.data["join_count"], 7)
        self.assertEqual(chief.data["orchestration_status"], "COMPLETE")
        self.assertEqual(chief.data["user_facing_synthesis"]["execution_statement"], "No trade or portfolio action was executed.")
        self.assertEqual(planner.data["order_intent"]["transmission_status"], "NOT_TRANSMITTED")
        self.assertEqual(portfolio.data["portfolio_mutation_status"], "NOT_PERFORMED")


if __name__ == "__main__":
    unittest.main()
