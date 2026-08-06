"""P6-006: admitted realised, implied, and forward volatility calculations."""

from math import isfinite, log, sqrt
from statistics import stdev
from typing import Any

from runtime.schemas.authority import AuthorityClass

from ._quant import implied_volatility
from .base import AgentRuntime
from .models import AgentTask


def _prices(values: Any) -> list[float]:
    if not isinstance(values, list):
        raise TypeError("prices must be a list")
    prices = [float(value) for value in values]
    if len(prices) < 3 or any(not isfinite(value) or value <= 0 for value in prices):
        raise ValueError("at least three finite positive prices are required")
    return prices


def _log_returns(prices: list[float]) -> list[float]:
    return [log(current / previous) for previous, current in zip(prices, prices[1:])]


class VolatilityAgent(AgentRuntime):
    agent_id = "AGT-VOL-001"
    prompt_id = "VOLATILITY-PROMPT"
    output_contract = "VOL-OUT-VOLATILITY-RESULT"
    error_contract = "VOL-OUT-ERROR"
    cancellation_contract = "VOL-OUT-CANCELLATION"
    required_authority = AuthorityClass.ADVISE
    operations = frozenset({"calculate_volatility"})

    def handle(self, task: AgentTask):
        manifest = task.payload.get("volatility_manifest")
        calculations = task.payload.get("calculations")
        if not isinstance(manifest, dict) or manifest.get("approved") is not True:
            return self.partial(task, {"volatility_calculation_status": "CALCULATION_ABSTENTION", "records": []}, missing=("approved Volatility Manifest",))
        if manifest.get("tenant_id") not in {None, task.tenant_id}:
            raise PermissionError("Volatility Manifest tenant mismatch")
        if not isinstance(calculations, list) or not calculations:
            raise ValueError("at least one volatility calculation is required")
        allowed_methods = set(manifest.get("allowed_methods", []))
        records: list[dict[str, Any]] = []
        rejected: list[dict[str, str]] = []
        for index, calculation in enumerate(calculations):
            try:
                if not isinstance(calculation, dict):
                    raise TypeError("calculation must be an object")
                method = str(calculation.get("method", ""))
                if allowed_methods and method not in allowed_methods:
                    raise PermissionError(f"method is not admitted: {method}")
                record = self._calculate(method, calculation, manifest)
                records.append({"calculation_id": calculation.get("calculation_id", f"calc-{index + 1}"), "method": method, **record})
            except (KeyError, PermissionError, TypeError, ValueError) as error:
                rejected.append({"calculation_id": str(calculation.get("calculation_id", f"calc-{index + 1}")) if isinstance(calculation, dict) else f"calc-{index + 1}", "reason": str(error)})
        status = "SUCCESS" if records and not rejected else ("PARTIAL" if records else "CALCULATION_ABSTENTION")
        data = {
            "result_status": "SUCCESS" if status == "SUCCESS" else "PARTIAL",
            "volatility_calculation_status": status,
            "volatility_manifest_reference": manifest.get("manifest_id"),
            "method_model_ids_and_versions": [{"method": item["method"], "version": manifest.get("method_versions", {}).get(item["method"])} for item in records],
            "records": records,
            "rejected_calculations_and_reasons": rejected,
            "raw_versus_fitted_classification": "RAW_CALCULATIONS",
            "annualization": manifest.get("annualization", 252),
            "limitations": list(manifest.get("limitations", [])),
            "warnings": [],
            "no_market_retrieval_status": "NO_MARKET_RETRIEVAL_PERFORMED",
            "no_greeks_validation_status": "NO_GREEKS_VALIDATION_PERFORMED",
            "no_strategy_decision_status": "NO_STRATEGY_DECISION_PERFORMED",
            "no_risk_validation_status": "NO_RISK_VALIDATION_PERFORMED",
            "no_trade_plan_status": "NO_TRADE_PLAN_CREATED",
            "no_portfolio_validation_status": "NO_PORTFOLIO_VALIDATION_PERFORMED",
            "downstream_restrictions": ["Calculation is not method approval or numerical certification", "No strategy, Risk, hedge, trade plan, portfolio, or execution implication"],
        }
        if rejected:
            return self.partial(task, data, missing=tuple(f"valid volatility calculation: {item['calculation_id']}" for item in rejected))
        return self.complete(task, data)

    @staticmethod
    def _calculate(method: str, calculation: dict[str, Any], manifest: dict[str, Any]) -> dict[str, Any]:
        annualization = float(calculation.get("annualization", manifest.get("annualization", 252.0)))
        if annualization <= 0:
            raise ValueError("annualization must be positive")
        if method == "realized_close_to_close":
            prices = _prices(calculation["prices"])
            returns = _log_returns(prices)
            value = stdev(returns) * sqrt(annualization)
            return {"measure": "realised_volatility", "value_decimal": value, "observations": len(returns), "return_type": "log", "annualization": annualization}
        if method == "realized_ewma":
            returns = _log_returns(_prices(calculation["prices"]))
            decay = float(calculation.get("lambda", manifest.get("ewma_lambda", 0.94)))
            if not 0 < decay < 1:
                raise ValueError("EWMA lambda must be between zero and one")
            variance = returns[0] ** 2
            for value in returns[1:]:
                variance = decay * variance + (1 - decay) * value**2
            return {"measure": "ewma_realised_volatility", "value_decimal": sqrt(variance * annualization), "observations": len(returns), "lambda": decay, "annualization": annualization}
        if method == "realized_parkinson":
            highs = [float(value) for value in calculation["highs"]]
            lows = [float(value) for value in calculation["lows"]]
            if not highs or len(highs) != len(lows) or any(high <= 0 or low <= 0 or high < low for high, low in zip(highs, lows, strict=True)):
                raise ValueError("valid paired high/low observations are required")
            variance = sum(log(high / low) ** 2 for high, low in zip(highs, lows, strict=True)) / (4 * log(2) * len(highs))
            return {"measure": "parkinson_realised_volatility", "value_decimal": sqrt(variance * annualization), "observations": len(highs), "annualization": annualization}
        if method == "implied_bsm":
            keys = ("option_price", "spot", "strike", "time_years", "rate")
            values = {key: float(calculation[key]) for key in keys}
            values["dividend_yield"] = float(calculation.get("dividend_yield", 0.0))
            volatility, iterations, residual = implied_volatility(**values, option_type=str(calculation["option_type"]), lower=float(calculation.get("lower_bound", 1e-6)), upper=float(calculation.get("upper_bound", 5.0)), tolerance=float(calculation.get("tolerance", 1e-8)), max_iterations=int(calculation.get("max_iterations", 200)))
            return {"measure": "implied_volatility", "value_decimal": volatility, "price_side": calculation.get("price_side", "mid"), "model": "BSM", "solver": "bisection", "iterations": iterations, "residual": residual, "converged": True}
        if method == "forward_variance":
            near_vol, far_vol = float(calculation["near_volatility"]), float(calculation["far_volatility"])
            near_time, far_time = float(calculation["near_time_years"]), float(calculation["far_time_years"])
            if min(near_vol, far_vol, near_time) <= 0 or far_time <= near_time:
                raise ValueError("forward-volatility inputs have an invalid domain")
            forward_variance = (far_vol**2 * far_time - near_vol**2 * near_time) / (far_time - near_time)
            if forward_variance < 0:
                raise ValueError("negative forward variance indicates incompatible term structure")
            return {"measure": "forward_volatility", "value_decimal": sqrt(forward_variance), "near_time_years": near_time, "far_time_years": far_time}
        raise ValueError(f"unsupported volatility method: {method}")
