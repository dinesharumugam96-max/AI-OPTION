from datetime import UTC, datetime, timedelta
import unittest

from pydantic import ValidationError

from runtime.configuration.loader import ConfigLoader, ConfigurationError
from runtime.schemas.envelope import DataClass, MessageEnvelope, MessageType, TrustClass
from runtime.schemas.results import AgentResult, ResultStatus
from runtime.validation.freshness import validate_freshness


class ConfigurationAndSchemaTests(unittest.TestCase):
    def test_environment_overlay_is_validated(self):
        settings = ConfigLoader().load("test")
        self.assertEqual(settings.environment, "test")
        self.assertEqual(settings.workflows.max_steps, 8)
        self.assertFalse(settings.tools.execution_enabled)

    def test_default_mock_environment_loads_without_yaml_dependency(self):
        settings = ConfigLoader().load()
        self.assertEqual(settings.environment, "mock")
        self.assertEqual(settings.tools.adapter, "mock")

    def test_unknown_environment_is_rejected(self):
        with self.assertRaises(ConfigurationError):
            ConfigLoader().load("production")

    def test_governed_envelope_requires_authority_context(self):
        with self.assertRaises(ValidationError):
            MessageEnvelope(
                message_id="msg_1", message_type=MessageType.REQUEST,
                schema_id="request", schema_version="1.0.0", sender_id="usr_a",
                sender_version="1", recipient_id="AGT-CHIEF-001", originator_id="usr_a",
                tenant_id="tenant_a", correlation_id="corr_1", trust=TrustClass.UNTRUSTED,
                data_classification=DataClass.INTERNAL, payload={"objective": "x"},
            )

    def test_partial_result_must_name_missing_work(self):
        with self.assertRaises(ValidationError):
            AgentResult(result_id="result_1", agent_id="AGT-KNW-001", status=ResultStatus.PARTIAL, output_kind="analysis")

    def test_stale_evidence_is_detected(self):
        result = validate_freshness(datetime.now(UTC) - timedelta(seconds=10), 1)
        self.assertFalse(result.passed)
        self.assertEqual(result.issues[0].code, "STALE")


if __name__ == "__main__":
    unittest.main()
