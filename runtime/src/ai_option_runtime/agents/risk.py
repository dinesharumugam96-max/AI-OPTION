"""P6-007: versioned-policy, proposal-scoped Risk Decision runtime."""

import json
from hashlib import sha256
from typing import Any

from runtime.schemas.authority import AuthorityClass

from .base import AgentRuntime
from .models import AgentTask


class RiskAgent(AgentRuntime):
    agent_id = "AGT-RSK-001"
    prompt_id = "RISK-PROMPT"
    output_contract = "RSK-OUT-RISK-RESULT"
    error_contract = "RSK-OUT-ERROR"
    cancellation_contract = "RSK-OUT-CANCELLATION"
    required_authority = AuthorityClass.VALIDATE
    operations = frozenset({"validate_risk"})

    def handle(self, task: AgentTask):
        policy = task.payload.get("risk_policy")
        proposal = task.payload.get("proposal")
        if not isinstance(policy, dict) or policy.get("approved") is not True:
            return self.partial(task, {"risk_decision": "NO_DECISION", "reason": "approved Risk Policy unavailable", "breaches": [], "warnings": []}, missing=("approved Risk Policy",))
        if policy.get("tenant_id") not in {None, task.tenant_id}:
            raise PermissionError("Risk Policy tenant mismatch")
        if not isinstance(proposal, dict):
            raise TypeError("proposal must be an object")
        if proposal.get("tenant_id") not in {None, task.tenant_id}:
            raise PermissionError("proposal tenant mismatch")
        declared_hash = proposal.get("proposal_hash")
        if declared_hash:
            protected = {key: value for key, value in proposal.items() if key != "proposal_hash"}
            actual_hash = sha256(json.dumps(protected, sort_keys=True, separators=(",", ":"), default=str).encode()).hexdigest()
            if actual_hash != declared_hash:
                raise ValueError("proposal hash mismatch")
        metrics = proposal.get("risk_metrics")
        limits = policy.get("limits")
        if not isinstance(metrics, dict) or not isinstance(limits, dict) or not limits:
            return self.partial(task, {"risk_decision": "NO_DECISION", "reason": "risk metrics or limits unavailable", "breaches": [], "warnings": []}, missing=("risk metrics and versioned limits",))
        breaches: list[dict[str, Any]] = []
        missing_metrics: list[str] = []
        for metric, rule in limits.items():
            if metric not in metrics:
                missing_metrics.append(metric)
                continue
            if not isinstance(rule, dict):
                raise TypeError(f"limit rule for {metric} must be an object")
            value = float(metrics[metric])
            violated = ("max" in rule and value > float(rule["max"])) or ("min" in rule and value < float(rule["min"]))
            if violated:
                breaches.append({"metric": metric, "value": value, "limit": {key: rule[key] for key in ("min", "max") if key in rule}, "severity": str(rule.get("severity", "review")).casefold(), "rule_id": rule.get("rule_id")})
        if missing_metrics:
            return self.partial(task, {"risk_decision": "NO_DECISION", "proposal_id": proposal.get("proposal_id"), "policy_reference": policy.get("policy_id"), "breaches": breaches, "warnings": []}, missing=tuple(f"risk metric: {name}" for name in sorted(missing_metrics)))
        severities = {str(item["severity"]) for item in breaches}
        policy_warnings = list(proposal.get("warnings", []))
        if "veto" in severities:
            decision = "VETO"
        elif "review" in severities:
            decision = "REVIEW_REQUIRED"
        elif breaches or policy_warnings:
            decision = "PASS_WITH_WARNINGS"
        else:
            decision = "PASS"
        data = {
            "risk_decision": decision,
            "proposal_id": proposal.get("proposal_id"),
            "proposal_version": proposal.get("proposal_version"),
            "policy_reference": policy.get("policy_id"),
            "policy_version": policy.get("version"),
            "evaluated_metrics": metrics,
            "breaches": breaches,
            "warnings": policy_warnings + [f"{item['metric']} breached {item['severity']} limit" for item in breaches if item["severity"] == "warning"],
            "decision_scope": policy.get("scope", {}),
            "override_status": "NO_OVERRIDE_PERFORMED",
            "planning_status": "NOT_PERFORMED",
            "downstream_restrictions": ["Decision applies only to the exact proposal/version/hash", "No strategy selection, trade plan, portfolio approval, or execution permission"],
        }
        warnings = tuple(data["warnings"])
        return self.complete(task, data, warnings=warnings)
