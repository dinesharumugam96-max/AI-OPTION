# Market Data & Professional Charting — Paper Data V1

This cumulative overlay includes the Educational Chat V1 milestone and adds the
first professional market-data/charting milestone to the governed AI Trading
Copilot.

## Delivered capability

- Provider-neutral paper market-data contracts with strict OHLC, quote,
  timestamp, expiry, and hash validation.
- One approved deterministic NIFTY 50 paper snapshot with 30 daily bars and
  separate weekly and monthly illustrative option chains.
- EMA 9, SMA 20, RSI 14, ATR 14, recent price references, PCR OI, OI-change
  PCR, call/put OI walls, ATM IV, option volume, spread, and maximum-pain
  reference calculations.
- Nine frontend-ready charts: candlesticks with overlays, volume, RSI, and
  weekly/monthly OI, OI-change, and IV-smile charts.
- Three Mermaid charts included directly in the chat response: price structure,
  weekly option OI, and monthly option OI.
- Chief-owned chat route using `AGT-MKT-001`, data evidence, safety audit, and
  privacy-safe observability.
- No live data, broker access, execution, Call/Put recommendation, strategy
  selection, or portfolio mutation.

## Install on Windows

From `D:\AI Trading`, back up or commit the current project and extract the ZIP:

```powershell
Expand-Archive -Path ".\ai-trading-market-intelligence-charting-v1.zip" `
  -DestinationPath "." -Force
```

## Focused verification

```powershell
.\.venv\Scripts\python.exe -m pytest `
  .\runtime\tests\integration\test_market_intelligence_charting.py `
  .\runtime\tests\integration\test_educational_chat_workflow.py `
  -q
```

## Full verification

```powershell
.\.venv\Scripts\python.exe -m pytest .\runtime\tests -q
```

The verified reference result is 504 collected runtime tests passing.

## Chat smoke test

```powershell
@'
from langchain_core.messages import HumanMessage
from ai_option_runtime.langgraph_app import graph

query = "Show NIFTY technical and option-chain charts using paper data"
result = graph.invoke({"messages": [HumanMessage(content=query)]})

print(result["chat_intent"])
print(result["status"])
print(result["response_scope_status"])
print(result["chat_result"]["chart_bundle"]["chart_count"])
print(result["user_response"])
'@ | .\.venv\Scripts\python.exe -
```

Expected values are `MARKET_CHART_ANALYSIS`, `COMPLETE`,
`PAPER_MARKET_ANALYSIS_ONLY`, and chart count `9`.

## Next milestone boundary

The charting result is deliberately descriptive. The next milestone adds the
professional multi-source analysis engine for technical, volatility, options,
sentiment, fundamental, event, and contrary-evidence synthesis. Only a later
expiry-decision milestone may emit governed Call, Put, spread, neutral, Wait,
or No-Trade assessments.
