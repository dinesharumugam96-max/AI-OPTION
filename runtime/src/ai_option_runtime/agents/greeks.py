"""P6-005: model-qualified option Greeks and position sensitivities."""

from math import isfinite
from typing import Any

from runtime.schemas.authority import AuthorityClass

from ._quant import bsm_greeks
from .base import AgentRuntime
from .models import AgentTask


class GreeksAgent(AgentRuntime):
    agent_id = "AGT-GRK-001"
    prompt_id = "GREEKS-PROMPT"
    output_contract = "GRK-OUT-GREEKS-RESULT"
    error_contract = "GRK-OUT-ERROR"
    cancellation_contract = "GRK-OUT-CANCELLATION"
    required_authority = AuthorityClass.ADVISE
    operations = frozenset({"calculate_greeks"})

    def handle(self, task: AgentTask):
        manifest = task.payload.get("model_manifest")
        instruments = task.payload.get("instruments")
        if not isinstance(manifest, dict) or manifest.get("approved") is not True:
            return self.partial(task, {"calculation_status": "CALCULATION_ABSTENTION", "records": []}, missing=("approved model manifest",))
        if manifest.get("tenant_id") not in {None, task.tenant_id}:
            raise PermissionError("model manifest tenant mismatch")
        if "BSM" not in set(manifest.get("allowed_models", [])):
            return self.partial(task, {"calculation_status": "CALCULATION_ABSTENTION", "records": []}, missing=("admitted BSM model",))
        if not isinstance(instruments, list) or not instruments:
            raise ValueError("at least one option instrument is required")
        records: list[dict[str, Any]] = []
        rejected: list[dict[str, str]] = []
        aggregate = {name: 0.0 for name in ("delta", "gamma", "theta_per_day", "vega_per_1pct", "rho_per_1pct")}
        for item in instruments:
            try:
                if not isinstance(item, dict):
                    raise TypeError("instrument must be an object")
                if str(item.get("exercise_style", "EUROPEAN")).upper() != "EUROPEAN":
                    raise ValueError("BSM calculation is admitted only for European exercise style")
                values = {name: float(item[name]) for name in ("spot", "strike", "time_years", "volatility", "rate")}
                values["dividend_yield"] = float(item.get("dividend_yield", 0.0))
                if not all(isfinite(value) for value in values.values()):
                    raise ValueError("inputs contain NaN or infinity")
                greeks = bsm_greeks(**values, option_type=str(item["option_type"]), day_count=float(manifest.get("theta_day_count", 365.0)))
                quantity_value = item.get("quantity", 1)
                if isinstance(quantity_value, bool) or not isinstance(quantity_value, int):
                    raise TypeError("quantity must be an integer")
                quantity = quantity_value
                multiplier = float(item.get("multiplier", 1.0))
                side = -1.0 if str(item.get("position_side", "LONG")).upper() == "SHORT" else 1.0
                position = {name: greeks[name] * quantity * multiplier * side for name in aggregate}
                for name, value in position.items():
                    aggregate[name] += value
                records.append({"instrument_id": item.get("instrument_id"), "contract_id": item.get("contract_id"), "model_id": "BSM", "model_version": manifest.get("model_version"), "input_snapshot": item, "unit_greeks": greeks, "position_greeks": position, "quantity": quantity, "multiplier": multiplier, "position_side": item.get("position_side", "LONG")})
            except (KeyError, TypeError, ValueError) as error:
                rejected.append({"instrument_id": str(item.get("instrument_id", "UNKNOWN")) if isinstance(item, dict) else "UNKNOWN", "reason": str(error)})
        data = {
            "calculation_status": "SUCCESS" if records and not rejected else ("PARTIAL" if records else "CALCULATION_ABSTENTION"),
            "model_manifest_reference": manifest.get("manifest_id"),
            "records": records,
            "aggregate_position_greeks": aggregate,
            "units": {"delta": "underlying units", "gamma": "delta change per underlying unit", "theta_per_day": "currency/day", "vega_per_1pct": "currency per 1 volatility point", "rho_per_1pct": "currency per 1 rate point"},
            "rejected_calculations": rejected,
            "market_retrieval_status": "NOT_PERFORMED",
            "strategy_status": "NOT_EVALUATED",
            "risk_status": "NOT_VALIDATED",
            "downstream_restrictions": ["Model-qualified sensitivity calculation only", "No hedge, strategy, Risk, plan, portfolio, or execution decision"],
        }
        if rejected:
            return self.partial(task, data, missing=tuple(f"valid calculation for {item['instrument_id']}" for item in rejected))
        return self.complete(task, data)
