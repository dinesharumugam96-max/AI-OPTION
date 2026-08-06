"""Tool authority validator wrapper."""

from ..schemas.authority import AuthorityContext
from ..tools.authority_filter import AuthorityFilter
from ..tools.interfaces import ToolDescriptor
from .base import ValidationOutcome


def validate_authority(context: AuthorityContext, tool: ToolDescriptor, authority_filter: AuthorityFilter | None = None) -> ValidationOutcome:
    decision = (authority_filter or AuthorityFilter()).decide(context, tool)
    if not decision.allowed:
        return ValidationOutcome.fail("authority", "UNAUTHORIZED", decision.reason)
    return ValidationOutcome.pass_("authority", policy_version=decision.policy_version)
