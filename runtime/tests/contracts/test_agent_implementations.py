from importlib import import_module
from pathlib import Path
import unittest

from runtime.configuration import ConfigLoader
from runtime.tests.fixtures.phase6 import RUNTIME_ROOT

import ai_option_runtime
from ai_option_runtime.agents import AgentRuntime, build_agent_registry


IMPLEMENTATIONS = {
    "AGT-CHIEF-001": ("chief", "ChiefAgent", "Chief_Agent"),
    "AGT-KNW-001": ("knowledge", "KnowledgeAgent", "Knowledge_Agent"),
    "AGT-MKT-001": ("market", "MarketAgent", "Market_Agent"),
    "AGT-STR-001": ("strategy", "StrategyAgent", "Strategy_Agent"),
    "AGT-GRK-001": ("greeks", "GreeksAgent", "Greeks_Agent"),
    "AGT-VOL-001": ("volatility", "VolatilityAgent", "Volatility_Agent"),
    "AGT-RSK-001": ("risk", "RiskAgent", "Risk_Agent"),
    "AGT-PLN-001": ("trade_planner", "TradePlannerAgent", "Trade_Planner_Agent"),
    "AGT-PRT-001": ("portfolio", "PortfolioAgent", "Portfolio_Agent"),
    "AGT-LRN-001": ("learning", "LearningAgent", "Learning_Agent"),
    "AGT-RES-001": ("research", "ResearchAgent", "Research_Agent"),
}


class AgentImplementationContractTests(unittest.TestCase):
    def test_package_and_runtime_manifest_versions_match(self):
        manifest = ConfigLoader().load_registry(RUNTIME_ROOT / "configuration" / "runtime_manifest.yaml")
        self.assertEqual(ai_option_runtime.__version__, manifest["runtime_version"])

    def test_recommended_modules_expose_the_registered_agent_identity(self):
        registry = build_agent_registry()
        for agent_id, (module_name, class_name, _) in IMPLEMENTATIONS.items():
            with self.subTest(agent_id=agent_id):
                module = import_module(f"ai_option_runtime.agents.{module_name}")
                implementation = getattr(module, class_name)
                self.assertTrue(issubclass(implementation, AgentRuntime))
                self.assertEqual(implementation.agent_id, agent_id)
                self.assertIsInstance(registry[agent_id], implementation)

    def test_each_implementation_is_bound_to_its_registry_output_contract(self):
        config = ConfigLoader().load_registry(RUNTIME_ROOT / "configuration" / "agent_registry.yaml")
        registered = {item["agent_id"]: item for item in config["agents"]}
        for agent_id, runtime in build_agent_registry().items():
            with self.subTest(agent_id=agent_id):
                self.assertIn(runtime.output_contract, registered[agent_id]["outputs"])
                self.assertIn(runtime.error_contract, registered[agent_id]["outputs"])
                self.assertIn(runtime.cancellation_contract, registered[agent_id]["outputs"])
                self.assertNotIn("execute", runtime.operations)

    def test_prompt_patch_versions_are_explicitly_bound(self):
        registry = build_agent_registry()
        self.assertEqual(registry["AGT-PRT-001"].prompt_version, "0.1.1")
        self.assertEqual(registry["AGT-RES-001"].prompt_version, "0.1.1")
        self.assertTrue(
            all(
                runtime.prompt_version == "0.1.0"
                for agent_id, runtime in registry.items()
                if agent_id not in {"AGT-PRT-001", "AGT-RES-001"}
            )
        )

    def test_design_sources_exist_for_every_implementation(self):
        repository_root = Path(__file__).resolve().parents[3]
        for agent_id, (_, _, design_folder) in IMPLEMENTATIONS.items():
            with self.subTest(agent_id=agent_id):
                folder = repository_root / "agents" / design_folder
                self.assertTrue((folder / "AGENT_SPEC.md").is_file())
                self.assertTrue((folder / "SYSTEM_PROMPT.md").is_file())
                self.assertTrue((folder / "TEST_CASES.md").is_file())


if __name__ == "__main__":
    unittest.main()
