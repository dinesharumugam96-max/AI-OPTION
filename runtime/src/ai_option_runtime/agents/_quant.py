"""Deterministic quantitative helpers with explicit domain checks."""

from math import erf, exp, isfinite, log, pi, sqrt


def normal_cdf(value: float) -> float:
    return 0.5 * (1.0 + erf(value / sqrt(2.0)))


def normal_pdf(value: float) -> float:
    return exp(-0.5 * value * value) / sqrt(2.0 * pi)


def validate_bsm(spot: float, strike: float, time_years: float, volatility: float, rate: float, dividend_yield: float) -> None:
    values = (spot, strike, time_years, volatility, rate, dividend_yield)
    if not all(isfinite(value) for value in values):
        raise ValueError("BSM inputs must be finite")
    if spot <= 0 or strike <= 0 or time_years <= 0 or volatility <= 0:
        raise ValueError("spot, strike, time, and volatility must be positive")


def bsm_price(*, spot: float, strike: float, time_years: float, volatility: float, rate: float, dividend_yield: float = 0.0, option_type: str) -> float:
    validate_bsm(spot, strike, time_years, volatility, rate, dividend_yield)
    root_time = sqrt(time_years)
    d1 = (log(spot / strike) + (rate - dividend_yield + 0.5 * volatility**2) * time_years) / (volatility * root_time)
    d2 = d1 - volatility * root_time
    discounted_spot = spot * exp(-dividend_yield * time_years)
    discounted_strike = strike * exp(-rate * time_years)
    if option_type.casefold() == "call":
        return discounted_spot * normal_cdf(d1) - discounted_strike * normal_cdf(d2)
    if option_type.casefold() == "put":
        return discounted_strike * normal_cdf(-d2) - discounted_spot * normal_cdf(-d1)
    raise ValueError("option_type must be call or put")


def bsm_greeks(*, spot: float, strike: float, time_years: float, volatility: float, rate: float, dividend_yield: float = 0.0, option_type: str, day_count: float = 365.0) -> dict[str, float]:
    validate_bsm(spot, strike, time_years, volatility, rate, dividend_yield)
    if day_count <= 0:
        raise ValueError("day_count must be positive")
    root_time = sqrt(time_years)
    d1 = (log(spot / strike) + (rate - dividend_yield + 0.5 * volatility**2) * time_years) / (volatility * root_time)
    d2 = d1 - volatility * root_time
    discount_q = exp(-dividend_yield * time_years)
    discount_r = exp(-rate * time_years)
    density = normal_pdf(d1)
    gamma = discount_q * density / (spot * volatility * root_time)
    vega = spot * discount_q * density * root_time / 100.0
    if option_type.casefold() == "call":
        delta = discount_q * normal_cdf(d1)
        theta_annual = -(spot * discount_q * density * volatility) / (2 * root_time) - rate * strike * discount_r * normal_cdf(d2) + dividend_yield * spot * discount_q * normal_cdf(d1)
        rho = strike * time_years * discount_r * normal_cdf(d2) / 100.0
    elif option_type.casefold() == "put":
        delta = discount_q * (normal_cdf(d1) - 1)
        theta_annual = -(spot * discount_q * density * volatility) / (2 * root_time) + rate * strike * discount_r * normal_cdf(-d2) - dividend_yield * spot * discount_q * normal_cdf(-d1)
        rho = -strike * time_years * discount_r * normal_cdf(-d2) / 100.0
    else:
        raise ValueError("option_type must be call or put")
    return {"delta": delta, "gamma": gamma, "theta_per_day": theta_annual / day_count, "vega_per_1pct": vega, "rho_per_1pct": rho, "d1": d1, "d2": d2}


def implied_volatility(*, option_price: float, spot: float, strike: float, time_years: float, rate: float, dividend_yield: float, option_type: str, lower: float = 1e-6, upper: float = 5.0, tolerance: float = 1e-8, max_iterations: int = 200) -> tuple[float, int, float]:
    if not isfinite(option_price) or option_price < 0:
        raise ValueError("option price must be finite and non-negative")
    intrinsic = max(0.0, spot * exp(-dividend_yield * time_years) - strike * exp(-rate * time_years)) if option_type.casefold() == "call" else max(0.0, strike * exp(-rate * time_years) - spot * exp(-dividend_yield * time_years))
    if option_price < intrinsic - tolerance:
        raise ValueError("option price is below discounted intrinsic value")
    low_price = bsm_price(spot=spot, strike=strike, time_years=time_years, volatility=lower, rate=rate, dividend_yield=dividend_yield, option_type=option_type)
    high_price = bsm_price(spot=spot, strike=strike, time_years=time_years, volatility=upper, rate=rate, dividend_yield=dividend_yield, option_type=option_type)
    if not (low_price - tolerance <= option_price <= high_price + tolerance):
        raise ValueError("no implied-volatility root inside admitted bounds")
    midpoint = lower
    residual = low_price - option_price
    for iteration in range(1, max_iterations + 1):
        midpoint = (lower + upper) / 2.0
        model_price = bsm_price(spot=spot, strike=strike, time_years=time_years, volatility=midpoint, rate=rate, dividend_yield=dividend_yield, option_type=option_type)
        residual = model_price - option_price
        if abs(residual) <= tolerance:
            return midpoint, iteration, residual
        if residual > 0:
            upper = midpoint
        else:
            lower = midpoint
    raise ValueError(f"implied-volatility solver did not converge; residual={residual}")
