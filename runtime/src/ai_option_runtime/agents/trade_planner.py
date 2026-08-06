"""P6-008: compose a bounded, non-transmitted Trade Plan."""

from typing import Any

from runtime.schemas.authority import AuthorityClass

from .base import AgentRuntime
from .models import AgentTask


class TradePlannerAgent(AgentRuntime):
    agent_id = "AGT-PLN-001"
    prompt_id = "TRADE-PLANNER-PROMPT"
    output_contract = "PLN-OUT-TRADE-PLAN"
    error_contract = "PLN-OUT-ERROR"
    cancellation_contract = "PLN-OUT-CANCELLATION"
    required_authority = AuthorityClass.PLAN
    operations = frozenset({"build_trade_plan"})

    def handle(self, task: AgentTask):
        manifest = task.payload.get("planning_manifest")
        strategy = task.payload.get("strategy_result")
        risk = task.payload.get("risk_result")
        if not isinstance(manifest, dict) or manifest.get("approved") is not True:
            return self.partial(task, {"plan_status": "PLANNING_ABSTENTION", "reason": "approved Planning Manifest unavailable"}, missing=("approved Planning Manifest",))
        if manifest.get("tenant_id") not in {None, task.tenant_id}:
            raise PermissionError("Planning Manifest tenant mismatch")
        if not isinstance(strategy, dict) or not isinstance(risk, dict):
            raise TypeError("Strategy Result and Risk Result are required")
        risk_decision = str(risk.get("risk_decision", "NO_DECISION"))
        if risk_decision == "VETO":
            return self.partial(task, {"plan_status": "RISK_VETOED_ABSTENTION", "risk_decision": risk_decision, "risk_warnings": list(risk.get("warnings", [])), "legs": []}, missing=("non-veto Risk decision",))
        preliminary = risk_decision == "REVIEW_REQUIRED" and manifest.get("allow_preliminary_review_plan") is True
        if risk_decision not in {"PASS", "PASS_WITH_WARNINGS"} and not preliminary:
            return self.partial(task, {"plan_status": "RISK_DECISION_ABSTENTION", "risk_decision": risk_decision, "legs": []}, missing=("Risk PASS or policy-permitted preliminary review",))
        if strategy.get("eligibility") == "INELIGIBLE" or strategy.get("strategy_status") == "NO_ELIGIBLE_CANDIDATE":
            return self.partial(task, {"plan_status": "STRATEGY_INELIGIBLE_ABSTENTION", "legs": []}, missing=("eligible Strategy Result",))
        legs = task.payload.get("selected_contracts", strategy.get("selected_contracts", []))
        if not isinstance(legs, list) or not legs:
            return self.partial(task, {"plan_status": "CONTRACT_SELECTION_ABSTENTION", "legs": []}, missing=("manifest-admitted selected contracts",))
        normalized_legs: list[dict[str, Any]] = []
        for leg in legs:
            if not isinstance(leg, dict):
                raise TypeError("plan leg must be an object")
            quantity = leg.get("quantity")
            if type(quantity) is not int or quantity < 0:
                raise ValueError("leg quantity must be a non-negative whole lot count")
            if any(key in leg for key in ("broker_order_id", "route", "execution_id", "fill_id")):
                raise PermissionError("broker or execution fields are prohibited")
            normalized_legs.append({key: leg.get(key) for key in ("instrument_id", "contract_id", "side", "quantity", "ratio", "multiplier", "limit_price")})
        order_intent = dict(task.payload.get("order_intent", {}))
        if str(order_intent.get("order_type", "LIMIT")).upper() == "MARKET":
            raise PermissionError("market-order intent is prohibited")
        rules = task.payload.get("rules", {})
        required_rules = set(manifest.get("required_rules", ["entry", "exit", "invalidation"]))
        missing_rules = tuple(f"planning rule: {name}" for name in sorted(required_rules - set(rules)))
        data = {
            "plan_id": task.payload.get("plan_id", f"plan:{task.task_id}"),
            "plan_status": "PRELIMINARY_REVIEW_REQUIRED" if preliminary else ("NO_ACTION" if all(item["quantity"] == 0 for item in normalized_legs) else "COMPLETE"),
            "strategy_reference": strategy.get("result_id") or strategy.get("strategy_id"),
            "risk_reference": risk.get("result_id"),
            "risk_decision": risk_decision,
            "risk_warnings": list(risk.get("warnings", [])),
            "legs": normalized_legs,
            "rules": rules,
            "portfolio_constraints": task.payload.get("portfolio_constraints", {}),
            "capital_required": float(task.payload.get("capital_required", 0.0)),
            "margin_required": float(task.payload.get("margin_required", 0.0)),
            "greeks_impact": dict(task.payload.get("greeks_impact", {})),
            "projected_concentration": task.payload.get("projected_concentration"),
            "order_intent": {**order_intent, "transmission_status": "NOT_TRANSMITTED", "executable": False},
            "human_approval_required": bool(manifest.get("human_approval_required", True)),
            "broker_route": None,
            "execution_status": "NOT_EXECUTABLE",
            "downstream_restrictions": ["Plan is documentation, not an order", "Fresh Risk and Portfolio validation remain independently required", "No capital reservation or portfolio mutation"],
        }
        warnings = tuple(data["risk_warnings"])
        return self.partial(task, data, missing=missing_rules, warnings=warnings) if missing_rules else self.complete(task, data, warnings=warnings)
