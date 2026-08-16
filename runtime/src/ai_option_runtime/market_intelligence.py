"""Provider-neutral paper market data, analytics, and render-ready chart specs."""

from __future__ import annotations

from datetime import date
from hashlib import sha256
import json
from math import ceil, floor
from pathlib import Path
from statistics import median
from typing import Any, Literal, Protocol

from pydantic import AwareDatetime, BaseModel, ConfigDict, Field, model_validator


class MarketDataError(ValueError):
    """A typed fail-closed paper market data error."""

    def __init__(self, code: str, message: str) -> None:
        self.code = code
        super().__init__(message)


class MarketModel(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)


class MarketBar(MarketModel):
    timestamp: AwareDatetime
    open: float = Field(gt=0)
    high: float = Field(gt=0)
    low: float = Field(gt=0)
    close: float = Field(gt=0)
    volume: int = Field(ge=0)

    @model_validator(mode="after")
    def valid_ohlc(self) -> "MarketBar":
        if self.low > min(self.open, self.close) or self.high < max(
            self.open, self.close
        ):
            raise ValueError("bar violates OHLC ordering")
        return self


class OptionChainRow(MarketModel):
    strike: float = Field(gt=0)
    call_oi: int = Field(ge=0)
    put_oi: int = Field(ge=0)
    call_oi_change: int
    put_oi_change: int
    call_volume: int = Field(ge=0)
    put_volume: int = Field(ge=0)
    call_iv: float = Field(ge=0)
    put_iv: float = Field(ge=0)
    call_bid: float = Field(ge=0)
    call_ask: float = Field(ge=0)
    put_bid: float = Field(ge=0)
    put_ask: float = Field(ge=0)

    @model_validator(mode="after")
    def valid_quotes(self) -> "OptionChainRow":
        if self.call_bid > self.call_ask or self.put_bid > self.put_ask:
            raise ValueError("option chain contains a crossed quote")
        return self


class ExpiryOptionChain(MarketModel):
    expiry_id: str = Field(min_length=1)
    expiry_date: date
    expiry_kind: Literal["WEEKLY", "MONTHLY", "OTHER"]
    rows: tuple[OptionChainRow, ...] = Field(min_length=3)

    @model_validator(mode="after")
    def unique_ordered_strikes(self) -> "ExpiryOptionChain":
        strikes = [row.strike for row in self.rows]
        if strikes != sorted(strikes) or len(strikes) != len(set(strikes)):
            raise ValueError("option strikes must be unique and ascending")
        return self


class PaperMarketSnapshot(MarketModel):
    snapshot_id: str = Field(min_length=1)
    underlying: str = Field(min_length=1)
    venue: str = Field(min_length=1)
    currency: str = Field(min_length=3, max_length=3)
    timeframe: str = Field(min_length=1)
    as_of: AwareDatetime
    spot: float = Field(gt=0)
    bars: tuple[MarketBar, ...] = Field(min_length=20)
    option_chains: tuple[ExpiryOptionChain, ...] = Field(min_length=1)

    @model_validator(mode="after")
    def temporal_integrity(self) -> "PaperMarketSnapshot":
        timestamps = [bar.timestamp for bar in self.bars]
        if timestamps != sorted(timestamps) or len(timestamps) != len(set(timestamps)):
            raise ValueError("market bars must be unique and ascending")
        if any(timestamp > self.as_of for timestamp in timestamps):
            raise ValueError("snapshot contains look-ahead bars")
        if any(chain.expiry_date < self.as_of.date() for chain in self.option_chains):
            raise ValueError("snapshot contains an already-expired option chain")
        expiry_ids = [chain.expiry_id for chain in self.option_chains]
        if len(expiry_ids) != len(set(expiry_ids)):
            raise ValueError("expiry identifiers must be unique")
        return self


class PaperDatasetManifest(MarketModel):
    manifest_id: str = Field(min_length=1)
    dataset_id: str = Field(min_length=1)
    dataset_version: str = Field(pattern=r"^\d+\.\d+\.\d+$")
    provider_id: str = Field(min_length=1)
    provider_version: str = Field(pattern=r"^\d+\.\d+\.\d+$")
    data_status: Literal["ILLUSTRATIVE_SYNTHETIC_PAPER_DATA"]
    approved: Literal[True]
    network_access: Literal[False]
    broker_capability: Literal[False]
    execution_capability: Literal[False]
    content_sha256: str = Field(pattern=r"^[0-9a-f]{64}$")


