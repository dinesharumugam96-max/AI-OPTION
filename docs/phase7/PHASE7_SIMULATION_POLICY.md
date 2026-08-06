# Phase 7 Simulation Policy

## Policy identity

`P7-SIM-POLICY-001` version 1.0.0 controls the local simulator. It uses a
deterministic limit-fill rule, 5 basis points of slippage, a 0.65 fee per filled
contract, explicit tax, deterministic latency, and a local margin estimate.
Risk and Portfolio results may be no more than 300 simulated seconds old.

## Mandatory gates

A paper intent is considered only when all of these are true:

1. The exact policy and proposal identities resolve.
2. Risk is current and `PASS`; `VETO` always blocks.
3. Portfolio is current and `COMPATIBLE`.
4. The Trade Plan is `NOT_EXECUTABLE` and `NOT_TRANSMITTED`.
5. Quote evidence is admitted, usable and no-lookahead compliant.
6. Contract, quantity, side and limit fields satisfy the strict schema.

Rejected or expired gates create no shadow-ledger fill event. Cancellation is a
local simulated state transition only. Partial fills are capped by deterministic
available size and policy rules.

## Required truth on every simulation object

| Field | Fixed value |
|---|---|
| `simulation_status` | `SIMULATED_ONLY` |
| `broker_transmission_status` | `NOT_SENT_TO_BROKER` |
| `execution_status` | `NOT_AN_EXECUTION` |
| `portfolio_state` | `SIMULATED` |
| `application_status` | `PROJECTED_OR_SIMULATED_NOT_APPLIED` |

The simulator contains no broker authentication, broker API, account read,
order submission/modification/cancellation, cash/capital/collateral reservation,
real holdings update, real portfolio write, or autonomous-execution interface.
The margin value is a local estimate, not a reservation or production margin
calculation.

## Shadow ledger

Accepted simulated fills append immutable hash-linked events to an isolated
ledger. Reconstruction uses only that event stream, contract multipliers and
simulated marks. Checkpoint and terminal reconciliation verify the hash chain,
cash, positions and P&L. No result is applied to an actual portfolio.
