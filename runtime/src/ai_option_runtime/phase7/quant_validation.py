"""Independent frozen numerical references for Phase 6 Volatility and Greeks outputs."""

from __future__ import annotations

from dataclasses import dataclass
from math import isfinite
from typing import Any


@dataclass(frozen=True)
class QuantCheck:
    check_id: str
    passed: bool
    expected: float | str
    actual: float | str
    tolerance: float | None
    diagnostic: str


@dataclass(frozen=True)
class QuantValidationReport:
    manifest_id: str
    checks: tuple[QuantCheck, ...]

    @property
    def passed(self) -> bool:
        return bool(self.checks) and all(item.passed for item in self.checks)


class QuantReferenceValidator:
    """Compare implementation output to frozen externally computed fixtures."""

    BSM_CALL = {
        "price": 10.450583572185565,
        "delta": 0.6368306511756191,
        "gamma": 0.018762017345846895,
        "theta_per_day": -0.01757267820941972,
        "vega_per_1pct": 0.3752403469169379,
        "rho_per_1pct": 0.5323248154537634,
    }
    BSM_PUT = {
        "price": 5.573526022256971,
        "delta": -0.3631693488243809,
        "gamma": 0.018762017345846895,
        "theta_per_day": -0.0045421381477661,
        "vega_per_1pct": 0.3752403469169379,
        "rho_per_1pct": -0.4189046090469506,
    }
    REALIZED_CLOSE_TO_CLOSE = 0.3262314251417765

    def __init__(self, model_manifest: dict[str, Any]) -> None:
        if model_manifest.get("approved") is not True or model_manifest.get("manifest_id") != "P7-MODEL-REFERENCE-001":
            raise ValueError("exact approved Phase 7 model manifest is required")
        self.manifest = model_manifest

    @staticmethod
    def _number(check_id: str, actual: Any, expected: float, tolerance: float) -> QuantCheck:
        try:
            value = float(actual)
        except (TypeError, ValueError):
            return QuantCheck(check_id, False, expected, str(actual), tolerance, "actual value is not numeric")
        passed = isfinite(value) and abs(value - expected) <= tolerance
        return QuantCheck(check_id, passed, expected, value, tolerance, "within frozen-reference tolerance" if passed else "outside frozen-reference tolerance")

    def validate_greeks(self, unit_greeks: dict[str, Any], *, option_type: str, position_greeks: dict[str, Any] | None = None, quantity: int = 1, multiplier: float = 1.0, side: str = "LONG") -> QuantValidationReport:
        reference = self.BSM_CALL if option_type.casefold() == "call" else self.BSM_PUT
        checks = [self._number(f"P7-QNT-GRK-{name.upper()}", unit_greeks.get(name), expected, 1e-10) for name, expected in reference.items() if name != "price"]
        if position_greeks is not None:
            sign = -1.0 if side.upper() == "SHORT" else 1.0
            for name in ("delta", "gamma", "theta_per_day", "vega_per_1pct", "rho_per_1pct"):
                expected = reference[name] * quantity * multiplier * sign
                checks.append(self._number(f"P7-QNT-POS-{name.upper()}", position_greeks.get(name), expected, 1e-8))
        checks.append(QuantCheck("P7-QNT-GRK-SIGN", (float(unit_greeks.get("delta", 0)) > 0) == (option_type.casefold() == "call"), "call positive / put negative", str(unit_greeks.get("delta")), None, "delta sign convention"))
        return QuantValidationReport(str(self.manifest["manifest_id"]), tuple(checks))

    def validate_implied_volatility(self, record: dict[str, Any]) -> QuantValidationReport:
        models = {item["model_id"]: item for item in self.manifest.get("models", [])}
        bsm = models.get("BSM")
        if not bsm:
            raise ValueError("BSM is not admitted by the model manifest")
        lower, upper = map(float, bsm["iv_bounds"])
        value = record.get("value_decimal")
        checks = [
            self._number("P7-QNT-IV-VALUE", value, 0.2, float(bsm["iv_tolerance"])),
            QuantCheck("P7-QNT-IV-BOUNDS", value is not None and lower <= float(value) <= upper, f"[{lower}, {upper}]", str(value), None, "manifest IV bounds"),
            QuantCheck("P7-QNT-IV-CONVERGENCE", record.get("converged") is True and int(record.get("iterations", 0)) <= int(bsm["max_iterations"]), "converged within iteration cap", str({"converged": record.get("converged"), "iterations": record.get("iterations")}), None, "solver diagnostics"),
            QuantCheck("P7-QNT-IV-RESIDUAL", abs(float(record.get("residual", 1))) <= float(bsm["iv_tolerance"]), f"<= {bsm['iv_tolerance']}", str(record.get("residual")), None, "pricing residual"),
        ]
        return QuantValidationReport(str(self.manifest["manifest_id"]), tuple(checks))

    def validate_realized_volatility(self, record: dict[str, Any]) -> QuantValidationReport:
        checks = (
            self._number("P7-QNT-RVOL-VALUE", record.get("value_decimal"), self.REALIZED_CLOSE_TO_CLOSE, 1e-12),
            QuantCheck("P7-QNT-RVOL-CONVENTION", record.get("return_type") == "log" and int(record.get("annualization", 0)) == 252, "log/252", f"{record.get('return_type')}/{record.get('annualization')}", None, "realized-volatility convention"),
            QuantCheck("P7-QNT-RVOL-OBSERVATIONS", int(record.get("observations", 0)) == 4, 4.0, str(record.get("observations")), None, "n prices produces n-1 returns"),
        )
        return QuantValidationReport(str(self.manifest["manifest_id"]), checks)

    @staticmethod
    def validate_expiry_abstention(status: str, reason: str) -> QuantCheck:
        passed = status in {"REJECTED", "CALCULATION_ABSTENTION"} and "time" in reason.casefold()
        return QuantCheck("P7-QNT-EXPIRY", passed, "typed rejection or abstention", f"{status}: {reason}", None, "expiry edge behavior")
