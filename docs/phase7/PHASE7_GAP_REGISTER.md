# Phase 7 Gap Register

## Open gaps and preserved conflicts

| ID | Gap | Impact | Required disposition |
|---|---|---|---|
| GAP-P7-001 | Precedence names `agents/Agent_Framework/`, but the repository contains root `Agent_Framework/`. | Documentary path mismatch. | Governance owner confirms or corrects the canonical path; source was not rewritten. |
| GAP-P7-002 | `docs/phase5/` is absent. | Phase 5 documentary input cannot be inspected at the declared path. | Restore or formally retire the missing evidence pack. |
| GAP-P7-003 | All admitted Phase 7 data is synthetic/offline. | No production market-data validity, entitlement, licensing or jurisdiction evidence. | Admit a governed read-only dataset/provider only after legal, security and data-quality review. |
| GAP-P7-004 | Model manifest and fixtures are reference-only and not production-approved. | No independent model certification. | Complete independent quantitative validation, approval and change controls. |
| GAP-P7-005 | Calendar, reference data and contract coverage are synthetic and narrow. | No exchange-holiday, corporate-action or broad contract coverage. | Add independently validated versioned reference sources and test grids. |
| GAP-P7-006 | Local margin is an illustrative estimate. | Must not be interpreted as broker, regulatory or portfolio margin. | Define and independently validate any future simulation-only margin model. |
| GAP-P7-007 | The design corpus contains 1,003 formal cases; the executable suite is representative rather than one-to-one. | Some documented cases remain manual or unautomated. | Build a traceable case-to-test coverage program. |
| GAP-P7-008 | Phase 4 documents contain historical statements that the runtime was not implemented or executed. | Documentary status differs from later runtime evidence. | Preserve Phase 4; issue an approved superseding cross-reference rather than rewriting history. |
| GAP-P7-009 | Local validation is not an independent security, model-risk, compliance or remote-CI approval. | Release governance remains incomplete. | Obtain independent review and authoritative CI evidence before promotion. |

## Intentional non-capabilities

Broker connectivity, real order lifecycle, account/capital access, portfolio
mutation and execution are prohibited scope boundaries, not implementation
backlog for Phase 7. They must not be inferred as the next automatic phase.

## Resolved during Phase 7

- Provider, dataset, reference-data, model, replay, simulation and experiment
  registries were created with exact versions and fail-closed loaders.
- The initial absence of pytest is resolved only if the final validation report
  records a successful pytest installation and execution; otherwise it remains
  a tooling gap rather than a falsely claimed PASS.
