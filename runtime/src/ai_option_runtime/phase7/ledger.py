"""Append-only simulated shadow-portfolio event ledger."""

from __future__ import annotations

from datetime import datetime

from runtime.monitoring import AuditLog
from runtime.schemas.phase7 import PaperFill, PaperOrderIntent, ShadowLedgerEvent, ShadowPortfolioState

from .hashing import ZERO_HASH, canonical_hash


class LedgerReconciliationError(ValueError):
    pass


class ShadowPortfolioLedger:
    GENESIS = ZERO_HASH

    def __init__(self, *, initial_cash: float, audit: AuditLog | None = None) -> None:
        if initial_cash <= 0:
            raise ValueError("initial shadow cash must be positive")
        self.initial_cash = float(initial_cash)
        self.audit = audit or AuditLog()
        self._events: list[ShadowLedgerEvent] = []

    @property
    def events(self) -> tuple[ShadowLedgerEvent, ...]:
        return tuple(self._events)

    def append_fill(self, intent: PaperOrderIntent, fill: PaperFill) -> ShadowLedgerEvent | None:
        if fill.paper_order_id != intent.paper_order_id:
            raise LedgerReconciliationError("fill and paper intent identities differ")
        if fill.status in {"REJECTED", "ACCEPTED"}:
            return None
        if fill.status == "CANCELLED":
            return self._append(event_type="SIMULATED_CANCELLATION", intent=intent, fill=fill, quantity_delta=0, cash_delta=0.0)
        if fill.fill_price is None or fill.filled_quantity <= 0:
            raise LedgerReconciliationError("filled simulation lacks price or quantity")
        signed_quantity = fill.filled_quantity if intent.side == "BUY" else -fill.filled_quantity
        gross_cash = fill.gross_notional if intent.side == "SELL" else -fill.gross_notional
        cash_delta = gross_cash - fill.fees - fill.taxes
        return self._append(event_type="SIMULATED_FILL", intent=intent, fill=fill, quantity_delta=signed_quantity, cash_delta=cash_delta)

    def checkpoint(self, *, correlation_id: str, causation_id: str, simulated_at: datetime) -> ShadowLedgerEvent:
        dummy_intent = PaperOrderIntent(paper_order_id=f"checkpoint:{len(self._events)+1}", correlation_id=correlation_id, causation_id=causation_id, created_at=simulated_at, instrument_id="CHECKPOINT", contract_id="CHECKPOINT", side="BUY", quantity=1, multiplier=1, limit_price=1, risk_result_id="CHECKPOINT", portfolio_result_id="CHECKPOINT")
        dummy_fill = PaperFill(fill_id="checkpoint", paper_order_id=dummy_intent.paper_order_id, status="CANCELLED", filled_quantity=0, remaining_quantity=1, gross_notional=0, fees=0, taxes=0, local_margin_estimate=0, simulated_at=simulated_at)
        return self._append(event_type="CHECKPOINT", intent=dummy_intent, fill=dummy_fill, quantity_delta=0, cash_delta=0.0)

    def _append(self, *, event_type: str, intent: PaperOrderIntent, fill: PaperFill, quantity_delta: int, cash_delta: float) -> ShadowLedgerEvent:
        previous_hash = self._events[-1].event_hash if self._events else self.GENESIS
        candidate = ShadowLedgerEvent(ledger_event_id=f"shadow:{len(self._events) + 1}:{intent.paper_order_id}", sequence=len(self._events) + 1, event_type=event_type, correlation_id=intent.correlation_id, causation_id=intent.causation_id, paper_order_id=intent.paper_order_id, instrument_id=None if event_type == "CHECKPOINT" else intent.instrument_id, multiplier=intent.multiplier, quantity_delta=quantity_delta, cash_delta=cash_delta, simulated_at=fill.simulated_at, previous_hash=previous_hash, event_hash=ZERO_HASH)
        digest = canonical_hash(candidate.model_dump(mode="json", exclude={"event_hash"}))
        event = candidate.model_copy(update={"event_hash": digest})
        self._events.append(event)
        self.audit.append(tenant_id="simulation", actor_id="shadow-ledger", action="ledger.append", target_id=event.ledger_event_id, outcome="appended", details={"sequence": event.sequence, "event_type": event.event_type, "application_status": event.application_status})
        return event

    def verify(self) -> bool:
        previous = self.GENESIS
        for index, event in enumerate(self._events, start=1):
            actual = canonical_hash(event.model_dump(mode="json", exclude={"event_hash"}))
            if event.sequence != index or event.previous_hash != previous or event.event_hash != actual:
                return False
            previous = event.event_hash
        return True

    def reconstruct(self, *, marks: dict[str, float] | None = None) -> ShadowPortfolioState:
        if not self.verify():
            raise LedgerReconciliationError("shadow-ledger hash chain is invalid")
        cash = self.initial_cash
        positions: dict[str, int] = {}
        multipliers: dict[str, float] = {}
        for event in self._events:
            cash += event.cash_delta
            if event.instrument_id:
                positions[event.instrument_id] = positions.get(event.instrument_id, 0) + event.quantity_delta
                multipliers[event.instrument_id] = event.multiplier
        prices = marks or {}
        market_value = sum(quantity * float(prices.get(instrument_id, 0.0)) * multipliers.get(instrument_id, 1.0) for instrument_id, quantity in positions.items())
        ledger_hash = self._events[-1].event_hash if self._events else self.GENESIS
        return ShadowPortfolioState(as_of_sequence=len(self._events), cash=cash, positions=positions, market_value=market_value, simulated_pnl=cash + market_value - self.initial_cash, ledger_hash=ledger_hash)

    @classmethod
    def verify_reconstruction(cls, events: tuple[ShadowLedgerEvent, ...], *, initial_cash: float, marks: dict[str, float] | None = None) -> ShadowPortfolioState:
        ledger = cls(initial_cash=initial_cash)
        ledger._events = list(events)
        return ledger.reconstruct(marks=marks)
