# Phase 7 Implementation Plan

## Objective and hard boundary

Phase 7 adds governed, deterministic historical-market replay and local paper
simulation to the advisory runtime. It remains simulation-only: no broker
authentication or connectivity, real account access, real order lifecycle,
capital reservation, holdings mutation, autonomous execution, or real-money
trading is present.

## Delivery map

| ID | Activity | Implemented evidence | Status |
|---|---|---|---|
| P7-001 | Preflight and governance | `PHASE7_PREFLIGHT_REPORT.md`, fail-closed implementation sequence | Complete |
| P7-002 | Provider Registry and admission | `configuration/provider_registry.yaml`, `phase7/providers.py` | Complete |
| P7-003 | Instrument and Contract Master | Versioned registries and `phase7/reference_data.py` | Complete |
| P7-004 | Trading Calendar service | `trading_calendar.yaml`, simulated-time calendar service | Complete |
| P7-005 | Historical market-data adapter | Hash-bound, package-local JSONL adapter | Complete |
| P7-006 | Carry provider interfaces | Deterministic rates/dividend/borrow/carry mock | Complete |
| P7-007 | Market quality pipeline | Immutable raw evidence, validation, normalization, quality | Complete |
| P7-008 | Quantitative reference validation | Independent frozen Greeks, IV and realised-volatility fixtures | Complete |
| P7-009 | Historical replay | Manifest-bound deterministic replay and checkpoints | Complete |
| P7-010 | Paper fill simulator | Local Risk/Portfolio-gated fill policy | Complete |
| P7-011 | Shadow ledger | Append-only hash chain, reconstruction, reconciliation | Complete |
| P7-012 | Advisory simulation workflow | Seven agents through evaluation, using replay time | Complete |
| P7-013 | Experiments and evaluation | Versioned manifest, evaluator and result | Complete |
| P7-014 | Monitoring and traceability | Shared audit, metrics, traces, evidence hashes | Complete |
| P7-015 | Tests | 54 Phase 7 tests plus the full baseline | Complete locally |

## Implementation sequence and gates

1. Reconcile Phase 5/6 contracts, prompts, registries, security and packaging.
2. Admit only explicit offline providers and hash-bound sources.
3. Validate immutable reference and dataset identity before normalization.
4. Validate quantitative methods only against exact model manifests and
   independent frozen values.
5. Replay strictly ordered events with a simulated clock and no lookahead.
6. Require current Risk PASS and Portfolio COMPATIBLE decisions before any
   local fill simulation.
7. Append simulated events to a separate shadow ledger and reconstruct state.
8. Evaluate reproducibility, quality and safety assertions; run all release
   gates and record actual results.

Unknown providers, versions, datasets, models, policies, authority grants, or
conflicting evidence fail closed. Production approval is deliberately outside
this phase.
