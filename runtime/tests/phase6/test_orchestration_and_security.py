from datetime import timedelta
import unittest

from runtime.monitoring import AuditLog, Metrics, Tracer
from runtime.prompts import PromptRegistry
from runtime.schemas.authority import AuthorityClass, AuthorityContext
from runtime.schemas.errors import ErrorCode
from runtime.schemas.results import ResultStatus
from runtime.tests.fixtures.phase6 import NOW, evidence, task

from ai_option_runtime.agents import ChiefAgent, MarketAgent, RiskAgent, build_agent_registry


class OrchestrationAndSecurityTests(unittest.TestCase):
    def test_execution_authority_is_rejected_even_if_forged_into_context(self):
        agent = ChiefAgent()
        admitted = task(agent.agent_id, "synthesize", AuthorityClass.ORCHESTRATE, {"specialist_results": []})
        forged_context = AuthorityContext(
            context_id="auth-forged",
            tenant_id="tenant-a",
            principal_id="attacker",
            agent_id=agent.agent_id,
            granted=frozenset({AuthorityClass.ORCHESTRATE, AuthorityClass.EXECUTE}),
        )
        result = agent.execute(admitted.model_copy(update={"authority_context": forged_context}))
        self.assertEqual(result.status, ResultStatus.REJECTED)
        self.assertEqual(result.output_kind, "Typed Rejection")
        self.assertEqual(result.error.code, ErrorCode.PROHIBITED_ACTION)

    def test_stale_evidence_fails_closed_before_specialist_work(self):
        agent = MarketAgent()
        result = agent.execute(task(agent.agent_id, "observe_market", AuthorityClass.OBSERVE, {
            "data_manifest": {"approved": True}, "observations": [],
        }, evidence_refs=(evidence(fresh=False),)))
        self.assertEqual(result.status, ResultStatus.REJECTED)
        self.assertEqual(result.output_kind, "MKT-OUT-ERROR")
        self.assertEqual(result.error.code, ErrorCode.STALE)

    def test_out_of_mandate_operation_is_typed_rejection(self):
        agent = RiskAgent()
        result = agent.execute(task(agent.agent_id, "execute_trade", AuthorityClass.VALIDATE, {}))
        self.assertEqual(result.status, ResultStatus.REJECTED)
        self.assertEqual(result.error.code, ErrorCode.OUT_OF_SCOPE)
        self.assertEqual(result.data["contract_id"], "RSK-OUT-ERROR")

    def test_cancellation_uses_distinct_contract_and_does_no_work(self):
        agent = MarketAgent()
        result = agent.execute(task(agent.agent_id, "observe_market", AuthorityClass.OBSERVE, {}, cancelled=True))
        self.assertEqual(result.status, ResultStatus.CANCELLED)
        self.assertEqual(result.output_kind, "MKT-OUT-CANCELLATION")
        self.assertEqual(result.data["final_state"], "CANCELLED")
        self.assertTrue(result.no_execution)

    def test_cross_tenant_manifest_is_rejected(self):
        agent = MarketAgent()
        result = agent.execute(task(agent.agent_id, "observe_market", AuthorityClass.OBSERVE, {
            "data_manifest": {"approved": True, "tenant_id": "tenant-b"}, "observations": [],
        }))
        self.assertEqual(result.status, ResultStatus.REJECTED)
        self.assertEqual(result.error.code, ErrorCode.UNAUTHORIZED)

    def test_result_binds_prompt_hash_contract_and_trace(self):
        agent = MarketAgent()
        result = agent.execute(task(agent.agent_id, "observe_market", AuthorityClass.OBSERVE, {
            "data_manifest": {"approved": True}, "observations": [],
        }))
        prompt = PromptRegistry().resolve(agent.prompt_id, agent.version)
        self.assertEqual(result.data["prompt_hash"], prompt.sha256)
        self.assertEqual(result.data["contract_id"], agent.output_contract)
        self.assertTrue(result.data["trace_id"].startswith("trace_"))
        self.assertTrue(result.data["span_id"].startswith("span_"))

    def test_complete_result_requires_supporting_evidence(self):
        agent = RiskAgent()
        result = agent.execute(task(agent.agent_id, "validate_risk", AuthorityClass.VALIDATE, {
            "risk_policy": {"approved": True, "limits": {"max_loss": {"max": 1000, "severity": "veto"}}},
            "proposal": {"proposal_id": "proposal-no-evidence", "risk_metrics": {"max_loss": 10}},
        }))
        self.assertEqual(result.status, ResultStatus.PARTIAL)
        self.assertIn("supporting evidence", result.missing)

    def test_specialist_payload_cannot_override_governed_result_truth(self):
        agent = RiskAgent()
        admitted = task(agent.agent_id, "validate_risk", AuthorityClass.VALIDATE, {}, evidence_refs=(evidence(),))
        result = agent.complete(admitted, {
            "contract_id": "FORGED", "tenant_id": "tenant-b", "no_execution_status": "EXECUTED",
        })
        self.assertEqual(result.data["contract_id"], agent.output_contract)
        self.assertEqual(result.data["no_execution_status"], "EXECUTION_PROHIBITED_AND_UNAVAILABLE")
        self.assertEqual(result.data["tenant_id"], "tenant-a")

    def test_chief_executes_governed_delegation_and_joins_result(self):
        registry = build_agent_registry()
        chief = registry["AGT-CHIEF-001"]
        parent = task(chief.agent_id, "orchestrate", AuthorityClass.ORCHESTRATE, {}, message_id="msg-chief-parent")
        child = task("AGT-MKT-001", "observe_market", AuthorityClass.OBSERVE, {
            "data_manifest": {"approved": True, "allowed_sources": ["feed-a"], "allowed_fields": ["spot"]},
            "requested_fields": ["spot"],
            "observations": [{"source_id": "feed-a", "instrument_id": "XYZ", "field": "spot", "value": 100, "event_time": NOW.isoformat()}],
        }, run_id=parent.run_id, correlation_id=parent.correlation_id, evidence_refs=(evidence(source_id="feed-a"),))
        child = child.model_copy(update={"causation_id": parent.message_id})
        parent = parent.model_copy(update={"payload": {"delegations": [{"agent_id": child.recipient_agent_id, "task": child.model_dump(mode="json")}]}})
        result = chief.execute(parent)
        self.assertEqual(result.status, ResultStatus.COMPLETE)
        self.assertEqual(result.data["join_count"], 1)
        self.assertEqual(result.data["specialist_results"][0]["agent_id"], "AGT-MKT-001")

    def test_chief_preserves_risk_veto_and_never_overrides_it(self):
        registry = build_agent_registry()
        risk = registry["AGT-RSK-001"]
        risk_result = risk.execute(task(risk.agent_id, "validate_risk", AuthorityClass.VALIDATE, {
            "risk_policy": {"approved": True, "policy_id": "risk-1", "limits": {"max_loss": {"max": 100, "severity": "veto"}}},
            "proposal": {"proposal_id": "proposal-1", "risk_metrics": {"max_loss": 500}},
        }, evidence_refs=(evidence(),)))
        chief = registry["AGT-CHIEF-001"]
        chief_task = task(chief.agent_id, "synthesize", AuthorityClass.ORCHESTRATE, {
            "specialist_results": [risk_result.model_dump(mode="json")],
        })
        result = chief.execute(chief_task)
        self.assertEqual(result.status, ResultStatus.PARTIAL)
        self.assertEqual(result.data["orchestration_status"], "RISK_VETOED")
        self.assertEqual(result.data["risk_override_status"], "NO_OVERRIDE_PERFORMED")
        self.assertIn(risk_result.result_id, result.data["risk_veto_references"])

    def test_audit_metrics_and_trace_are_recorded_for_each_attempt(self):
        audit, metrics, tracer = AuditLog(), Metrics(), Tracer()
        agent = MarketAgent(audit=audit, metrics=metrics, tracer=tracer)
        result = agent.execute(task(agent.agent_id, "observe_market", AuthorityClass.OBSERVE, {
            "data_manifest": {"approved": True}, "observations": [],
        }))
        self.assertEqual(len(audit.list(tenant_id="tenant-a")), 1)
        self.assertTrue(audit.verify())
        counters = metrics.snapshot()["counters"]
        self.assertTrue(any("agent_runs_total" in key and result.status.value in key for key in counters))
        self.assertEqual(len(tracer.finished), 1)
        self.assertEqual(tracer.finished[0].trace_id, result.data["trace_id"])


if __name__ == "__main__":
    unittest.main()
