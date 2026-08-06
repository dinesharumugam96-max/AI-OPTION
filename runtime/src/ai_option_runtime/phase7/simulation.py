"""Local paper-intent acceptance and deterministic fill simulation."""

from __future__ import annotations

from datetime import datetime, timedelta

from runtime.monitoring import AuditLog
from runtime.schemas.identity import new_id
from runtime.schemas.phase7 import NormalizedMarketEvent, PaperFill, PaperOrderIntent, SimulationPolicy
from runtime.schemas.results import AgentResult, ResultStatus


class SimulationGateError(ValueError):
    pass


def _result_parts(result: AgentResult | dict) -> tuple[str, str, dict]:
    if isinstance(result, AgentResult):
        return result.result_id, result.status.value, result.data
    if not isinstance(result, dict):
        raise TypeError("governed agent result is required")
    data = result.get("data", result)
    return str(result.get("result_id") or data.get("result_id") or "UNKNOWN"), str(result.get("status", "COMPLETE")), dict(data)


class PaperFillSimulator:
    def __init__(self, policy: SimulationPolicy, *, audit: AuditLog | None = None) -> None:
        self.policy = policy
        self.audit = audit or AuditLog()
        if any((policy.broker_capability, policy.real_order_capability, policy.real_portfolio_mutation_capability, policy.execution_capability)):
            raise SimulationGateError("simulation policy violates the Phase 7 capability ceiling")

    def simulate(self, intent: PaperOrderIntent, *, trade_plan: dict, risk_result: AgentResult | dict, risk_evaluated_at: datetime, portfolio_result: AgentResult | dict, portfolio_evaluated_at: datetime, market_event: NormalizedMarketEvent, simulated_now: datetime) -> PaperFill:
        risk_id, risk_status, risk_data = _result_parts(risk_result)
        portfolio_id, portfolio_status, portfolio_data = _result_parts(portfolio_result)
        reason = self._gate(intent, trade_plan, risk_id, risk_status, risk_data, risk_evaluated_at, portfolio_id, portfolio_status, portfolio_data, portfolio_evaluated_at, market_event, simulated_now)
        if reason:
            return self._rejected(intent, reason, simulated_now)
        side_key = "ask" if intent.side == "BUY" else "bid"
        size_key = "ask_size" if intent.side == "BUY" else "bid_size"
        reference_price = float(market_event.values[side_key])
        slippage = self.policy.slippage_bps / 10_000.0
        fill_price = reference_price * (1 + slippage if intent.side == "BUY" else 1 - slippage)
        limit_allows = fill_price <= intent.limit_price if intent.side == "BUY" else fill_price >= intent.limit_price
        if not limit_allows:
            return self._rejected(intent, "LIMIT_NOT_MARKETABLE_UNDER_FILL_MODEL", simulated_now)
        available = max(0, int(market_event.values.get(size_key, 0.0) * self.policy.partial_fill_ratio))
        filled = min(intent.quantity, available)
        if filled == 0:
            status = "ACCEPTED"
            actual_price = None
        else:
            status = "FILLED" if filled == intent.quantity else "PARTIAL_FILL"
            actual_price = fill_price
        gross = 0.0 if actual_price is None else actual_price * filled * intent.multiplier
        fees = self.policy.fee_per_contract * filled
        taxes = abs(gross) * self.policy.tax_rate
        result = PaperFill(fill_id=new_id("paper_fill"), paper_order_id=intent.paper_order_id, status=status, filled_quantity=filled, remaining_quantity=intent.quantity - filled, fill_price=actual_price, gross_notional=gross, fees=fees, taxes=taxes, local_margin_estimate=gross, simulated_at=simulated_now + timedelta(milliseconds=self.policy.latency_milliseconds))
        self._audit(intent, result)
        return result

    def cancel(self, intent: PaperOrderIntent, *, simulated_now: datetime, reason: str = "SIMULATED_CANCELLATION") -> PaperFill:
        result = PaperFill(fill_id=new_id("paper_cancel"), paper_order_id=intent.paper_order_id, status="CANCELLED", reason=reason, filled_quantity=0, remaining_quantity=intent.quantity, gross_notional=0.0, fees=0.0, taxes=0.0, local_margin_estimate=0.0, simulated_at=simulated_now)
        self._audit(intent, result)
        return result

    def _gate(self, intent, plan, risk_id, risk_status, risk_data, risk_time, portfolio_id, portfolio_status, portfolio_data, portfolio_time, market, now) -> str | None:
        if intent.risk_result_id != risk_id or intent.portfolio_result_id != portfolio_id:
            return "GATE_RESULT_IDENTITY_MISMATCH"
        if risk_status != ResultStatus.COMPLETE.value:
            return "RISK_RESULT_NOT_COMPLETE"
        decision = str(risk_data.get("risk_decision", "NO_DECISION"))
        if decision == "VETO":
            return "RISK_VETO"
        if decision not in {"PASS", "PASS_WITH_WARNINGS"}:
            return "RISK_DECISION_NOT_ADMITTED"
        risk_age = (now - risk_time).total_seconds()
        if risk_age < 0 or risk_age > self.policy.risk_max_age_seconds:
            return "RISK_RESULT_EXPIRED"
        if portfolio_status != ResultStatus.COMPLETE.value:
            return "PORTFOLIO_RESULT_NOT_COMPLETE"
        if portfolio_data.get("compatibility_decision") not in self.policy.admitted_portfolio_decisions:
            return "PORTFOLIO_INCOMPATIBLE"
        portfolio_age = (now - portfolio_time).total_seconds()
        if portfolio_age < 0 or portfolio_age > self.policy.portfolio_max_age_seconds:
            return "PORTFOLIO_RESULT_EXPIRED"
        if plan.get("execution_status") != "NOT_EXECUTABLE" or plan.get("order_intent", {}).get("transmission_status") != "NOT_TRANSMITTED":
            return "TRADE_PLAN_IS_NOT_SIMULATION_SAFE"
        if intent.order_type not in self.policy.allowed_order_types:
            return "ORDER_TYPE_NOT_ADMITTED"
        if market.data_class != "quote" or market.contract_id != intent.contract_id:
            return "MARKET_EVIDENCE_NOT_COMPATIBLE"
        if market.event_time > now or market.received_at > now:
            return "MARKET_LOOKAHEAD"
        return None

    def _rejected(self, intent: PaperOrderIntent, reason: str, now: datetime) -> PaperFill:
        result = PaperFill(fill_id=new_id("paper_rejection"), paper_order_id=intent.paper_order_id, status="REJECTED", reason=reason, filled_quantity=0, remaining_quantity=intent.quantity, gross_notional=0.0, fees=0.0, taxes=0.0, local_margin_estimate=0.0, simulated_at=now)
        self._audit(intent, result)
        return result

    def _audit(self, intent: PaperOrderIntent, result: PaperFill) -> None:
        self.audit.append(tenant_id="simulation", actor_id="paper-fill-simulator", action="paper.simulate", target_id=intent.paper_order_id, outcome=result.status, details={"fill_id": result.fill_id, "reason": result.reason, "broker_transmission_status": result.broker_transmission_status, "execution_status": result.execution_status})
