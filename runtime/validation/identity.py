"""Authenticated identity and message-emitter checks."""

from ..schemas.envelope import MessageEnvelope
from ..schemas.identity import PrincipalIdentity
from .base import ValidationOutcome


def validate_identity(envelope: MessageEnvelope, principal: PrincipalIdentity) -> ValidationOutcome:
    key = "identity"
    if envelope.sender_id != principal.principal_id:
        return ValidationOutcome.fail(key, "SENDER_MISMATCH", "envelope sender does not match authenticated principal", "sender_id")
    if envelope.tenant_id != principal.tenant_id:
        return ValidationOutcome.fail(key, "TENANT_MISMATCH", "principal and message tenant differ", "tenant_id")
    return ValidationOutcome.pass_(key, principal_id=principal.principal_id)
