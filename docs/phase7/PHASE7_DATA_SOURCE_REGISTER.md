# Phase 7 Data Source Register

## Registered source

| Dataset | Version | Provider | Content | Events | SHA-256 | Approval |
|---|---|---|---|---:|---|---|
| `P7-SYNTH-MARKET-001` | 1.0.0 | `historical.file` 1.0.0 | Synthetic bars and option quotes for `XYZ` / `CON-XYZ-C100` | 8 | `136addba1090ef6ec3e44add983089dc3a5edb9036d68a1a2228695fe812fd09` | Not production-approved |

The source is `runtime/configuration/datasets/phase7_synthetic_market.jsonl`.
It is deterministic, offline and supplied only for tests and reference
simulation. It is not market-vendor data and makes no real-market coverage,
licensing, jurisdiction, timeliness, or completeness claim.

## Evidence lineage

Each source record follows this chain:

`dataset manifest -> verified file hash -> immutable raw bytes -> raw-evidence hash -> schema/provider/timestamp checks -> normalized event -> quality classification`

Raw evidence retains provider ID/version, dataset ID/version/hash, event and
receipt times, instrument or contract identity, an immutable payload, and its
own canonical hash. Normalization is rejected for changed dataset hashes,
unknown sources, crossed quotes, future event times, or unresolved reference
versions. Stale data is explicitly qualified rather than silently treated as
current.

## Reference data bound to the source

| Register | Version | Contents |
|---|---|---|
| Instrument Master | 1.0.0 | Two synthetic records: underlying and option instrument |
| Contract Master | 1.0.0 | One European cash-settled call contract, multiplier 100 |
| Trading Calendar | 1.0.0 | `XTEST`, UTC weekday day session |

Each register has a registry hash and per-record hashes. Cross-links, validity,
calendar identity and exact requested versions are checked before use; mixed,
missing, stale or conflicting versions fail closed.
