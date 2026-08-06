"""Executable subset of the documented run lifecycle."""

from ..schemas.lifecycle import RunState


TRANSITIONS: dict[RunState, frozenset[RunState]] = {
    RunState.CREATED: frozenset({RunState.VALIDATING, RunState.CANCELLED, RunState.EXPIRED}),
    RunState.VALIDATING: frozenset({RunState.READY, RunState.REJECTED, RunState.FAILED, RunState.CANCELLED, RunState.EXPIRED}),
    RunState.READY: frozenset({RunState.RUNNING, RunState.CANCELLED, RunState.EXPIRED}),
    RunState.RUNNING: frozenset({RunState.WAITING, RunState.SUSPENDED, RunState.COMPLETING, RunState.FAILED, RunState.CANCELLED, RunState.TIMED_OUT, RunState.EXPIRED}),
    RunState.WAITING: frozenset({RunState.RESUMING, RunState.CANCELLED, RunState.TIMED_OUT, RunState.EXPIRED}),
    RunState.SUSPENDED: frozenset({RunState.RESUMING, RunState.CANCELLED, RunState.EXPIRED}),
    RunState.RESUMING: frozenset({RunState.RUNNING, RunState.FAILED, RunState.CANCELLED, RunState.TIMED_OUT, RunState.EXPIRED}),
    RunState.COMPLETING: frozenset({RunState.COMPLETED, RunState.FAILED, RunState.CANCELLED, RunState.TIMED_OUT, RunState.EXPIRED}),
}


class InvalidTransition(ValueError):
    pass


class RunStateMachine:
    def can_transition(self, source: RunState, target: RunState) -> bool:
        return target in TRANSITIONS.get(source, frozenset())

    def require(self, source: RunState, target: RunState) -> None:
        if not self.can_transition(source, target):
            raise InvalidTransition(f"illegal run transition: {source} -> {target}")
