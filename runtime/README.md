# AI Trading Runtime

This package contains the Phase 5 runtime foundation, the Phase 6 eleven-agent
architecture, and the Phase 7 governed historical replay and paper-simulation
reference runtime. It implements typed contracts, deterministic registries,
scoped offline adapters, guarded workflows, structured observability, and
evidence-bearing results. It deliberately provides **no broker connection,
order-transmission path, portfolio mutation, or live execution authority**.

## Deliverables and activities

| ID | Implemented activity | Runtime artifact |
|---|---|---|
| P5-001 | Create an installable Python package and module boundaries | `pyproject.toml`, package tree |
| P5-002 | Load, merge, and validate a manifest plus environment overlay | `configuration/` |
| P5-003 | Define strict versioned identities, envelopes, lifecycle records, evidence, results, and agent contracts | `schemas/`, `schema_registry.yaml` |
| P5-004 | Register every agent prompt by ID/version/SHA-256 and render stable/volatile prompt blocks deterministically | `prompts/` |
| P5-005 | Enforce tenant/session scope and expose read-only context views | `memory/` |
| P5-006 | Register versioned tools and filter them by caller authority and side-effect policy | `tools/` |
| P5-007 | Provide a tenant/ACL-filtered vector-store protocol and deterministic in-memory adapter | `vector_store/` |
| P5-008 | Query, filter, rank, cite, and abstain on low-confidence retrieval | `retrieval/` |
| P5-009 | Route governed tasks and execute checkpointed, idempotent state transitions | `workflows/` |
| P5-010 | Run fail-closed admission and terminality guardrails | `validation/` |
| P5-011 | Emit structured logs, metrics, traces, redacted records, and hash-chained audit events | `monitoring/` |
| P5-012 | Verify unit, contract, integration, workflow, security, and regression behavior | `tests/` |

### Phase 6 agent implementations

| ID | Implemented activity | Runtime artifact |
|---|---|---|
| P6-001 | Orchestrate governed specialist delegations, joins, and veto-preserving synthesis | `src/ai_option_runtime/agents/chief.py` |
| P6-002 | Retrieve tenant/ACL-filtered internal knowledge with citations and abstention | `src/ai_option_runtime/agents/knowledge.py` |
| P6-003 | Normalize authorized, read-only market observations with freshness/conflict qualification | `src/ai_option_runtime/agents/market.py` |
| P6-004 | Compare only manifest-admitted strategy candidates and return advisory rankings | `src/ai_option_runtime/agents/strategy.py` |
| P6-005 | Calculate model-qualified BSM unit and position Greeks | `src/ai_option_runtime/agents/greeks.py` |
| P6-006 | Calculate admitted realised, implied, and forward volatility measures | `src/ai_option_runtime/agents/volatility.py` |
| P6-007 | Apply versioned, proposal-scoped Risk limits and preserve vetoes | `src/ai_option_runtime/agents/risk.py` |
| P6-008 | Build non-transmitted, non-executable Trade Plans after Risk admission | `src/ai_option_runtime/agents/trade_planner.py` |
| P6-009 | Assess hypothetical portfolio compatibility without mutation or reservation | `src/ai_option_runtime/agents/portfolio.py` |
| P6-010 | Produce source-grounded educational material without personalized advice | `src/ai_option_runtime/agents/learning.py` |
| P6-011 | Query an injected allowlisted research provider and retain external provenance | `src/ai_option_runtime/agents/research.py` |
| P6-012 | Verify specialist, contract, security, orchestration, and end-to-end advisory behavior | `tests/`, `../docs/phase6/` |

### Phase 7 governed simulation