class PaperMarketDataset(MarketModel):
    manifest: PaperDatasetManifest
    snapshot: PaperMarketSnapshot


class MarketDataProvider(Protocol):
    provider_id: str

    def load_snapshot(self) -> PaperMarketDataset: ...


def _hash_payload(dataset_id: str, dataset_version: str, snapshot: dict[str, Any]) -> str:
    payload = {
        "dataset_id": dataset_id,
        "dataset_version": dataset_version,
        "snapshot": snapshot,
    }
    encoded = json.dumps(
        payload,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=True,
    ).encode("utf-8")
    return sha256(encoded).hexdigest()


class PaperFileMarketDataProvider:
    """Read one approved local snapshot without network or broker capabilities."""

    provider_id = "paper.nse.fixture"

    def __init__(self, path: Path) -> None:
        self.path = path

    def load_snapshot(self) -> PaperMarketDataset:
        try:
            raw = json.loads(self.path.read_text(encoding="utf-8"))
        except (OSError, UnicodeError, json.JSONDecodeError) as exc:
            raise MarketDataError(
                "PAPER_DATASET_UNAVAILABLE",
                f"paper dataset could not be read: {type(exc).__name__}",
            ) from exc
        try:
            dataset = PaperMarketDataset.model_validate(raw)
        except (TypeError, ValueError) as exc:
            raise MarketDataError(
                "PAPER_DATASET_INVALID",
                "paper dataset violates its governed contract",
            ) from exc
        manifest = dataset.manifest
        if manifest.provider_id != self.provider_id:
            raise MarketDataError(
                "PAPER_PROVIDER_MISMATCH",
                "dataset provider does not match the admitted adapter",
            )
        actual = _hash_payload(
            manifest.dataset_id,
            manifest.dataset_version,
            dataset.snapshot.model_dump(mode="json"),
        )
        if actual != manifest.content_sha256:
            raise MarketDataError(
                "PAPER_DATASET_HASH_MISMATCH",
                "paper dataset content hash does not match its manifest",
            )
        return dataset


def default_paper_provider() -> PaperFileMarketDataProvider:
    repository_root = Path(__file__).resolve().parents[3]
    return PaperFileMarketDataProvider(
        repository_root
        / "runtime"
        / "configuration"
        / "datasets"
        / "market_intelligence_paper_v1.json"
    )


def _sma(values: list[float], period: int) -> list[float | None]:
    result: list[float | None] = []
    for index in range(len(values)):
        if index + 1 < period:
            result.append(None)
        else:
            result.append(round(sum(values[index + 1 - period : index + 1]) / period, 4))
    return result


def _ema(values: list[float], period: int) -> list[float]:
    multiplier = 2.0 / (period + 1)
    result = [values[0]]
    for value in values[1:]:
        result.append(round((value - result[-1]) * multiplier + result[-1], 4))
    return result


def _rsi(values: list[float], period: int = 14) -> list[float | None]:
    changes = [values[index] - values[index - 1] for index in range(1, len(values))]
    result: list[float | None] = [None] * len(values)
    if len(changes) < period:
        return result
    gains = [max(change, 0.0) for change in changes]
    losses = [max(-change, 0.0) for change in changes]
    average_gain = sum(gains[:period]) / period
    average_loss = sum(losses[:period]) / period

    def score(gain: float, loss: float) -> float:
        if loss == 0:
            return 100.0
        return round(100.0 - 100.0 / (1.0 + gain / loss), 2)

    result[period] = score(average_gain, average_loss)
    for change_index in range(period, len(changes)):
        average_gain = (average_gain * (period - 1) + gains[change_index]) / period
        average_loss = (average_loss * (period - 1) + losses[change_index]) / period
        result[change_index + 1] = score(average_gain, average_loss)
    return result


def _atr(bars: tuple[MarketBar, ...], period: int = 14) -> list[float | None]:
    ranges: list[float] = []
    for index, bar in enumerate(bars):
        previous_close = bars[index - 1].close if index else bar.close
        ranges.append(
            max(
                bar.high - bar.low,
                abs(bar.high - previous_close),
                abs(bar.low - previous_close),
            )
        )
    return _sma(ranges, period)


