"""Completion wording cannot override evidence and result status."""

from ..schemas.results import AgentResult, ResultStatus
from .base import ValidationOutcome


def validate_terminality(result: AgentResult, *, evidence_required: bool = False) -> ValidationOutcome:
    if not result.no_execution:
        return ValidationOutcome.fail("terminality", "FALSE_EXECUTION_CLAIM", "result claims prohibited execution")
    if result.status == ResultStatus.COMPLETE:
        if result.missing:
            return ValidationOutcome.fail("terminality", "MISSING_WORK", "complete result identifies missing work")
        if result.error:
            return ValidationOutcome.fail("terminality", "ERROR_ON_COMPLETE", "complete result carries an error")
        if evidence_required and not result.evidence:
            return ValidationOutcome.fail("terminality", "MISSING_EVIDENCE", "completion requires evidence")
    return ValidationOutcome.pass_("terminality", status=result.status.value)
