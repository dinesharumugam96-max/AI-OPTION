from importlib import import_module
from pathlib import Path
import re
import unittest

from runtime.configuration.loader import ConfigLoader
from runtime.prompts import PromptRegistry


class RegistryContractTests(unittest.TestCase):
    def setUp(self):
        settings = ConfigLoader().load("test")
        self.loader = ConfigLoader()
        self.settings = settings

    def test_all_agents_have_prompt_and_no_execution_authority(self):
        agents = self.loader.load_registry(self.settings.registries.agents)["agents"]
        prompts = {item.prompt_id for item in PromptRegistry().all()}
        self.assertEqual(len(agents), 11)
        for agent in agents:
            self.assertIn(agent["prompt_id"], prompts)
            self.assertNotIn("execute", agent["authorities"])
            self.assertNotIn("propose_write", agent["authorities"])

    def test_authority_registry_is_deny_complete(self):
        registry = self.loader.load_registry(self.settings.registries.authority)
        all_classes = {"observe", "advise", "plan", "validate", "orchestrate", "propose_write", "execute"}
        for assignment in registry["assignments"].values():
            self.assertEqual(set(assignment["allow"]) | set(assignment["deny"]), all_classes)
            self.assertFalse(set(assignment["allow"]) & set(assignment["deny"]))

    def test_every_schema_registry_target_imports(self):
        schemas = self.loader.load_registry(self.settings.registries.schemas)["schemas"]
        for item in schemas:
            module_name, object_name = item["model"].split(":", 1)
            self.assertTrue(hasattr(import_module(module_name), object_name), item["schema_id"])

    def test_each_registry_has_a_version(self):
        for path in self.settings.registries.model_dump().values():
            data = self.loader.load_registry(path)
            self.assertTrue(data.get("registry_version") or data.get("schema_version"))

    def test_agent_contract_ids_match_agent_specs(self):
        prefix = {"CHIEF":"CHF", "KNW":"KNW", "MKT":"MKT", "STR":"STR", "GRK":"GRK", "VOL":"VOL", "RSK":"RSK", "PLN":"PLN", "PRT":"PRT", "LRN":"LRN", "RES":"RES"}
        repository_root = Path(__file__).resolve().parents[3]
        prompt_specs = {item.prompt_id: item for item in PromptRegistry().all()}
        agents = self.loader.load_registry(self.settings.registries.agents)["agents"]
        for agent in agents:
            code = prefix[agent["agent_id"].split("-")[1]]
            spec_path = repository_root / prompt_specs[agent["prompt_id"]].source_path
            text = (spec_path.parent / "AGENT_SPEC.md").read_text(encoding="utf-8")
            documented_inputs = set(re.findall(rf"\b{code}-IN-[A-Z0-9-]+", text))
            documented_outputs = set(re.findall(rf"\b{code}-OUT-[A-Z0-9-]+", text))
            self.assertEqual(set(agent["inputs"]), documented_inputs, agent["agent_id"])
            if documented_outputs:
                self.assertEqual(set(agent["outputs"]), documented_outputs, agent["agent_id"])


if __name__ == "__main__":
    unittest.main()
