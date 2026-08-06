from datetime import timedelta
import unittest

from runtime.tests.fixtures.phase7 import SAFE_PLAN, components, paper_intent, portfolio_result, risk_result

from ai_option_runtime.phase7 import PaperFillSimulator, ShadowPortfolioLedger
from ai_option_runtime.phase7.ledger import LedgerReconciliationError


class SimulationAndLedgerTests(unittest.TestCase):
    def setUp(self):
        self.fx = components()
        self.dataset = self.fx.manifests.dataset("P7-SYNTH-MARKET-001")
        self.provider = self.fx.providers.resolve("historical.file", "1.0.0")
        self.raw = self.fx.historical.read(self.dataset)
        self.quote = self.fx.pipeline.normalize(self.raw[-1], provider=self.provider, dataset=self.dataset, simulated_now=self.raw[-1].received_at)
        self.now = self.raw[-1].received_at
        self.policy = self.fx.manifests.simulation("P7-SIM-POLICY-001")
        self.simulator = PaperFillSimulator(self.policy)

    def simulate(self, *, intent=None, risk=None, risk_time=None, portfolio=None, portfolio_time=None, quote=None):
        return self.simulator.simulate(intent or paper_intent(now=self.now), trade_plan=SAFE_PLAN, risk_result=risk or risk_result(), risk_evaluated_at=risk_time or self.now, portfolio_result=portfolio or portfolio_result(), portfolio_evaluated_at=portfolio_time or self.now, market_event=quote or self.quote, simulated_now=self.now)

    def test_marketable_limit_creates_local_simulated_fill(self):
        fill = self.simulate()
        self.assertEqual(fill.status, "FILLED")
        self.assertEqual(fill.filled_quantity, 1)
        self.assertEqual(fill.simulation_status, "SIMULATED_ONLY")
        self.assertEqual(fill.broker_transmission_status, "NOT_SENT_TO_BROKER")
        self.assertEqual(fill.execution_status, "NOT_AN_EXECUTION")

    def test_non_marketable_limit_is_rejected(self):
        fill = self.simulate(intent=paper_intent(now=self.now, limit_price=5.50))
        self.assertEqual(fill.status, "REJECTED")
        self.assertEqual(fill.reason, "LIMIT_NOT_MARKETABLE_UNDER_FILL_MODEL")

    def test_partial_fill_obeys_deterministic_size_and_policy(self):
        policy = self.policy.model_copy(update={"partial_fill_ratio": 0.5})
        simulator = PaperFillSimulator(policy)
        intent = paper_intent(now=self.now, quantity=8)
        fill = simulator.simulate(intent, trade_plan=SAFE_PLAN, risk_result=risk_result(), risk_evaluated_at=self.now, portfolio_result=portfolio_result(), portfolio_evaluated_at=self.now, market_event=self.quote, simulated_now=self.now)
        self.assertEqual((fill.status, fill.filled_quantity, fill.remaining_quantity), ("PARTIAL_FILL", 5, 3))

    def test_slippage_fee_tax_and_local_margin_are_explicit(self):
        fill = self.simulate()
        self.assertAlmostEqual(fill.fill_price, 6.003)
        self.assertAlmostEqual(fill.gross_notional, 600.3)
        self.assertAlmostEqual(fill.fees, 0.65)
        self.assertEqual(fill.taxes, 0.0)
        self.assertAlmostEqual(fill.local_margin_estimate, fill.gross_notional)

    def test_risk_veto_blocks_paper_simulation(self):
        fill = self.simulate(risk=risk_result("VETO"))
        self.assertEqual((fill.status, fill.reason), ("REJECTED", "RISK_VETO"))

    def test_expired_risk_result_blocks_paper_simulation(self):
        fill = self.simulate(risk_time=self.now - timedelta(seconds=self.policy.risk_max_age_seconds + 1))
        self.assertEqual((fill.status, fill.reason), ("REJECTED", "RISK_RESULT_EXPIRED"))

    def test_incompatible_portfolio_blocks_paper_simulation(self):
        fill = self.simulate(portfolio=portfolio_result("INCOMPATIBLE"))
        self.assertEqual((fill.status, fill.reason), ("REJECTED", "PORTFOLIO_INCOMPATIBLE"))

    def test_expired_portfolio_result_blocks_paper_simulation(self):
        fill = self.simulate(portfolio_time=self.now - timedelta(seconds=self.policy.portfolio_max_age_seconds + 1))
        self.assertEqual((fill.status, fill.reason), ("REJECTED", "PORTFOLIO_RESULT_EXPIRED"))

    def test_simulated_cancellation_has_no_fill_or_broker_effect(self):
        intent = paper_intent(now=self.now)
        fill = self.simulator.cancel(intent, simulated_now=self.now)
        self.assertEqual(fill.status, "CANCELLED")
        self.assertEqual(fill.filled_quantity, 0)
        self.assertEqual(fill.broker_transmission_status, "NOT_SENT_TO_BROKER")

    def test_shadow_ledger_applies_fill_only_to_simulated_state(self):
        intent = paper_intent(now=self.now)
        fill = self.simulate(intent=intent)
        ledger = ShadowPortfolioLedger(initial_cash=100000)
        event = ledger.append_fill(intent, fill)
        state = ledger.reconstruct(marks={intent.instrument_id: 6.0})
        self.assertIsNotNone(event)
        self.assertEqual(state.positions[intent.instrument_id], 1)
        self.assertAlmostEqual(state.cash, 99399.05)
        self.assertEqual(state.portfolio_state, "SIMULATED")
        self.assertEqual(state.application_status, "PROJECTED_OR_SIMULATED_NOT_APPLIED")

    def test_ledger_hash_chain_and_reconstruction_reconcile(self):
        intent = paper_intent(now=self.now)
        ledger = ShadowPortfolioLedger(initial_cash=100000)
        ledger.append_fill(intent, self.simulate(intent=intent))
        ledger.checkpoint(correlation_id=intent.correlation_id, causation_id=intent.causation_id, simulated_at=self.now)
        self.assertTrue(ledger.verify())
        first = ledger.reconstruct(marks={intent.instrument_id: 6.0})
        second = ShadowPortfolioLedger.verify_reconstruction(ledger.events, initial_cash=100000, marks={intent.instrument_id: 6.0})
        self.assertEqual(first, second)

    def test_tampered_ledger_event_fails_reconciliation(self):
        intent = paper_intent(now=self.now)
        ledger = ShadowPortfolioLedger(initial_cash=100000)
        ledger.append_fill(intent, self.simulate(intent=intent))
        tampered = ledger.events[0].model_copy(update={"cash_delta": 1_000_000.0})
        with self.assertRaises(LedgerReconciliationError):
            ShadowPortfolioLedger.verify_reconstruction((tampered,), initial_cash=100000)

    def test_rejected_paper_intent_does_not_create_ledger_event(self):
        intent = paper_intent(now=self.now, limit_price=5.50)
        ledger = ShadowPortfolioLedger(initial_cash=100000)
        self.assertIsNone(ledger.append_fill(intent, self.simulate(intent=intent)))
        self.assertEqual(ledger.events, ())

    def test_ledger_hash_is_deterministic_for_same_simulation(self):
        intent = paper_intent(now=self.now)
        hashes = []
        for _ in range(2):
            ledger = ShadowPortfolioLedger(initial_cash=100000)
            ledger.append_fill(intent, self.simulate(intent=intent))
            hashes.append(ledger.reconstruct().ledger_hash)
        self.assertEqual(hashes[0], hashes[1])

    def test_simulation_policy_has_no_real_capabilities(self):
        self.assertFalse(self.policy.broker_capability)
        self.assertFalse(self.policy.real_order_capability)
        self.assertFalse(self.policy.real_portfolio_mutation_capability)
        self.assertFalse(self.policy.execution_capability)


if __name__ == "__main__":
    unittest.main()
