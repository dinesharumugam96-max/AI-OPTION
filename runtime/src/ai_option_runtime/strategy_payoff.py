"""Deterministic educational expiry-payoff profiles for supported strategies."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Literal


OptionKind = Literal["call", "put"]


@dataclass(frozen=True)
class OptionLeg:
    side: Literal["long", "short"]
    kind: OptionKind
    strike: float
    quantity: int = 1

    @property
    def signed_quantity(self) -> int:
        return self.quantity if self.side == "long" else -self.quantity


@dataclass(frozen=True)
class StrategyProfile:
    strategy_id: str
    name: str
    aliases: tuple[str, ...]
    definition: str
    construction: str
    market_view: str
    greek_profile: str
    primary_risks: tuple[str, ...]
    legs: tuple[OptionLeg, ...]
    net_premium: float
    price_min: float
    price_max: float
    max_profit: str
    max_loss: str
    break_evens: tuple[float, ...]
    source_references: tuple[str, ...]


IRON_CONDOR = StrategyProfile(
    strategy_id="iron-condor",
    name="Iron Condor",
    aliases=("iron condor", "iron-condor", "condor"),
    definition=(
        "A four-leg, defined-risk credit strategy combining a bull put spread "
        "below the market and a bear call spread above the market, with one expiry."
    ),
    construction=(
        "Buy 90 put, sell 95 put, sell 105 call, and buy 110 call; "
        "the illustrative net credit is 2 price units."
    ),
    market_view=(
        "Educationally associated with a range-bound outlook and relatively rich "
        "implied volatility; it is hurt by a strong move or volatility expansion."
    ),
    greek_profile="Approximately delta-neutral initially, negative gamma, positive theta, and negative vega.",
    primary_risks=(
        "Loss grows when expiry price moves beyond either short strike.",
        "Gap risk and volatility expansion can make adjustment difficult before expiry.",
        "Transaction costs and slippage reduce the collected credit.",
    ),
    legs=(
        OptionLeg("long", "put", 90.0),
        OptionLeg("short", "put", 95.0),
        OptionLeg("short", "call", 105.0),
        OptionLeg("long", "call", 110.0),
    ),
    net_premium=2.0,
    price_min=80.0,
    price_max=120.0,
    max_profit="2 price units",
    max_loss="3 price units",
    break_evens=(93.0, 107.0),
    source_references=(
        "knowledge_base/master/MASTER_STRATEGIES.md#STR-015",
        "knowledge_base/master/MASTER_GLOSSARY.md#GLS-079",
        "books/options macmillan/masters/FORMULAS.md",
    ),
)


SUPPORTED_PROFILES = (IRON_CONDOR,)


def profile_for_query(query: str) -> StrategyProfile | None:
    normalized = " ".join(query.casefold().replace("_", " ").split())
    for profile in SUPPORTED_PROFILES:
        if any(alias in normalized for alias in profile.aliases):
            return profile
    return None


def payoff_at_expiry(profile: StrategyProfile, underlying: float) -> float:
    payoff = profile.net_premium
    for leg in profile.legs:
        intrinsic = (
            max(underlying - leg.strike, 0.0)
            if leg.kind == "call"
            else max(leg.strike - underlying, 0.0)
        )
        payoff += leg.signed_quantity * intrinsic
    return round(payoff, 8)


def payoff_points(
    profile: StrategyProfile,
    *,
    steps: int = 40,
) -> tuple[dict[str, float], ...]:
    if steps < 2:
        raise ValueError("payoff chart requires at least two steps")
    width = profile.price_max - profile.price_min
    values = [profile.price_min + width * index / steps for index in range(steps + 1)]
    values.extend(profile.break_evens)
    values.extend(leg.strike for leg in profile.legs)
    prices = sorted({round(value, 8) for value in values})
    return tuple(
        {
            "underlying_at_expiry": price,
            "profit_loss": payoff_at_expiry(profile, price),
        }
        for price in prices
    )


def _display_points(profile: StrategyProfile) -> tuple[dict[str, float], ...]:
    anchors = {
        profile.price_min,
        profile.price_max,
        *profile.break_evens,
        *(leg.strike for leg in profile.legs),
        sum(leg.strike for leg in profile.legs) / len(profile.legs),
    }
    return tuple(
        {
            "underlying_at_expiry": float(price),
            "profit_loss": payoff_at_expiry(profile, float(price)),
        }
        for price in sorted(anchors)
    )


def mermaid_xychart(profile: StrategyProfile) -> str:
    points = _display_points(profile)
    labels = ", ".join(f"{item['underlying_at_expiry']:g}" for item in points)
    values = ", ".join(f"{item['profit_loss']:g}" for item in points)
    minimum = min(item["profit_loss"] for item in points)
    maximum = max(item["profit_loss"] for item in points)
    return "\n".join(
        (
            "```mermaid",
            "xychart-beta",
            f'    x-axis "Underlying at expiry" [{labels}]',
            f'    y-axis "Profit / loss (price units)" {minimum:g} --> {maximum:g}',
            f"    line [{values}]",
            "```",
        )
    )


def build_payoff_visualization(profile: StrategyProfile) -> dict[str, Any]:
    points = payoff_points(profile)
    return {
        "visualization_status": "RENDER_READY",
        "visualization_type": "EXPIRY_PAYOFF_LINE_CHART",
        "strategy_id": profile.strategy_id,
        "strategy_name": profile.name,
        "example_status": "ILLUSTRATIVE_NORMALIZED_EXAMPLE",
        "x_axis": {
            "field": "underlying_at_expiry",
            "label": "Underlying at expiry",
            "unit": "price units",
        },
        "y_axis": {
            "field": "profit_loss",
            "label": "Profit / loss at expiry",
            "unit": "price units",
        },
        "series": [{"name": "Expiry payoff", "points": list(points)}],
        "break_evens": list(profile.break_evens),
        "strike_markers": [leg.strike for leg in profile.legs],
        "maximum_profit": profile.max_profit,
        "maximum_loss": profile.max_loss,
        "mermaid": mermaid_xychart(profile),
        "assumptions": [
            "One normalized strategy unit",
            "All legs share one expiry",
            "Premium is represented by the stated net credit",
            "Fees, taxes, slippage, early exercise, assignment, and margin are excluded",
        ],
    }


__all__ = [
    "IRON_CONDOR",
    "OptionLeg",
    "SUPPORTED_PROFILES",
    "StrategyProfile",
    "build_payoff_visualization",
    "mermaid_xychart",
    "payoff_at_expiry",
    "payoff_points",
    "profile_for_query",
]