def _max_pain(chain: ExpiryOptionChain, spot: float) -> dict[str, float]:
    candidates: list[tuple[float, float]] = []
    for settlement in (row.strike for row in chain.rows):
        payout = sum(
            row.call_oi * max(settlement - row.strike, 0.0)
            + row.put_oi * max(row.strike - settlement, 0.0)
            for row in chain.rows
        )
        candidates.append((settlement, payout))
    strike, payout = min(candidates, key=lambda item: (item[1], abs(item[0] - spot)))
    return {"strike": strike, "aggregate_intrinsic_oi_units": round(payout, 2)}


def _chain_metrics(chain: ExpiryOptionChain, spot: float) -> dict[str, Any]:
    total_call_oi = sum(row.call_oi for row in chain.rows)
    total_put_oi = sum(row.put_oi for row in chain.rows)
    call_change = sum(row.call_oi_change for row in chain.rows)
    put_change = sum(row.put_oi_change for row in chain.rows)
    call_wall = max(chain.rows, key=lambda row: row.call_oi)
    put_wall = max(chain.rows, key=lambda row: row.put_oi)
    atm = min(chain.rows, key=lambda row: abs(row.strike - spot))
    spreads = [
        row.call_ask - row.call_bid for row in chain.rows if row.call_ask > 0
    ] + [row.put_ask - row.put_bid for row in chain.rows if row.put_ask > 0]
    return {
        "expiry_id": chain.expiry_id,
        "expiry_date": chain.expiry_date.isoformat(),
        "expiry_kind": chain.expiry_kind,
        "total_call_oi": total_call_oi,
        "total_put_oi": total_put_oi,
        "pcr_oi": round(total_put_oi / total_call_oi, 4) if total_call_oi else None,
        "call_oi_change": call_change,
        "put_oi_change": put_change,
        "pcr_oi_change": round(put_change / call_change, 4) if call_change > 0 else None,
        "call_oi_wall": call_wall.strike,
        "put_oi_wall": put_wall.strike,
        "atm_strike": atm.strike,
        "atm_iv": round((atm.call_iv + atm.put_iv) / 2.0, 4),
        "total_option_volume": sum(
            row.call_volume + row.put_volume for row in chain.rows
        ),
        "median_bid_ask_spread": round(median(spreads), 4) if spreads else None,
        "max_pain": _max_pain(chain, spot),
        "interpretation_boundary": (
            "Positioning metrics are descriptive and cannot independently justify a trade."
        ),
    }


def analyze_snapshot(dataset: PaperMarketDataset) -> dict[str, Any]:
    snapshot = dataset.snapshot
    closes = [bar.close for bar in snapshot.bars]
    ema9 = _ema(closes, 9)
    sma20 = _sma(closes, 20)
    rsi14 = _rsi(closes, 14)
    atr14 = _atr(snapshot.bars, 14)
    latest_sma = sma20[-1]
    latest_rsi = rsi14[-1]
    if (
        latest_sma is not None
        and latest_rsi is not None
        and closes[-1] > ema9[-1] > latest_sma
        and latest_rsi >= 55
    ):
        regime = "BULLISH_TREND_EVIDENCE"
    elif (
        latest_sma is not None
        and latest_rsi is not None
        and closes[-1] < ema9[-1] < latest_sma
        and latest_rsi <= 45
    ):
        regime = "BEARISH_TREND_EVIDENCE"
    else:
        regime = "MIXED_OR_RANGE_EVIDENCE"
    recent = snapshot.bars[-20:]
    return {
        "analysis_status": "COMPLETE_DESCRIPTIVE_PAPER_ANALYSIS",
        "decision_status": "NO_DIRECTIONAL_TRADE_DECISION",
        "underlying": snapshot.underlying,
        "as_of": snapshot.as_of.isoformat(),
        "timeframe": snapshot.timeframe,
        "spot": snapshot.spot,
        "latest_close": closes[-1],
        "ema_9": ema9[-1],
        "sma_20": latest_sma,
        "rsi_14": latest_rsi,
        "atr_14": atr14[-1],
        "recent_support_reference": min(bar.low for bar in recent),
        "recent_resistance_reference": max(bar.high for bar in recent),
        "trend_evidence": regime,
        "expiry_positioning": [
            _chain_metrics(chain, snapshot.spot)
            for chain in snapshot.option_chains
        ],
        "limitations": [
            "Synthetic paper data is not current NSE market data.",
            "Indicators describe the supplied snapshot and are not predictions.",
            "OI, PCR, and maximum pain require confirmation from price, volatility, liquidity, and event evidence.",
            "Contract specifications, expiries, strike intervals, and lot sizes are provider data and are never inferred here.",
        ],
    }


