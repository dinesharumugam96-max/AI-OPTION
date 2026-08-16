# Professional Multi-Source Analysis Engine — Paper Data V1

This cumulative overlay includes Educational Chat V1 and Market Data &
Professional Charting V1, then adds governed multi-source evidence synthesis to
the AI Trading Copilot.

## Delivered capability

- A hash-verified, deterministic NIFTY 50 paper context aligned to the existing
  paper market snapshot at `2026-02-12T10:00:00Z`.
- Six analysis domains: technical, options positioning, volatility, sentiment,
  fundamentals, and known event risk.
- Five explicit directional weights totaling 1.0; event risk affects confidence
  but is never converted into a fabricated directional forecast.
- Bounded evidence scores, a weighted evidence result, transparent confidence
  deductions, source-freshness register, unknowns, conflicts, and a contrary-
  evidence register.
- Descriptive weekly/monthly expiry evidence without selecting an expiry.
- Four render-ready professional chart specifications plus two Mermaid charts
  directly visible in chat.
- Chief-owned orchestration using `AGT-MKT-001` and `AGT-VOL-001`, with preserved
  specialist evidence and privacy-safe observability.
- No current-market claim, Call/Put or strategy selection, expiry selection,
  broker access, execution, or real portfolio mutation.

## Install on Windows

From `D:\AI Trading`, back up or commit the current project and extract the ZIP:

```powershell
Expand-Archive -Path ".\ai-trading-professional-analysis-v1.zip" `
  -DestinationPath "." -Force
```

## Focused verification

```powershell
.\.venv\Scripts\python.exe -m pytest `
  .\runtime\tests\integration\test_professional_analysis_engine.py `
  .\runtime\tests\integration\test_market_intelligence_charting.py `
  .\runtime\tests\integration\test_educational_chat_workflow.py `
  -q
```

## Full verification

```powershell
.\.venv\Scripts\python.exe -m pytest .\runtime\tests -q
```

The verified reference result is 520 collected runtime tests passing.

## Chat smoke test

```powershell
@'
from langchain_core.messages import HumanMessage
from ai_option_runtime.langgraph_app import graph

query = (
    "Analyze NIFTY using technicals, option chain, volatility, sentiment, "
    "fundamentals and events using paper data"
)
result = graph.invoke({"messages": [HumanMessage(content=query)]})

print(result["chat_intent"])
print(result["status"])
print(result["response_scope_status"])
print(result["chat_result"]["multi_source_synthesis"]["aggregate_evidence"])
print(result["chat_result"]["multi_source_synthesis"]["decision_status"])
print(result["user_response"])
'@ | .\.venv\Scripts\python.exe -
```

Expected values are `PROFESSIONAL_ANALYSIS`, `COMPLETE`,
`PAPER_MULTI_SOURCE_ANALYSIS_ONLY`, `MIXED_EVIDENCE`, and
`NO_TRADE_OR_EXPIRY_DECISION` for the supplied deterministic fixture.

## Next milestone boundary

The next milestone is the Expiry Decision Engine. It may consume this audited
evidence package to compare weekly versus monthly expiry and emit one governed
assessment from Call, Put, spread, neutral, Wait, or No-Trade. It must still
fail closed when live prices, Greeks, liquidity, event outcomes, official
contract specifications, margins, or other required inputs are missing or
stale. Live connectors and broker execution remain later, separate milestones.
