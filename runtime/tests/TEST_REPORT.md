# Runtime Test Report

- Execution date: 2026-08-06
- Environment: Python 3.12.13 on Linux audit environment
- Runtime version: 0.3.0
- Pytest command: `python -m pytest runtime/tests -ra`
- Result: **PASS - 115 tests, 0 failures, 0 errors, 0 skipped; 35 subtests passed**

| Suite | Result |
|---|---|
| Phase 5 foundation | PASS |
| Phase 6 agents and advisory chain | PASS |
| Phase 7 providers/reference/market | PASS - 13 tests |
| Phase 7 quantitative references | PASS - 5 tests |
| Phase 7 deterministic replay | PASS - 9 tests |
| Phase 7 simulation/shadow ledger | PASS - 15 tests |
| Phase 7 workflow/security/governance | PASS - 12 tests |
| Prompt governance and LangGraph integration | PASS - 3 tests |
| Full unit/contract/integration/workflow/security/regression suite | PASS - 115 tests |

Additional verification:

- In-memory syntax compilation: PASS - 126 Python source files.
- PEP 517 wheel build: PASS - `ai_trading_runtime-0.3.0-py3-none-any.whl`.
- Wheel SHA-256: `bc23ea63b2da156218d8bd27e6658dcf0585e7fc9b279484af1ffdfa9dfc6041`.
- Isolated install and smoke workflow: PASS - version 0.3.0, 11 agents,
  11 prompt hashes, 17 registries, evaluation PASS.
- LangGraph configuration, compiled graph import, chat invocation and
  simulation-only output: PASS.
- Required wheel inventory: PASS - Phase 7 modules, registries and synthetic
  dataset are included.
- Provider, reference hash, dataset hash, prompt/firewall, replay, no-lookahead,
  ledger and prohibited-capability validation: PASS.
- Static broker/order/network/mutation/secret scans: PASS - zero findings in
  the defined prohibited-client/entrypoint patterns.
- Structural Markdown and Git-root scope validation: PASS.
- Build and isolated-install artifacts were removed after verification.

Authoritative GitHub Actions result: **PASS** on Windows with Python 3.11 and
3.13. Both matrix jobs completed installation, LangGraph configuration
validation, compilation, 115 tests, and wheel build in
[Runtime tests run 42](https://github.com/dinesharumugam96-max/AI-OPTION/actions/runs/31077427199).
