from datetime import timedelta
import unittest

from runtime.schemas.authority import AuthorityClass
from runtime.schemas.phase7 import MarketQuality
from runtime.tests.fixtures.phase7 import components, rehashed

from ai_option_runtime.phase7.market_data import MarketEvidenceError
from ai_option_runtime.phase7.providers import MockCarryProvider, ProviderAdmissionError, ProviderDataError
from ai_option_runtime.phase7.reference_data import ReferenceDataError


class ProviderReferenceMarketTests(unittest.TestCase):
    def setUp(self):
        self.fx = components()
        self.dataset = self.fx.manifests.dataset("P7-SYNTH-MARKET-001")
        self.provider = self.fx.providers.resolve("historical.file", "1.0.0")
        self.raw = self.fx.historical.read(self.dataset)

    def test_two_offline_providers_are_admitted_with_zero_dangerous_capability(self):
        providers = self.fx.providers.all()
        self.assertEqual(len(providers), 2)
        self.assertEqual({item.provider_id for item in providers}, {"historical.file", "carry.mock"})
        for item in providers:
            self.assertFalse(item.network_permission)
            self.assertFalse(item.persistent_write_capability)
            self.assertFalse(item.broker_capability)
            self.assertFalse(item.order_capability)
            self.assertFalse(item.execution_capability)

    def test_unknown_provider_fails_closed(self):
        with self.assertRaises(ProviderAdmissionError):
            self.fx.providers.resolve("unknown.provider", "1.0.0")

    def test_provider_agent_and_authority_are_exact(self):
        with self.assertRaises(ProviderAdmissionError):
            self.fx.providers.admit("historical.file", "1.0.0", capability="historical_market_data", agent_id="AGT-RSK-001", authority=AuthorityClass.OBSERVE)
        with self.assertRaises(ProviderAdmissionError):
            self.fx.providers.admit("historical.file", "1.0.0", capability="historical_market_data", agent_id="AGT-MKT-001", authority=AuthorityClass.ADVISE)

    def test_historical_file_is_hash_bound_and_yields_immutable_evidence(self):
        self.assertEqual(len(self.raw), 8)
        self.assertEqual(self.raw[0].dataset_hash, self.dataset.content_hash)
        self.assertEqual(len({item.raw_hash for item in self.raw}), 8)
        with self.assertRaises(Exception):
            self.raw[0].sequence = 99

    def test_changed_dataset_hash_is_rejected(self):
        changed = self.dataset.model_copy(update={"content_hash": "f" * 64})
        with self.assertRaises(ProviderDataError):
            self.fx.historical.read(changed)

    def test_reference_versions_and_cross_links_resolve(self):
        now = self.raw[-1].received_at
        contract = self.fx.references.contract("CON-XYZ-C100", version="1.0.0", as_of=now)
        instrument = self.fx.references.instrument(contract.instrument_id, version="1.0.0", as_of=now)
        underlying = self.fx.references.instrument(contract.underlying_id, version="1.0.0", as_of=now)
        self.assertEqual((instrument.venue, underlying.venue), (contract.venue, contract.venue))
        self.assertEqual(contract.session_id, "XTEST-DAY")

    def test_wrong_or_stale_reference_version_fails_closed(self):
        with self.assertRaises(ReferenceDataError):
            self.fx.references.instrument("INST-XYZ", version="2.0.0", as_of=self.raw[0].event_time)
        with self.assertRaises(ReferenceDataError):
            self.fx.references.contract("CON-XYZ-C100", version="1.0.0", as_of=self.raw[0].event_time.replace(year=2027))

    def test_calendar_session_and_expiry_use_simulated_time(self):
        now = self.raw[0].event_time
        self.assertTrue(self.fx.calendar.is_open("XTEST", "XTEST-DAY", version="1.0.0", at=now))
        weekend = now + timedelta(days=5)
        self.assertFalse(self.fx.calendar.is_open("XTEST", "XTEST-DAY", version="1.0.0", at=weekend))
        contract = self.fx.references.contract("CON-XYZ-C100", version="1.0.0", as_of=now)
        self.assertGreater(self.fx.calendar.time_to_expiry_years(contract, as_of=now), 0)

    def test_market_evidence_normalizes_at_event_replay_time(self):
        event = self.fx.pipeline.normalize(self.raw[0], provider=self.provider, dataset=self.dataset, simulated_now=self.raw[0].received_at)
        self.assertEqual(event.quality, MarketQuality.GOOD)
        self.assertEqual(event.values["close"], 100.0)
        self.assertEqual(event.raw_hash, self.raw[0].raw_hash)

    def test_stale_market_evidence_is_qualified_not_silently_current(self):
        event = self.fx.pipeline.normalize(self.raw[0], provider=self.provider, dataset=self.dataset, simulated_now=self.raw[0].received_at + timedelta(minutes=10))
        self.assertEqual(event.quality, MarketQuality.QUALIFIED)
        self.assertIn("STALE", event.issues)

    def test_malformed_crossed_quote_is_typed_rejection(self):
        quote = rehashed(self.raw[-1], payload={"bid": 7.0, "ask": 6.0, "bid_size": 1, "ask_size": 1})
        with self.assertRaises(MarketEvidenceError) as caught:
            self.fx.pipeline.normalize(quote, provider=self.provider, dataset=self.dataset, simulated_now=quote.received_at)
        self.assertEqual(caught.exception.code, "CROSSED_OR_INVALID_QUOTE")

    def test_future_evidence_triggers_no_lookahead_rejection(self):
        event = self.raw[0]
        with self.assertRaises(MarketEvidenceError) as caught:
            self.fx.pipeline.normalize(event, provider=self.provider, dataset=self.dataset, simulated_now=event.received_at - timedelta(seconds=1))
        self.assertEqual(caught.exception.code, "LOOKAHEAD")

    def test_mock_carry_provider_is_deterministic_and_authority_bound(self):
        provider = MockCarryProvider(self.fx.providers)
        first = provider.snapshot("INST-XYZ", as_of=self.raw[0].event_time)
        second = provider.snapshot("INST-XYZ", as_of=self.raw[0].event_time)
        self.assertEqual(first, second)
        with self.assertRaises(ProviderAdmissionError):
            provider.snapshot("INST-XYZ", as_of=self.raw[0].event_time, authority=AuthorityClass.ADVISE)


if __name__ == "__main__":
    unittest.main()
