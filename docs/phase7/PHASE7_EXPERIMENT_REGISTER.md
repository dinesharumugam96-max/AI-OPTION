# Phase 7 Experiment Register

## Registered experiment

| Field | Value |
|---|---|
| Experiment ID/version | `P7-EXP-001` / 1.0.0 |
| Dataset | `P7-SYNTH-MARKET-001` / 1.0.0 |
| Replay | `P7-REPLAY-001` / 1.0.0 |
| Simulation policy | `P7-SIM-POLICY-001` / 1.0.0 |
| Model manifest | `P7-MODEL-REFERENCE-001` / 1.0.0 |
| Initial simulated cash | 100,000.00 |
| Tags | synthetic, offline, simulation-only |
| Production approval | false |

The experiment binds exact manifest versions, hashes and policies. Its evaluator
requires successful replay, no-lookahead compliance, ledger reconciliation,
Risk PASS, Portfolio COMPATIBLE, and true no-broker/no-order/no-mutation/
no-execution assertions.

## Executed local reference result

The deterministic reference run processed 8 market events, created 2 replay
checkpoints and 1 simulated fill. It produced 0.65 in fees, ending simulated
cash of 99,399.05, marked value of 595.00 and simulated P&L of -5.95. The
evaluation result was `PASS`; Risk was `PASS`, Portfolio was `COMPATIBLE`, the
fill status was `FILLED`, and the ledger reconciled.

These values describe only the bundled synthetic fixture. They are not evidence
of trading performance, investment suitability, production readiness, or a
real execution outcome.

## Reproducibility controls

- Exact dataset identity/version/SHA-256.
- Strict event ordering and simulated receipt clock.
- Seed 17 and declared duplicate/late-event policy.
- No-lookahead checks on every event.
- Deterministic replay checkpoints and reproducibility hash.
- Deterministic paper-fill and shadow-ledger hashes.
- Audit, metric, correlation and causation records.