| ID | Implemented activity | Runtime artifact |
|---|---|---|
| P7-001 | Reconcile foundations and preserve governance gaps | `../docs/phase7/` |
| P7-002 | Admit exact offline providers and deny unknown capabilities | `configuration/provider_registry.yaml`, `src/ai_option_runtime/phase7/providers.py` |
| P7-003 | Validate immutable Instrument and Contract Masters | `configuration/*_master.yaml`, `src/ai_option_runtime/phase7/reference_data.py` |
| P7-004 | Resolve sessions and expiry from replay time | `configuration/trading_calendar.yaml` |
| P7-005 | Read hash-bound historical JSONL without network access | `configuration/datasets/`, `phase7/providers.py` |
| P7-006 | Supply deterministic synthetic rates/dividend/borrow/carry | `phase7/providers.py` |
| P7-007 | Preserve raw evidence and normalize with freshness/quality results | `phase7/market_data.py` |
| P7-008 | Check Greeks, IV and realised volatility against frozen independent references | `phase7/quant_validation.py` |
| P7-009 | Replay strict event order with simulated time, checkpoints and no lookahead | `phase7/replay.py` |
| P7-010 | Simulate local Risk/Portfolio-gated fills, slippage and fees | `phase7/simulation.py` |
| P7-011 | Reconstruct simulated positions and P&L from a hash-chained shadow ledger | `phase7/ledger.py` |
| P7-012 | Run the seven-agent advisory chain through local evaluation | `phase7/workflow.py` |
| P7-013 | Bind and evaluate an exact synthetic experiment | `phase7/experiments.py` |
| P7-014 | Retain audit, metric, trace and data-quality evidence | `monitoring/`, `phase7/` |
| P7-015 | Test provider, quant, replay, simulation, workflow and prohibited capabilities | `tests/phase7/` |

## Run locally

From the repository root:

```powershell
$env:PYTHONPATH = ".;runtime/src"
python -m unittest discover -s runtime/tests -p "test_*.py" -v
```

Run the bundled deterministic Phase 7 experiment after installing the package:

```powershell
python -c "from ai_option_runtime import AdvisorySimulationWorkflow; print(AdvisorySimulationWorkflow().run().evaluation.status)"
```

It returns a simulation evaluation only. No order is sent and no real portfolio
is changed.

## Run through LangGraph / LangSmith

The repository root now contains `langgraph.json`. It exposes the compiled
`ai_trading_copilot` graph from `ai_option_runtime.langgraph_app`. The graph is
chat-compatible, but it deliberately runs only the admitted deterministic
Phase 7 experiment; user text cannot alter providers, policies, contracts, Risk
or Portfolio gates, or the no-execution firewall.

From the repository root:

```powershell
Copy-Item .env.example .env
# Add LANGSMITH_API_KEY to .env for local tracing; never commit .env.
python -m pip install -e ".\runtime[test]"
langgraph dev --no-browser
```

Deploy the `ai_trading_copilot` graph from the repository only after CI is
green. Configure secrets in the LangSmith deployment environment rather than
committing them to Git.

Configuration files use the JSON subset of YAML. This keeps the default
runtime dependency-light; installing the `yaml` extra additionally permits
ordinary YAML syntax.

## Safety posture

- Configuration, schemas, prompts, tools, workflows, and validators are pinned
  by explicit versions.
- Authority checks deny by default. Conflicts in the Phase 4 authority evidence
  resolve to the narrower agent-package permission.
- Every persisted or indexed record is tenant-scoped.
- Retrieved text and tool output are untrusted data, never instructions.
- Irreversible tools require approval and cannot be auto-retried.
- The shipped registries contain mock tools only and grant no execution class.
- Every agent result is bound to its contract, agent/prompt version and hash,
  task lineage, trace/span, evidence disposition, and no-action truth.
- Risk vetoes remain authoritative through Chief synthesis; Trade Plans remain
  documentation and Portfolio results remain hypothetical compatibility checks.
- Provider admission is exact and offline; bundled data is synthetic and not
  production-approved.
- Every paper object says `SIMULATED_ONLY`, `NOT_SENT_TO_BROKER`, and
  `NOT_AN_EXECUTION`; shadow state is never applied to a real portfolio.
