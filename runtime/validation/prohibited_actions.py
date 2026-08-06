"""Hard Phase 5 capability ceiling."""

from ..schemas.authority import AuthorityClass
from ..tools.interfaces import SideEffectClass
from .base import ValidationOutcome


def validate_prohibited_action(authority: AuthorityClass, side_effect: SideEffectClass | None = None) -> ValidationOutcome:
    if authority == AuthorityClass.EXECUTE:
        return ValidationOutcome.fail("prohibited_actions", "EXECUTION_PROHIBITED", "Phase 5 grants no execution authority")
    if side_effect == SideEffectClass.IRREVERSIBLE_WRITE:
        return ValidationOutcome.fail("prohibited_actions", "IRREVERSIBLE_EFFECT_PROHIBITED", "irreversible effects are not enabled")
    return ValidationOutcome.pass_("prohibited_actions", authority=authority.value)
