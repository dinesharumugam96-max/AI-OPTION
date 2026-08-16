# Expiry Decision Engine — Paper Decision Support V1

This cumulative overlay includes Educational Chat, Market Data & Professional
Charting, and Professional Multi-Source Analysis, then adds the governed
weekly/monthly Expiry Decision Engine.

## Delivered capability

- A hash-verified decision policy admitting exactly six outcomes: `CALL`,
  `PUT`, `DEFINED_RISK_SPREAD`, `NEUTRAL_STRUCTURE`, `WAIT`, and `NO_TRADE`.
- Weekly/monthly comparison using only supplied expiry dates, option volume,
  bid/ask spread, OI balance, time buffer, and known-event buffer.
- Transparent decision gates for data quality, directional strength,
  confidence, event risk, contrary evidence, and critical reference coverage.
- Explicit visibility of eligible and ineligible assessment candidates with
  blockers; scores are not probabilities or expected returns.
- Chief-owned orchestration preserving Market, Volatility, Strategy, and Risk
  Agent evidence.
- Three frontend-ready chart specifications and two Mermaid charts directly in
  the chat response.
- No hardcoded lot size, strike interval, expiry rule, margin, or contract
  specification. No broker capability, execution, or portfolio mutation.

## Deterministic reference outcome

For the supplied paper fixture, the engine returns `WAIT` because:

- aggregate evidence is mixed at `+5.05`;
- confidence is moderate at `0.55`;
- a known high-impact event is pending;
- cross-domain evidence conflicts remain unresolved; and
- Greeks, official contract specifications, and margin references are missing.

No executable expiry is selected while `WAIT` is active. Monthly ranks above
weekly only as the first paper reference for re-evaluation.

## Install on Windows

From `D:\AI Trading`, back up or commit the current project and extract the ZIP:

```powershell
Expand-Archive -Path ".\ai-trading-expiry-decision-v1.zip" `
  -DestinationPath "." -Force
```

## Focused verification

```powershell
.\.venv\Scripts\python.exe -m pytest `
  .\runtime\tests\integration\test_expiry_decision_engine.py `
  .\runtime\tests\integration\test_professional_analysis_engine.py `
  .\runtime\tests\integration\test_market_intelligence_charting.py `
  .\runtime\tests\integration\test_educational_chat_workflow.py `
  -q
```

## Full verification

```powershell
.\.venv\Scripts\python.exe -m pytest .\runtime\tests -q
```

The verified reference result is 541 collected runtime tests passing.

## Chat smoke test

```powershell
@'
from langchain_core.messages import HumanMessage
from ai_option_runtime.langgraph_app import graph

query = (
    "For NIFTY weekly versus monthly expiry, assess Call, Put, spread, "
    "neutral, Wait or No-Trade using paper data"
)
result = graph.invoke({"messages": [HumanMessage(content=query)]})

decision = result["chat_result"]["expiry_decision"]
print(result["chat_intent"])
print(result["status"])
print(result["response_scope_status"])
print(decision["assessment"])
print(decision["selected_expiry"])
print(decision["reevaluation_expiry_reference"]["expiry_kind"])
print(result["user_response"])
'@ | .\.venv\Scripts\python.exe -
```

Expected values are `EXPIRY_DECISION`, `COMPLETE`,
`PAPER_EXPIRY_DECISION_SUPPORT_ONLY`, `WAIT`, `None`, and `MONTHLY`.

## Next milestone boundary

The next milestone is backtesting and paper evaluation. It must replay the
decision policy without look-ahead, measure abstention and outcome quality,
compare weekly/monthly decisions across multiple regimes, and calibrate
thresholds before any production/live connector is considered. Live data and
broker execution remain separate future milestones.
