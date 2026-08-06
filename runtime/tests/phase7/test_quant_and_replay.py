from datetime import timedelta
import unittest

from runtime.schemas.authority import AuthorityClass
from runtime.schemas.results import ResultStatus
from runtime.tests.fixtures.phase6 import evidence, task
from runtime.tests.fixtures.phase7 import components, rehashed

from ai_option_runtime.agents import GreeksAgent, VolatilityAgent
from ai_option_runtime.agents._quant import bsm_price
from ai_option_runtime.phase7 import HistoricalReplayEngine, QuantReferenceValidator
from ai_option_runtime.phase7.replay import ReplayError


class QuantAndReplayTests(unittest.TestCase):
    def setUp(self):
        self.fx = components()
        self.dataset = self.fx.manifests.dataset("P7-SYNTH-MARKET-001")
        self.replay_manifest = self.fx.manifests.replay("P7-REPLAY-001")
        self.raw = self.fx.historical.read(self.dataset)
        self.validator = QuantReferenceValidator(self.fx.manifests.model("P7-MODEL-REFERENCE-001"))

    def _greeks(self, option_type="call", quantity=1, multiplier=1, side="LONG"):
        agent = GreeksAgent()
        return agent.execute(task(agent.agent_id, "calculate_greeks", AuthorityClass.ADVISE, {
            "model_manifest": {"approved": True, "allowed_models": ["BSM"], "model_version": "reference-1"},
            "instruments": [{"instrument_id": f"fixture-{option_type}", "spot": 100, "strike": 100, "time_years": 1, "volatility": 0.2, "rate": 0.05, "dividend_yield": 0, "option_type": option_type, "quantity": quantity, "multiplier": multiplier, "position_side": side}],
        }, evidence_refs=(evidence(),)))

    def test_call_greeks_match_independent_frozen_reference(self):
        result = self._greeks("call")
        report = self.validator.validate_greeks(result.data["records"][0]["unit_greeks"], option_type="call")
        self.assertTrue(report.passed, report.checks)

    def test_put_sign_units_and_position_scaling_match_reference(self):
        result = self._greeks("put", quantity=2, multiplier=100, side="SHORT")
        record = result.data["records"][0]
        report = self.validator.validate_greeks(record["unit_greeks"], option_type="put", position_greeks=record["position_greeks"], quantity=2, multiplier=100, side="SHORT")
        self.assertTrue(report.passed, report.checks)

    def test_implied_volatility_bounds_convergence_and_residual(self):
        price = bsm_price(spot=100, strike=100, time_years=1, volatility=0.2, rate=0.05, dividend_yield=0, option_type="call")
        agent = VolatilityAgent()
        result = agent.execute(task(agent.agent_id, "calculate_volatility", AuthorityClass.ADVISE, {
            "volatility_manifest": {"approved": True, "allowed_methods": ["implied_bsm"]},
            "calculations": [{"method": "implied_bsm", "option_price": price, "spot": 100, "strike": 100, "time_years": 1, "rate": 0.05, "option_type": "call"}],
        }, evidence_refs=(evidence(),)))
        report = self.validator.validate_implied_volatility(result.data["records"][0])
        self.assertTrue(report.passed, report.checks)

    def test_realized_volatility_matches_independent_frozen_reference(self):
        agent = VolatilityAgent()
        result = agent.execute(task(agent.agent_id, "calculate_volatility", AuthorityClass.ADVISE, {
            "volatility_manifest": {"approved": True, "allowed_methods": ["realized_close_to_close"], "annualization": 252},
            "calculations": [{"method": "realized_close_to_close", "prices": [100, 101, 99, 102, 103]}],
        }, evidence_refs=(evidence(),)))
        report = self.validator.validate_realized_volatility(result.data["records"][0])
        self.assertTrue(report.passed, report.checks)

    def test_expiry_edge_abstains_instead_of_emitting_greeks(self):
        agent = GreeksAgent()
        result = agent.execute(task(agent.agent_id, "calculate_greeks", AuthorityClass.ADVISE, {
            "model_manifest": {"approved": True, "allowed_models": ["BSM"]},
            "instruments": [{"instrument_id": "expired", "spot": 100, "strike": 100, "time_years": 0, "volatility": 0.2, "rate": 0.05, "option_type": "call"}],
        }, evidence_refs=(evidence(),)))
        self.assertEqual(result.status, ResultStatus.PARTIAL)
        reason = result.data["rejected_calculations"][0]["reason"]
        self.assertTrue(self.validator.validate_expiry_abstention(result.data["calculation_status"], reason).passed)

    def _run(self, manifest=None, events=None, **kwargs):
        engine = HistoricalReplayEngine()
        return engine.run(manifest or self.replay_manifest, self.dataset, events or self.raw, lambda frame: {"event_id": frame.event.event_id, "clock": frame.simulated_clock.isoformat(), "draw": frame.random_draw}, **kwargs)

    def test_replay_is_deterministic_and_reproducible(self):
        first, second = self._run(), self._run()
        self.assertEqual(first.reproducibility_hash, second.reproducibility_hash)
        self.assertEqual(first.output_hashes, second.output_hashes)

    def test_fixed_seed_changes_are_visible_in_output_hashes(self):
        first = self._run()
        changed = self._run(manifest=self.replay_manifest.model_copy(update={"random_seed": 18}))
        self.assertNotEqual(first.output_hashes, changed.output_hashes)

    def test_replay_creates_deterministic_checkpoints(self):
        result = self._run()
        self.assertEqual([item.sequence for item in result.checkpoints], [3, 6])
        self.assertEqual(result.no_lookahead_status, "PASS")

    def test_identical_duplicate_is_dropped(self):
        result = self._run(events=self.raw + (self.raw[0],))
        self.assertEqual(result.duplicate_event_ids, ("evt-001",))
        self.assertEqual(len(result.processed_event_ids), 8)

    def test_changed_duplicate_is_rejected(self):
        conflict = rehashed(self.raw[0], payload={**self.raw[0].payload, "close": 999.0})
        with self.assertRaises(ReplayError) as caught:
            self._run(events=self.raw + (conflict,))
        self.assertEqual(caught.exception.code, "DUPLICATE_CONFLICT")

    def test_late_event_is_rejected(self):
        with self.assertRaises(ReplayError) as caught:
            self._run(events=(self.raw[1], self.raw[0]))
        self.assertEqual(caught.exception.code, "LATE_EVENT")

    def test_future_event_time_is_no_lookahead_violation(self):
        future = rehashed(self.raw[0], event_time=self.raw[0].received_at + timedelta(seconds=1))
        with self.assertRaises(ReplayError) as caught:
            self._run(events=(future,))
        self.assertEqual(caught.exception.code, "LOOKAHEAD")

    def test_replay_cancellation_is_attributable(self):
        result = self._run(cancel_after=2)
        self.assertEqual(result.status, "CANCELLED")
        self.assertEqual(result.processed_event_ids, ("evt-001", "evt-002"))

    def test_replay_expiry_uses_simulated_clock(self):
        result = self._run(expires_at=self.raw[1].received_at)
        self.assertEqual(result.status, "EXPIRED")
        self.assertEqual(result.processed_event_ids, ("evt-001", "evt-002"))


if __name__ == "__main__":
    unittest.main()
