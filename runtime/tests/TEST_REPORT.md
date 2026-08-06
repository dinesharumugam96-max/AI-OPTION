# Runtime Test Report

- Execution date: 2026-08-06
- Environment: Python 3.14.6 on Windows
- Runtime version: 0.3.0
- Pytest command: `python -B -m pytest runtime/tests --disable-warnings -ra`
- Result: **PASS - 112 tests, 0 failures, 0 errors, 0 skipped; 35 subtests passed**

| Suite | Result |
|---|---|
| Phase 5 foundation | PASS |
| Phase 6 agents and advisory chain | PASS |
| Phase 7 providers/reference/market | PASS - 13 tests |
| Phase 7 quantitative references | PASS - 5 tests |
| Phase 7 deterministic replay | PASS - 9 tests |
| Phase 7 simulation/shadow ledger | PASS - 15 tests |
| Phase 7 workflow/security/governance | PASS - 12 tests |
| Full unit/contract/integration/workflow/security/regression suite | PASS - 112 tests |

Additional verification:

- In-memory syntax compilation: PASS - 124 Python source files.
- PEP 517 wheel build: PASS - `ai_trading_runtime-0.3.0-py3-none-any.whl`.
- Wheel SHA-256: `2c0cbfddfc82b3f54a629226fd8c7eafb1dd34f24bce688e34149ec99fce4c72`.
- Isolated install and smoke workflow: PASS - version 0.3.0, 11 agents,
  11 prompt hashes, 17 registries, evaluation PASS.
- Required wheel inventory: PASS - Phase 7 modules, registries and synthetic
  dataset are included.
- Provider, reference hash, dataset hash, prompt/firewall, replay, no-lookahead,
  ledger and prohibited-capability validation: PASS.
- Static broker/order/network/mutation/secret scans: PASS - zero findings in
  the defined prohibited-client/entrypoint patterns.
- Structural Markdown and Git-root scope validation: PASS.
- Build and isolated-install artifacts were removed after verification.

Pytest emitted one non-failing cache warning because its cache directory could
not be created in the restricted workspace. No remote CI run is claimed; the
authoritative CI result exists only after these changes are pushed.
