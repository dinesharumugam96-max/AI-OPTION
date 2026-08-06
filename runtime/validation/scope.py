"""Tenant scope must agree across all participating records."""

from collections.abc import Iterable
from .base import ValidationOutcome


def validate_scope(expected_tenant_id: str, tenant_ids: Iterable[str]) -> ValidationOutcome:
    observed = tuple(tenant_ids)
    if not expected_tenant_id or any(value != expected_tenant_id for value in observed):
        return ValidationOutcome.fail("scope", "CROSS_TENANT", "one or more records fall outside the expected tenant")
    return ValidationOutcome.pass_("scope", tenant_id=expected_tenant_id, record_count=len(observed))
