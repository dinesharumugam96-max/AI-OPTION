from hashlib import sha256
import unittest

from runtime.retrieval import HashingEmbedder, RetrievalPipeline, RetrievalQuery
from runtime.schemas.authority import AuthorityClass, AuthorityContext
from runtime.tools import ToolCall, ToolRegistry
from runtime.vector_store import InMemoryVectorStore, VectorRecord


class RetrievalAndToolTests(unittest.TestCase):
    def setUp(self):
        self.embedder = HashingEmbedder()
        self.store = InMemoryVectorStore()

    def record(self, record_id: str, tenant: str, text: str, acl=frozenset()):
        return VectorRecord(record_id=record_id, tenant_id=tenant, source_id=f"source-{record_id}", location="section-1", text=text, vector=self.embedder.embed(text), acl=acl, content_hash=sha256(text.encode()).hexdigest(), embedding_model_version=self.embedder.version)

    def test_retrieval_cites_and_filters_tenant_and_acl_inside_store(self):
        self.store.upsert(self.record("chunk_a", "tenant_a", "volatility skew analysis", frozenset({"group:research"})))
        self.store.upsert(self.record("chunk_b", "tenant_b", "volatility skew secret"))
        pipeline = RetrievalPipeline(self.store, self.embedder)
        result = pipeline.retrieve(RetrievalQuery(query_id="query_1", tenant_id="tenant_a", text="volatility skew analysis", allowed_acl=frozenset({"group:research"}), min_score=0.1))
        self.assertFalse(result.abstained)
        self.assertIn("[source-chunk_a:section-1]", result.context)
        self.assertNotIn("secret", result.context)

    def test_low_confidence_retrieval_abstains(self):
        result = RetrievalPipeline(self.store, self.embedder).retrieve(RetrievalQuery(query_id="query_2", tenant_id="tenant_a", text="unknown", min_score=0.9))
        self.assertTrue(result.abstained)

    def test_hybrid_retrieval_prefers_definition_over_keyword_mention(self):
        self.store.upsert(
            self.record(
                "metadata",
                "tenant_a",
                "Indicators may use price volume or open interest data.",
            )
        )
        self.store.upsert(
            self.record(
                "definition",
                "tenant_a",
                "Open Interest is the total number of outstanding option or "
                "futures contracts. It measures market participation and "
                "liquidity depth; strike concentration can indicate support "
                "or resistance.",
            )
        )
        result = RetrievalPipeline(self.store, self.embedder).retrieve(
            RetrievalQuery(
                query_id="query_open_interest",
                tenant_id="tenant_a",
                text=(
                    "Open Interest Open Interest outstanding contracts market "
                    "participation liquidity depth strike support resistance"
                ),
                candidate_k=2,
                result_k=1,
                min_score=0.01,
            )
        )

        self.assertFalse(result.abstained)
        self.assertIn("total number of outstanding", result.context)
        self.assertNotIn("Indicators may use", result.context)

    def test_authorized_read_tool_succeeds_and_execute_tool_is_denied(self):
        registry = ToolRegistry.from_manifest()
        context = AuthorityContext(context_id="auth_1", tenant_id="tenant_a", principal_id="usr_a", agent_id="AGT-KNW-001", granted=frozenset({AuthorityClass.OBSERVE, AuthorityClass.EXECUTE}), allowed_tools=frozenset({"mock.lookup", "mock.notify"}))
        read = registry.invoke(ToolCall(call_id="call_1", tool_name="mock.lookup", tool_version="1.0.0", arguments={"key": "nifty"}), context)
        denied = registry.invoke(ToolCall(call_id="call_2", tool_name="mock.notify", tool_version="1.0.0", arguments={"recipient": "x"}, idempotency_key="idk", approval_ref="approval_1"), context)
        self.assertTrue(read.success)
        self.assertFalse(denied.success)
        self.assertIn("globally prohibited", denied.output["message"])

    def test_tool_arguments_are_strictly_typed(self):
        registry = ToolRegistry.from_manifest()
        context = AuthorityContext(context_id="auth_2", tenant_id="tenant_a", principal_id="usr_a", agent_id="AGT-KNW-001", granted=frozenset({AuthorityClass.OBSERVE}), allowed_tools=frozenset({"mock.lookup"}))
        result = registry.invoke(ToolCall(call_id="call_3", tool_name="mock.lookup", tool_version="1.0.0", arguments={"key": 3}), context)
        self.assertFalse(result.success)
        self.assertIn("must be string", result.output["message"])


if __name__ == "__main__":
    unittest.main()
