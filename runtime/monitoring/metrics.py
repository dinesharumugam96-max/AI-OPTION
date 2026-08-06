"""Small in-process metric collector for adapters and tests."""

from collections import defaultdict
from threading import RLock


class Metrics:
    def __init__(self) -> None:
        self._counters: dict[tuple[str, tuple[tuple[str, str], ...]], float] = defaultdict(float)
        self._histograms: dict[tuple[str, tuple[tuple[str, str], ...]], list[float]] = defaultdict(list)
        self._lock = RLock()

    @staticmethod
    def _key(name: str, labels: dict[str, str]) -> tuple[str, tuple[tuple[str, str], ...]]:
        return name, tuple(sorted(labels.items()))

    def increment(self, name: str, amount: float = 1.0, **labels: str) -> None:
        with self._lock:
            self._counters[self._key(name, labels)] += amount

    def observe(self, name: str, value: float, **labels: str) -> None:
        with self._lock:
            self._histograms[self._key(name, labels)].append(value)

    def snapshot(self) -> dict[str, dict]:
        with self._lock:
            counters = {f"{name}{dict(labels)}": value for (name, labels), value in self._counters.items()}
            histograms = {f"{name}{dict(labels)}": {"count": len(values), "sum": sum(values), "min": min(values), "max": max(values)} for (name, labels), values in self._histograms.items() if values}
            return {"counters": counters, "histograms": histograms}
