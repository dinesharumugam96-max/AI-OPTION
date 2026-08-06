"""Session facade that binds every operation to one authenticated scope."""

from .interfaces import MemoryAdapter, TurnRecord


class SessionMemory:
    def __init__(self, adapter: MemoryAdapter, *, tenant_id: str, user_id: str, session_id: str) -> None:
        if not all((tenant_id, user_id, session_id)):
            raise ValueError("complete memory scope is required")
        self._adapter = adapter
        self.tenant_id = tenant_id
        self.user_id = user_id
        self.session_id = session_id

    def append(self, turn: TurnRecord) -> None:
        expected = (self.tenant_id, self.user_id, self.session_id)
        actual = (turn.tenant_id, turn.user_id, turn.session_id)
        if actual != expected:
            raise PermissionError("cross-scope memory write denied")
        self._adapter.append_turn(turn)

    def turns(self) -> tuple[TurnRecord, ...]:
        return self._adapter.list_turns(tenant_id=self.tenant_id, user_id=self.user_id, session_id=self.session_id)

    def clear(self) -> int:
        return self._adapter.delete_session(tenant_id=self.tenant_id, user_id=self.user_id, session_id=self.session_id)
