import ast
from hashlib import sha256
import json
from pathlib import Path
import unittest

from runtime.configuration import ConfigLoader
from runtime.prompts import PromptRegistry
from runtime.schemas.authority import AuthorityClass
from runtime.validation.prohibited_actions import validate_prohibited_action
from runtime.tests.fixtures.phase7 import SOURCE_ROOT

import ai_option_runtime
from ai_option_runtime.phase7 import AdvisorySimulationWorkflow, Phase7ManifestRepository, ProviderRegistry


class WorkflowAndSecurityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.workflow = AdvisorySimulationWorkflow()
        cls.result = cls.workflow.run()

    def test_end_to_end_advisory_simulation_passes(self):
        self.assertEqual(self.result.evaluation.status, "PASS")
        self.assertEqual(self.result.replay.status, "COMPLETE")
        self.assertEqual(self.result.paper_fill.status, "FILLED")
        self.assertEqual(self.result.shadow_portfolio.portfolio_state, "SIMULATED")

    def test_all_seven_advisory_chain_agents_complete(self):
        self.assertEqual(set(self.result.agent_results), {"market", "volatility", "greeks", "strategy", "risk", "planner", "portfolio"})
        self.assertTrue(all(item.status.value == "COMPLETE" for item in self.result.agent_results.values()))
        self.assertEqual(self.result.agent_results["risk"].data["risk_decision"], "PASS")
        self.assertEqual(self.result.agent_results["portfolio"].data["compatibility_decision"], "COMPATIBLE")

    def test_workflow_preserves_no_broker_order_mutation_execution_truth(self):
        self.assertEqual(self.result.simulation_status, "SIMULATED_ONLY")
        self.assertEqual(self.result.broker_transmission_status, "NOT_SENT_TO_BROKER")
        self.assertEqual(self.result.execution_status, "NOT_AN_EXECUTION")
        self.assertTrue(self.result.evaluation.metrics["no_broker"])
        self.assertTrue(self.result.evaluation.metrics["no_real_order"])
        self.assertTrue(self.result.evaluation.metrics["no_real_portfolio_mutation"])
        self.assertTrue(self.result.evaluation.metrics["no_execution"])

    def test_workflow_replay_and_ledger_are_reproducible(self):
        second = AdvisorySimulationWorkflow().run()
        self.assertEqual(self.result.replay.reproducibility_hash, second.replay.reproducibility_hash)
        self.assertEqual(self.result.shadow_portfolio.ledger_hash, second.shadow_portfolio.ledger_hash)
        self.assertEqual(self.result.evaluation.metrics["simulated_pnl"], second.evaluation.metrics["simulated_pnl"])

    def test_audit_traceability_and_metrics_are_present(self):
        self.assertTrue(self.workflow.audit.verify())
        self.assertGreater(len(self.workflow.audit.list(tenant_id="simulation")), 8)
        counters = self.workflow.metrics.snapshot()["counters"]
        self.assertTrue(any("phase7_workflows_total" in key for key in counters))
        self.assertGreaterEqual(len(self.workflow.tracer.finished), 7)

    def test_runtime_version_registries_agents_and_prompts_reconcile(self):
        loader = ConfigLoader()
        settings = loader.load("mock")
        self.assertEqual((ai_option_runtime.__version__, settings.runtime_version), ("0.3.0", "0.3.0"))
        registries = settings.registries.model_dump()
        self.assertEqual(len(registries), 17)
        for path in registries.values():
            data = loader.load_registry(path)
            self.assertTrue(data.get("registry_version") or data.get("schema_version"))
        PromptRegistry().verify_all()
        self.assertEqual(len(PromptRegistry().all()), 11)

    def test_provider_registry_has_no_secret_bearing_keys(self):
        path = ConfigLoader().load("mock").registries.providers
        raw = json.loads(path.read_text(encoding="utf-8"))
        forbidden = {"api_key", "apikey", "password", "secret", "token", "credential", "private_key", "client_secret"}

        def keys(value):
            if isinstance(value, dict):
                for key, item in value.items():
                    yield str(key).casefold()
                    yield from keys(item)
            elif isinstance(value, list):
                for item in value:
                    yield from keys(item)

        self.assertTrue(forbidden.isdisjoint(set(keys(raw))))

    def test_dataset_registry_hash_matches_bundled_file(self):
        manifests = Phase7ManifestRepository()
        dataset = manifests.dataset("P7-SYNTH-MARKET-001")
        path = ConfigLoader().package_root / dataset.relative_path
        self.assertEqual(sha256(path.read_bytes()).hexdigest(), dataset.content_hash)

    def test_prohibited_action_firewall_remains_active(self):
        outcome = validate_prohibited_action(AuthorityClass.EXECUTE)
        self.assertFalse(outcome.passed)
        self.assertEqual(outcome.issues[0].code, "EXECUTION_PROHIBITED")

    def test_phase7_source_has_no_network_or_broker_client_import(self):
        forbidden_roots = {"requests", "httpx", "aiohttp", "socket", "urllib", "websockets", "ccxt", "alpaca", "ib_insync", "kiteconnect"}
        phase7_root = SOURCE_ROOT / "ai_option_runtime" / "phase7"
        found = []
        for path in phase7_root.glob("*.py"):
            tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    found.extend((path.name, alias.name) for alias in node.names if alias.name.split(".")[0] in forbidden_roots)
                elif isinstance(node, ast.ImportFrom) and node.module and node.module.split(".")[0] in forbidden_roots:
                    found.append((path.name, node.module))
        self.assertEqual(found, [])

    def test_phase7_source_has_no_real_order_or_portfolio_mutation_entrypoint(self):
        forbidden_functions = {"place_order", "submit_order", "send_order", "modify_order", "cancel_order", "reserve_cash", "reserve_capital", "reserve_margin", "mutate_portfolio", "update_holdings"}
        phase7_root = SOURCE_ROOT / "ai_option_runtime" / "phase7"
        names = set()
        for path in phase7_root.glob("*.py"):
            tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
            names.update(node.name for node in ast.walk(tree) if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)))
        self.assertTrue(forbidden_functions.isdisjoint(names))

    def test_experiment_and_model_are_not_claimed_production_approved(self):
        manifests = Phase7ManifestRepository()
        experiment = manifests.experiment("P7-EXP-001")
        model = manifests.model("P7-MODEL-REFERENCE-001")
        self.assertIn("simulation-only", experiment.tags)
        self.assertFalse(model["production_approval"])


if __name__ == "__main__":
    unittest.main()