def _indicator_rows(snapshot: PaperMarketSnapshot) -> list[dict[str, Any]]:
    closes = [bar.close for bar in snapshot.bars]
    ema9 = _ema(closes, 9)
    sma20 = _sma(closes, 20)
    rsi14 = _rsi(closes, 14)
    atr14 = _atr(snapshot.bars, 14)
    return [
        {
            "timestamp": bar.timestamp.isoformat(),
            "open": bar.open,
            "high": bar.high,
            "low": bar.low,
            "close": bar.close,
            "volume": bar.volume,
            "ema_9": ema9[index],
            "sma_20": sma20[index],
            "rsi_14": rsi14[index],
            "atr_14": atr14[index],
        }
        for index, bar in enumerate(snapshot.bars)
    ]


def _chart(
    chart_id: str,
    chart_type: str,
    title: str,
    description: str,
    axes: dict[str, Any],
    series: list[dict[str, Any]],
    data: list[dict[str, Any]],
) -> dict[str, Any]:
    return {
        "chart_id": chart_id,
        "chart_spec_version": "MARKET_CHART_V1",
        "chart_type": chart_type,
        "title": title,
        "description": description,
        "axes": axes,
        "series": series,
        "data": data,
        "accessibility_summary": description,
    }


def _mermaid_price_chart(rows: list[dict[str, Any]]) -> dict[str, str]:
    display = [row for row in rows if row["sma_20"] is not None][-12:]
    labels = ", ".join(
        f'"{row["timestamp"][5:10]}"' for row in display
    )
    close = ", ".join(f'{row["close"]:g}' for row in display)
    ema = ", ".join(f'{row["ema_9"]:g}' for row in display)
    sma = ", ".join(f'{row["sma_20"]:g}' for row in display)
    values = [
        float(row[field])
        for row in display
        for field in ("close", "ema_9", "sma_20")
        if row[field] is not None
    ]
    lower = floor(min(values) / 50.0) * 50
    upper = ceil(max(values) / 50.0) * 50
    mermaid = "\n".join(
        (
            "```mermaid",
            "xychart-beta",
            f'    x-axis "Session (MM-DD)" [{labels}]',
            f'    y-axis "Index points" {lower:g} --> {upper:g}',
            f"    line [{close}]",
            f"    line [{ema}]",
            f"    line [{sma}]",
            "```",
        )
    )
    return {
        "chart_id": "price-structure-visible",
        "series_order": "Close, EMA 9, SMA 20",
        "mermaid": mermaid,
    }


def _mermaid_oi_chart(chain: ExpiryOptionChain) -> dict[str, str]:
    labels = ", ".join(f"{row.strike:g}" for row in chain.rows)
    call_oi = ", ".join(str(row.call_oi) for row in chain.rows)
    put_oi = ", ".join(str(row.put_oi) for row in chain.rows)
    maximum = max(max(row.call_oi, row.put_oi) for row in chain.rows)
    upper = ceil(maximum / 50000.0) * 50000
    mermaid = "\n".join(
        (
            "```mermaid",
            "xychart-beta",
            f'    x-axis "Strike" [{labels}]',
            f'    y-axis "Open interest (contracts)" 0 --> {upper:g}',
            f"    bar [{call_oi}]",
            f"    bar [{put_oi}]",
            "```",
        )
    )
    return {
        "chart_id": f"option-oi-{chain.expiry_id.casefold()}",
        "series_order": "Call OI, Put OI",
        "mermaid": mermaid,
    }


