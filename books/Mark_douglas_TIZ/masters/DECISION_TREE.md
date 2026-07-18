# Strategy Decision Tree

## Scope boundary

The source chapters do not map market direction, implied volatility, risk tolerance, and time horizon to named options strategies. This tree therefore selects only the source-supported execution approach; all options-strategy selection branches are marked **Not covered in the source chapters**.

```text
Start
├─ Do you have a precisely defined, tested edge?
│  ├─ No → Do not select a strategy from this source.
│  │       Define and test an edge first. [Chs. 7, 11]
│  └─ Yes
│     ├─ Is risk predefined and fully acceptable for every trade in a ≥20-trade sample?
│     │  ├─ No → Reduce size or use a simulator; do not loosen the stop. [Ch. 11]
│     │  └─ Yes → Trade every valid occurrence mechanically; judge the sample, not one trade. [Ch. 11]
│     │
│     └─ Has the market made partial profit available?
│        ├─ Yes → Scale out; after the second portion, move the remainder's stop to breakeven. [Ch. 11]
│        └─ No → Follow the predefined stop/exit plan without fear, hope, or rule changes.
│
└─ Need a choice based on direction, implied volatility, time horizon, or named options payoff?
   → Not covered in the source chapters.
```

Market direction can be a filter within a defined edge (the Chapter 11 example uses trend as a filter), but no directional options strategy-selection rules are supplied. [Ch. 11](enriched/chapter-11.md)
