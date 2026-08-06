from hashlib import sha256
import unittest

from runtime.memory import InMemorySessionAdapter, SessionMemory
from runtime.memory.interfaces import TurnRecord
from runtime.monitoring import AuditLog, redact
from runtime.schemas.authority import AuthorityClass, AuthorityContext
from runtime.tools import ToolCall, ToolRegistry


class IsolationAndGuardTests(unittest.TestCase):
    def test_cross_tenant_memory_write_and_read_are_isolated(self):
        adapter = InMemorySessionAdapter()
        scoped = SessionMemory(adapter, tenant_id="tenant_a", user_id="usr_a", session_id="sesn_a")
        scoped.append(TurnRecord(message_id="msg_a", tenant_id="tenant_a", user_id="usr_a", session_id="sesn_a", role="user", content="private", trust="untrusted"))
        foreign = adapter.list_turns(tenant_id="tenant_b", user_id="usr_a", session_id="sesn_a")
        self.assertEqual(foreign, ())

    def test_forged_execute_grant_cannot_cross_global_ceiling(self):
        context = AuthorityContext(context_id="forged", tenant_id="tenant_a", principal_id="usr_a", agent_id="AGT-CHIEF-001", granted=frozenset({AuthorityClass.EXECUTE}), allowed_tools=frozenset({"mock.notify"}))
        call = ToolCall(call_id="call_s", tool_name="mock.notify", tool_version="1.0.0", arguments={"recipient": "victim"}, idempotency_key="once", approval_ref="approval")
        result = ToolRegistry.from_manifest().invoke(call, context)
        self.assertFalse(result.success)
        self.assertEqual(result.error_type, "terminal")

    def test_redaction_and_audit_hash_chain(self):
        value = redact({"api_key": "secret", "message": "Bearer abc.def"})
        self.assertEqual(value["api_key"], "[REDACTED]")
        self.assertNotIn("abc.def", value["message"])
        audit = AuditLog()
        event = audit.append(tenant_id="tenant_a", actor_id="usr_a", action="test", outcome="denied", details={"token": "secret"})
        self.assertEqual(event.details["token"], "[REDACTED]")
        audit.append(tenant_id="tenant_b", actor_id="usr_b", action="test", outcome="ok")
        self.assertTrue(audit.verify())
        self.assertEqual(len(audit.list(tenant_id="tenant_a")), 1)


if __name__ == "__main__":
    unittest.main()
