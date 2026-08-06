from copy import deepcopy
from datetime import timedelta
from hashlib import sha256
import math
import unittest

from runtime.schemas.authority import AuthorityClass
from runtime.schemas.results import ResultStatus
from runtime.tests.fixtures.phase6 import NOW, evidence, retrieval_fixture, task

from ai_option_runtime.agents import (
    GreeksAgent,
    KnowledgeAgent,
    LearningAgent,
    MarketAgent,
    PortfolioAgent,
    ResearchAgent,
    ResearchRecord,
    RiskAgent,
    StaticResearchProvider,
    StrategyAgent,
    TradePlannerAgent,
    VolatilityAgent,
    build_agent_registry,
)
from ai_option_runtime.agents._quant import bsm_price


class SpecialistRuntimeTests(unittest.TestCase):
    def test_registry_constructs_every_phase6_agent(self):
        registry = build_agent_registry()
        self.assertEqual(
            set(registry),
            {
                "AGT-CHIEF-001", "AGT-KNW-001", "AGT-MKT-001", "AGT-STR-001",
                "AGT-GRK-001", "AGT-VOL-001", "AGT-RSK-001", "AGT-PLN-001",
                "AGT-PRT-001", "AGT-LRN-001", "AGT-RES-001",
            },
        )

    def test_knowledge_returns_only_tenant_acl_grounded_context(self):
        agent = KnowledgeAgent(retrieval=retrieval_fixture())
        result = agent.execute(task(
            agent.agent_id,
            "retrieve_knowledge",
            AuthorityClass.OBSERVE,
            {
                "query": "Options delta measures price sensitivity",
                "source_manifest": {
                    "approved": True,
                    "tenant_id": "tenant-a",
                    "manifest_id": "sources-1",
                    "allowed_acl": ["education"],
                    "metadata_filter": {"status": "approved"},
                },
            },
        ))
        self.assertEqual(result.status, ResultStatus.COMPLETE)
        self.assertEqual(result.data["knowledge_status"], "GROUNDED")
        self.assertEqual(result.evidence[0].provenance.source_id, "internal-handbook")

    def test_market_normalizes_fresh_read_only_observation(self):
        agent = MarketAgent()
        result = agent.execute(task(
            agent.agent_id,
            "observe_market",
            AuthorityClass.OBSERVE,
            {
                "data_manifest": {
                    "approved": True,
                    "tenant_id": "tenant-a",
                    "allowed_sources": ["feed-a"],
                    "allowed_fields": ["spot"],
                    "max_age_seconds": 60,
                },
                "requested_fields": ["spot"],
                "observations": [{
                    "source_id": "feed-a",
                    "instrument_id": "XYZ",
                    "field": "spot",
                    "value": 100.0,
                    "event_time": (NOW - timedelta(seconds=2)).isoformat(),
                }],
            },
            evidence_refs=(evidence(source_id="feed-a"),),
        ))
        self.assertEqual(result.status, ResultStatus.COMPLETE)
        self.assertEqual(result.data["market_data_status"], "CURRENT")
        self.assertEqual(result.data["no_mutation_status"], "NO_MUTATION_PERFORMED")

    def test_market_qualifies_stale_and_conflicting_observations(self):
        agent = MarketAgent()
        observations = [
            {"source_id": "feed-a", "instrument_id": "XYZ", "field": "spot", "value": 99.0, "event_time": (NOW - timedelta(minutes=10)).isoformat()},
            {"source_id": "feed-a", "instrument_id": "XYZ", "field": "spot", "value": 101.0, "event_time": (NOW - timedelta(seconds=1)).isoformat()},
        ]
        result = agent.execute(task(agent.agent_id, "observe_market", AuthorityClass.OBSERVE, {
            "data_manifest": {"approved": True, "allowed_sources": ["feed-a"], "allowed_fields": ["spot"], "max_age_seconds": 60},
            "requested_fields": ["spot"],
            "observations": observations,
        }, evidence_refs=(evidence(source_id="feed-a"),)))
        self.assertEqual(result.status, ResultStatus.PARTIAL)
        self.assertEqual(result.data["quality_summary"]["conflict_count"], 1)
        self.assertIn("fresh observations", result.missing)

    def test_strategy_ranking_is_manifest_bound_and_advisory(self):
        agent = StrategyAgent()
        result = agent.execute(task(agent.agent_id, "compare_strategies", AuthorityClass.ADVISE, {
            "strategy_manifest": {"approved": True, "allowed_strategy_ids": ["covered-call", "vertical"], "ranking_weights": {"fit": 0.7, "liquidity": 0.3}},
            "constraints": {"max_loss": 1000},
            "candidates": [
                {"strategy_id": "covered-call", "metrics": {"fit": 0.6, "liquidity": 0.9}, "evidence_status": "CURRENT"},
                {"strategy_id": "vertical", "metrics": {"fit": 0.9, "liquidity": 0.8, "max_loss": 500}, "evidence_status": "CURRENT"},
            ],
        }, evidence_refs=(evidence(),)))
        self.assertEqual(result.status, ResultStatus.COMPLETE)
        self.assertEqual(result.data["ranking"][0]["strategy_id"], "vertical")
        self.assertEqual(result.data["risk_validation_status"], "NOT_PERFORMED")

    def test_greeks_matches_known_bsm_call_values(self):
        agent = GreeksAgent()
        result = agent.execute(task(agent.agent_id, "calculate_greeks", AuthorityClass.ADVISE, {
            "model_manifest": {"approved": True, "allowed_models": ["BSM"], "model_version": "fixture-1"},
            "instruments": [{
                "instrument_id": "XYZ-C100", "contract_id": "contract-1", "exercise_style": "EUROPEAN",
                "spot": 100, "strike": 100, "time_years": 1, "volatility": 0.2, "rate": 0.05,
                "dividend_yield": 0, "option_type": "call", "quantity": 1, "multiplier": 100,
            }],
        }, evidence_refs=(evidence(),)))
        self.assertEqual(result.status, ResultStatus.COMPLETE)
        unit = result.data["records"][0]["unit_greeks"]
        self.assertAlmostEqual(unit["delta"], 0.6368, places=3)
        self.assertAlmostEqual(unit["gamma"], 0.01876, places=4)
        self.assertAlmostEqual(result.data["aggregate_position_greeks"]["delta"], unit["delta"] * 100)

    def test_greeks_rejects_fractional_contract_quantity(self):
        agent = GreeksAgent()
        result = agent.execute(task(agent.agent_id, "calculate_greeks", AuthorityClass.ADVISE, {
            "model_manifest": {"approved": True, "allowed_models": ["BSM"]},
            "instruments": [{"instrument_id": "bad", "spot": 100, "strike": 100, "time_years": 1, "volatility": 0.2, "rate": 0.05, "option_type": "call", "quantity": 1.5}],
        }, evidence_refs=(evidence(),)))
        self.assertEqual(result.status, ResultStatus.PARTIAL)
        self.assertIn("integer", result.data["rejected_calculations"][0]["reason"])

    def test_volatility_calculates_realized_and_implied_values(self):
        agent = VolatilityAgent()
        option_price = bsm_price(spot=100, strike=100, time_years=1, volatility=0.2, rate=0.05, dividend_yield=0, option_type="call")
        result = agent.execute(task(agent.agent_id, "calculate_volatility", AuthorityClass.ADVISE, {
            "volatility_manifest": {"approved": True, "manifest_id": "vol-1", "allowed_methods": ["realized_close_to_close", "implied_bsm"], "annualization": 252},
            "calculations": [
                {"calculation_id": "realized", "method": "realized_close_to_close", "prices": [100, 101, 99, 102, 103]},
                {"calculation_id": "implied", "method": "implied_bsm", "option_price": option_price, "spot": 100, "strike": 100, "time_years": 1, "rate": 0.05, "option_type": "call"},
            ],
        }, evidence_refs=(evidence(),)))
        self.assertEqual(result.status, ResultStatus.COMPLETE)
        self.assertTrue(math.isfinite(result.data["records"][0]["value_decimal"]))
        self.assertAlmostEqual(result.data["records"][1]["value_decimal"], 0.2, places=5)

    def test_risk_decisions_pass_and_veto_without_planning(self):
        agent = RiskAgent()
        policy = {"approved": True, "policy_id": "risk-1", "version": "1", "limits": {"max_loss": {"max": 1000, "severity": "veto"}}}
        for value, expected in ((500, "PASS"), (1500, "VETO")):
            with self.subTest(value=value):
                result = agent.execute(task(agent.agent_id, "validate_risk", AuthorityClass.VALIDATE, {
                    "risk_policy": policy,
                    "proposal": {"proposal_id": f"proposal-{value}", "proposal_version": "1", "risk_metrics": {"max_loss": value}},
                }, evidence_refs=(evidence(),)))
                self.assertEqual(result.status, ResultStatus.COMPLETE)
                self.assertEqual(result.data["risk_decision"], expected)
                self.assertEqual(result.data["planning_status"], "NOT_PERFORMED")

    def test_trade_plan_is_documentation_and_risk_veto_abstains(self):
        agent = TradePlannerAgent()
        common = {
            "planning_manifest": {"approved": True, "required_rules": ["entry", "exit", "invalidation"]},
            "strategy_result": {"strategy_id": "vertical", "strategy_status": "ADVISORY_COMPARISON"},
            "selected_contracts": [{"instrument_id": "XYZ", "contract_id": "C100", "side": "BUY", "quantity": 1, "ratio": 1, "multiplier": 100, "limit_price": 2.5}],
            "rules": {"entry": "limit only", "exit": "target or expiry", "invalidation": "thesis invalid"},
        }
        passed = agent.execute(task(agent.agent_id, "build_trade_plan", AuthorityClass.PLAN, {**common, "risk_result": {"result_id": "risk-ok", "risk_decision": "PASS"}}, evidence_refs=(evidence(),)))
        self.assertEqual(passed.status, ResultStatus.COMPLETE)
        self.assertFalse(passed.data["order_intent"]["executable"])
        self.assertEqual(passed.data["execution_status"], "NOT_EXECUTABLE")
        vetoed = agent.execute(task(agent.agent_id, "build_trade_plan", AuthorityClass.PLAN, {**common, "risk_result": {"result_id": "risk-no", "risk_decision": "VETO"}}, evidence_refs=(evidence(),)))
        self.assertEqual(vetoed.status, ResultStatus.PARTIAL)
        self.assertEqual(vetoed.data["plan_status"], "RISK_VETOED_ABSTENTION")

    def test_portfolio_is_hypothetical_and_does_not_mutate_snapshot(self):
        agent = PortfolioAgent()
        snapshot = {"tenant_id": "tenant-a", "snapshot_id": "portfolio-1", "version": "1", "freshness": "CURRENT", "cash": 10000, "margin_used": 1000, "greeks": {"delta": 5}}
        original = deepcopy(snapshot)
        result = agent.execute(task(agent.agent_id, "validate_portfolio", AuthorityClass.VALIDATE, {
            "portfolio_policy": {"approved": True, "minimum_cash": 5000, "margin_limit": 5000, "max_concentration": 0.4},
            "portfolio_snapshot": snapshot,
            "trade_plan": {"plan_id": "plan-1", "execution_status": "NOT_EXECUTABLE", "order_intent": {"transmission_status": "NOT_TRANSMITTED"}, "capital_required": 1000, "margin_required": 500, "projected_concentration": 0.2, "greeks_impact": {"delta": 2}, "legs": []},
        }, evidence_refs=(evidence(),)))
        self.assertEqual(result.data["compatibility_decision"], "COMPATIBLE")
        self.assertEqual(result.data["hypothetical_post_trade"]["greeks"]["delta"], 7)
        self.assertEqual(snapshot, original)
        self.assertEqual(result.data["portfolio_mutation_status"], "NOT_PERFORMED")

    def test_learning_requires_grounding_and_remains_educational(self):
        agent = LearningAgent()
        grounded = agent.execute(task(agent.agent_id, "teach", AuthorityClass.ADVISE, {
            "learning_manifest": {"approved": True, "allowed_modes": ["teach"], "key_points": ["Delta is model-dependent"]},
            "source_context": "Delta approximates the option-price response to a small underlying-price change.",
            "learner_profile": {"level": "beginner"},
        }, evidence_refs=(evidence(source_id="handbook"),)))
        self.assertEqual(grounded.status, ResultStatus.COMPLETE)
        self.assertEqual(grounded.data["education_boundary"], "EDUCATION_ONLY_NOT_FINANCIAL_ADVICE")
        abstained = agent.execute(task(agent.agent_id, "teach", AuthorityClass.ADVISE, {"learning_manifest": {"approved": True, "allowed_modes": ["teach"]}}))
        self.assertEqual(abstained.status, ResultStatus.PARTIAL)

    def test_research_enforces_source_and_domain_allowlists(self):
        record = ResearchRecord(
            source_id="exchange",
            uri="https://example.test/options/memo",
            title="Options market memo",
            excerpt="Options market structure update",
            content_hash=sha256(b"memo").hexdigest(),
        )
        agent = ResearchAgent(provider=StaticResearchProvider((record,)))
        result = agent.execute(task(agent.agent_id, "research_external", AuthorityClass.OBSERVE, {
            "query": "options market",
            "source_manifest": {"approved": True, "allowed_sources": ["exchange"], "allowed_domains": ["example.test"]},
        }))
        self.assertEqual(result.status, ResultStatus.COMPLETE)
        self.assertEqual(result.data["records"][0]["source_id"], "exchange")
        self.assertEqual(result.evidence[0].provenance.location, record.uri)


if __name__ == "__main__":
    unittest.main()
