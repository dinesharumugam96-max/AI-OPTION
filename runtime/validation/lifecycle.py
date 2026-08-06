"""Lifecycle transition guard wrapper."""

from ..schemas.lifecycle import RunState
from ..workflows.state_machine import RunStateMachine
from .base import ValidationOutcome


def validate_transition(source: RunState, target: RunState) -> ValidationOutcome:
    if not RunStateMachine().can_transition(source, target):
        return ValidationOutcome.fail("lifecycle", "INVALID_TRANSITION", f"{source} cannot transition to {target}")
    return ValidationOutcome.pass_("lifecycle", source=source.value, target=target.value)
