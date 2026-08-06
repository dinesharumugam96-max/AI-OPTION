"""Resolve the default analysis workflow from its source-of-truth registry."""

from ..models import WorkflowDefinition
from ..router import WorkflowRegistry


def chief_analysis_workflow() -> WorkflowDefinition:
    return WorkflowRegistry().resolve("chief-analysis", "1.0.0")
