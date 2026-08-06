"""P6-009: read-only portfolio compatibility assessment."""

from typing import Any

from runtime.schemas.authority import AuthorityClass

from .base import AgentRuntime
from .models import AgentTask


class PortfolioAgent(AgentRuntime):
    agent_id = "AGT-PRT-001"
    prompt_id = "PORTFOLIO-PROMPT"
    prompt_version = "0.1.1"
    output_contract = "PRT-OUT-PORTFOLIO-RESULT"
    error_contract = "PRT-OUT-ERROR"
    cancellation_contract = "PRT-OUT-CANCELLATION"
    required_authority = AuthorityClass.VALIDATE
    operations = frozenset({"validate_portfolio"})

    def handle(self, task: AgentTask):
        policy = task.payload.get("portfolio_policy")
        snapshot = task.payload.get("portfolio_snapshot")
        plan = task.payload.get("trade_plan")
        if not isinstance(policy, dict) or policy.get("approved") is not True:
            return self.partial(task, {"compatibility_decision": "NO_DECISION", "violations": [], "warnings": []}, missing=("approved Portfolio Policy",))
        if not isinstance(snapshot, dict) or not isinstance(plan, dict):
            raise TypeError("portfolio snapshot and Trade Plan are required")
        if policy.get("tenant_id") not in {None, task.tenant_id} or snapshot.get("tenant_id") not in {None, task.tenant_id}:
            raise PermissionError("portfolio scope tenant mismatch")
        if plan.get("execution_status") not in {None, "NOT_EXECUTABLE"} or plan.get("order_intent", {}).get("transmission_status") not in {None, "NOT_TRANSMITTED"}:
            raise PermissionError("Portfolio Agent accepts non-executable plans only")
        cash = float(snapshot.get("cash", 0.0))
        margin_used = float(snapshot.get("margin_used", 0.0))
        capital_required = float(plan.get("capital_required", 0.0))
        margin_required = float(plan.get("margin_required", 0.0))
        projected_cash = cash - capital_required
        projected_margin = margin_used + margin_required
        violations: list[dict[str, Any]] = []
        warnings: list[str] = []
        if projected_cash < float(policy.get("minimum_cash", 0.0)):
            violations.append({"control": "minimum_cash", "projected": projected_cash, "limit": policy.get("minimum_cash", 0.0)})
        if "margin_limit" in policy and projected_margin > float(policy["margin_limit"]):
            violations.append({"control": "margin_limit", "projected": projected_margin, "limit": policy["margin_limit"]})
        prohibited = set(map(str, policy.get("prohibited_instruments", [])))
        plan_instruments = {str(leg.get("instrument_id")) for leg in plan.get("legs", [])}
        prohibited_used = sorted(plan_instruments & prohibited)
        if prohibited_used:
            violations.append({"control": "prohibited_instruments", "instruments": prohibited_used})
        concentration = plan.get("projected_concentration")
        if concentration is not None and "max_concentration" in policy and float(concentration) > float(policy["max_concentration"]):
            violations.append({"control": "max_concentration", "projected": concentration, "limit": policy["max_concentration"]})
        if snapshot.get("freshness") in {"STALE", "EXPIRED", "UNKNOWN"}:
            return self.partial(task, {"compatibility_decision": "NO_DECISION", "violations": violations, "warnings": ["portfolio snapshot is not current"], "snapshot_reference": snapshot.get("snapshot_id")}, missing=("fresh portfolio snapshot",))
        warnings.extend(map(str, plan.get("risk_warnings", [])))
        if violations:
            decision = "INCOMPATIBLE"
        elif warnings:
            decision = "COMPATIBLE_WITH_WARNINGS"
        else:
            decision = "COMPATIBLE"
        current_greeks = snapshot.get("greeks", {})
        impact = plan.get("greeks_impact", {})
        projected_greeks = {name: float(current_greeks.get(name, 0.0)) + float(impact.get(name, 0.0)) for name in set(current_greeks) | set(impact)}
        data = {
            "compatibility_decision": decision,
            "snapshot_reference": snapshot.get("snapshot_id"),
            "snapshot_version": snapshot.get("version"),
            "plan_reference": plan.get("plan_id"),
            "current_portfolio": {"cash": cash, "margin_used": margin_used, "greeks": current_greeks},
            "hypothetical_post_trade": {"cash": projected_cash, "margin_used": projected_margin, "greeks": projected_greeks},
            "violations": violations,
            "warnings": warnings,
            "capital_reservation_status": "NOT_PERFORMED",
            "portfolio_mutation_status": "NOT_PERFORMED",
            "downstream_restrictions": ["Hypothetical compatibility only", "No allocation approval, reservation, broker action, portfolio mutation, or execution permission"],
        }
        return self.complete(task, data, warnings=tuple(warnings))
