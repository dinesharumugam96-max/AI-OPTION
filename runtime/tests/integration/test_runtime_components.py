from hashlib import sha256
import unittest

from runtime.configuration import load_runtime_settings
from runtime.prompts import PromptRegistry, PromptRenderer
from runtime.retrieval import HashingEmbedder, RetrievalPipeline, RetrievalQuery
from runtime.schemas.authority import AuthorityClass, AuthorityContext
from runtime.tools import ToolCall, ToolRegistry
from runtime.validation import ValidatorRegistry
from runtime.vector_store import InMemoryVectorStore, VectorRecord


class RuntimeIntegrationTests(unittest.TestCase):
    def test_configuration_prompt_tool_retrieval_and_validators_compose(self):
        settings = load_runtime_settings("test")
        prompts = PromptRegistry()
        rendered = PromptRenderer(prompts).render("KNOWLEDGE-PROMPT", query="What is gamma?")
        self.assertEqual(rendered.prompt_version, "0.1.0")

        context = AuthorityContext(context_id="auth_i", tenant_id="tenant_i", principal_id="usr_i", agent_id="AGT-KNW-001", granted=frozenset({AuthorityClass.OBSERVE}), allowed_tools=frozenset({"mock.lookup"}))
        observation = ToolRegistry.from_manifest(settings.registries.tools).invoke(ToolCall(call_id="call_i", tool_name="mock.lookup", tool_version="1.0.0", arguments={"key": "gamma"}), context)
        self.assertTrue(observation.success)

        embedder = HashingEmbedder()
        store = InMemoryVectorStore()
        text = "Gamma measures how delta changes as the underlying moves."
        store.upsert(VectorRecord(record_id="chunk_i", tenant_id="tenant_i", source_id="greeks", location="gamma", text=text, vector=embedder.embed(text), content_hash=sha256(text.encode()).hexdigest(), embedding_model_version=embedder.version))
        retrieval = RetrievalPipeline(store, embedder).retrieve(RetrievalQuery(query_id="query_i", tenant_id="tenant_i", text="gamma delta changes", min_score=0.01))
        self.assertFalse(retrieval.abstained)
        self.assertTrue(ValidatorRegistry().run("scope", expected_tenant_id="tenant_i", tenant_ids=[item.provenance.source_id and "tenant_i" for item in retrieval.evidence]).passed)


if __name__ == "__main__":
    unittest.main()