def build_market_chart_bundle(dataset: PaperMarketDataset) -> dict[str, Any]:
    snapshot = dataset.snapshot
    indicator_rows = _indicator_rows(snapshot)
    charts = [
        _chart(
            "price-structure",
            "CANDLESTICK_WITH_OVERLAYS",
            f"{snapshot.underlying} price structure",
            "Daily paper-data OHLC candles with EMA 9 and SMA 20 overlays.",
            {
                "x": {"field": "timestamp", "label": "Session"},
                "y": {"label": "Index points", "unit": "points"},
            },
            [
                {"kind": "candlestick", "fields": ["open", "high", "low", "close"]},
                {"kind": "line", "field": "ema_9", "label": "EMA 9"},
                {"kind": "line", "field": "sma_20", "label": "SMA 20"},
            ],
            indicator_rows,
        ),
        _chart(
            "volume",
            "COLUMN",
            f"{snapshot.underlying} volume",
            "Session volume accompanying the paper-data price series.",
            {
                "x": {"field": "timestamp", "label": "Session"},
                "y": {"field": "volume", "label": "Volume", "unit": "units"},
            },
            [{"kind": "column", "field": "volume", "label": "Volume"}],
            indicator_rows,
        ),
        _chart(
            "momentum-rsi",
            "LINE",
            f"{snapshot.underlying} RSI 14",
            "RSI 14 with reference levels at 30, 50, and 70.",
            {
                "x": {"field": "timestamp", "label": "Session"},
                "y": {"field": "rsi_14", "label": "RSI", "unit": "index", "domain": [0, 100]},
            },
            [
                {"kind": "line", "field": "rsi_14", "label": "RSI 14"},
                {"kind": "reference", "values": [30, 50, 70]},
            ],
            indicator_rows,
        ),
    ]
    for chain in snapshot.option_chains:
        chain_rows = [row.model_dump(mode="json") for row in chain.rows]
        suffix = chain.expiry_id.casefold().replace("_", "-")
        charts.extend(
            [
                _chart(
                    f"option-oi-{suffix}",
                    "GROUPED_COLUMN",
                    f"{chain.expiry_kind.title()} option OI",
                    f"Call and put open interest by strike for paper expiry {chain.expiry_date.isoformat()}.",
                    {
                        "x": {"field": "strike", "label": "Strike", "unit": "index points"},
                        "y": {"label": "Open interest", "unit": "contracts"},
                    },
                    [
                        {"kind": "column", "field": "call_oi", "label": "Call OI"},
                        {"kind": "column", "field": "put_oi", "label": "Put OI"},
                    ],
                    chain_rows,
                ),
                _chart(
                    f"option-oi-change-{suffix}",
                    "DIVERGING_COLUMN",
                    f"{chain.expiry_kind.title()} option OI change",
                    f"Call and put OI change by strike for paper expiry {chain.expiry_date.isoformat()}.",
                    {
                        "x": {"field": "strike", "label": "Strike", "unit": "index points"},
                        "y": {"label": "Change in OI", "unit": "contracts"},
                    },
                    [
                        {"kind": "column", "field": "call_oi_change", "label": "Call OI change"},
                        {"kind": "column", "field": "put_oi_change", "label": "Put OI change"},
                    ],
                    chain_rows,
                ),
                _chart(
                    f"iv-smile-{suffix}",
                    "MULTI_LINE",
                    f"{chain.expiry_kind.title()} implied-volatility smile",
                    f"Call and put IV by strike for paper expiry {chain.expiry_date.isoformat()}.",
                    {
                        "x": {"field": "strike", "label": "Strike", "unit": "index points"},
                        "y": {"label": "Implied volatility", "unit": "percent"},
                    },
                    [
                        {"kind": "line", "field": "call_iv", "label": "Call IV"},
                        {"kind": "line", "field": "put_iv", "label": "Put IV"},
                    ],
                    chain_rows,
                ),
            ]
        )
    markdown_visualizations = [_mermaid_price_chart(indicator_rows)]
    markdown_visualizations.extend(
        _mermaid_oi_chart(chain) for chain in snapshot.option_chains
    )
    return {
        "chart_bundle_contract": "GOVERNED_MARKET_CHART_BUNDLE_V1",
        "render_status": "RENDER_READY",
        "data_status": dataset.manifest.data_status,
        "dataset_id": dataset.manifest.dataset_id,
        "dataset_version": dataset.manifest.dataset_version,
        "dataset_hash": dataset.manifest.content_sha256,
        "provider_id": dataset.manifest.provider_id,
        "underlying": snapshot.underlying,
        "as_of": snapshot.as_of.isoformat(),
        "chart_count": len(charts),
        "charts": charts,
        "visible_markdown_chart_count": len(markdown_visualizations),
        "markdown_visualizations": markdown_visualizations,
        "decision_boundary": "NO_DIRECTIONAL_TRADE_DECISION",
        "broker_transmission_status": "NOT_SENT_TO_BROKER",
        "execution_status": "NOT_AN_EXECUTION",
    }


__all__ = [
    "ExpiryOptionChain",
    "MarketBar",
    "MarketDataError",
    "MarketDataProvider",
    "OptionChainRow",
    "PaperFileMarketDataProvider",
    "PaperMarketDataset",
    "PaperMarketSnapshot",
    "analyze_snapshot",
    "build_market_chart_bundle",
    "default_paper_provider",
]
