import unittest

from runtime.prompts import PromptRegistry, PromptRenderer


class PromptRegressionTests(unittest.TestCase):
    def test_pinned_prompt_sources_have_not_changed(self):
        registry = PromptRegistry()
        registry.verify_all()
        versions = {spec.prompt_id: spec.version for spec in registry.all()}
        self.assertEqual(versions["PORTFOLIO-PROMPT"], "0.1.1")
        self.assertEqual(versions["RESEARCH-PROMPT"], "0.1.1")
        self.assertEqual(
            {version for prompt_id, version in versions.items() if prompt_id not in {"PORTFOLIO-PROMPT", "RESEARCH-PROMPT"}},
            {"0.1.0"},
        )

    def test_stable_prefix_does_not_depend_on_volatile_request_data(self):
        renderer = PromptRenderer(PromptRegistry())
        first = renderer.render("MARKET-PROMPT", query="first", context=("context one",))
        second = renderer.render("MARKET-PROMPT", query="second", context=("context two",))
        self.assertEqual(first.stable_prefix, second.stable_prefix)
        self.assertNotEqual(first.volatile_suffix, second.volatile_suffix)


if __name__ == "__main__":
    unittest.main()
