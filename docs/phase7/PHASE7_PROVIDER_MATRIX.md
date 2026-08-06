# Phase 7 Provider Matrix

## Admission summary

Exactly two offline providers are admitted. Admission is version-, capability-,
agent-, authority-, and status-exact; everything else is denied. Neither
provider has network, persistent-write, broker, order, or execution capability.

| Provider | Version | Capability | Adapter | Data classes | Agents | Authority | Access | Jurisdiction | Status |
|---|---|---|---|---|---|---|---|---|---|
| `historical.file` | 1.0.0 | historical market data | `HistoricalFileProvider` | bar, quote | Market, Volatility, Greeks | observe | local file | `DATASET_MANIFEST_REQUIRED` | ADMITTED |
| `carry.mock` | 1.0.0 | rates/dividend/borrow/carry | `MockCarryProvider` | rates, dividend, borrow, carry | Greeks, Volatility, Risk | observe | in memory | `SYNTHETIC_TEST_ONLY` | ADMITTED |

Both declare event-time timestamp semantics, explicit freshness rules, and an
audit requirement. Provider records are validated as strict typed contracts.
Secret-bearing keys are rejected by the registry loader.

## Admission controls

- Unknown provider IDs or versions fail closed.
- A declared capability cannot be substituted for another capability.
- Calling agent and authority must exactly match the manifest allowlists.
- An unadmitted provider cannot supply evidence.
- A filename or provider assertion is not admission proof; the exact provider
  record, dataset manifest and file hash must all resolve.
- Network, persistent write, broker, order and execution flags must be false.
- Provider admission and evidence reads emit audit records.

No provider in this matrix is production-approved. `historical.file` is bound
to the package-contained synthetic fixture, and `carry.mock` is test-only.
