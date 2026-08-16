# Educational Knowledge Chat & Strategy Visualization

This overlay adds source-grounded options education to the governed AI Trading
Copilot without weakening the existing no-execution boundary.

## What changes

- `iron condor explain` routes to `STRATEGY_EDUCATION`.
- `show iron condor payoff chart` routes to `PAYOFF_VISUALIZATION`.
- Questions such as `what is option delta?` route to `GREEKS_EDUCATION`.
- Explicit simulation requests continue to use `ADVISORY_SIMULATION`.
- Educational requests are orchestrated by the Chief Agent, retrieved by the
  Knowledge Agent, and presented by the Learning Agent.
- Payoff charts use deterministic expiry-payoff calculations and expose both
  render-ready points and a Mermaid chart.
- Every released educational answer contains approved-source citations and the
  existing no-broker, no-execution, and no-mutation safety markers.

## Install on Windows

From `D:\AI Trading`, back up or commit your current work, then extract the ZIP
with paths preserved:

```powershell
Expand-Archive -Path ".\ai-trading-educational-chat-v1.zip" `
  -DestinationPath "." -Force
```

## Verify

```powershell
.\.venv\Scripts\python.exe -m pytest `
  .\runtime\tests\integration\test_educational_chat_workflow.py `
  -q

.\.venv\Scripts\python.exe -m pytest .\runtime\tests -q
```

## Smoke test

```powershell
@'
from langchain_core.messages import HumanMessage
from ai_option_runtime.langgraph_app import graph

for query in (
    "iron condor explain",
    "show iron condor payoff chart",
    "what is option delta?",
):
    result = graph.invoke({"messages": [HumanMessage(content=query)]})
    print(query, result["chat_intent"], result["status"])
    print(result["user_response"])
'@ | .\.venv\Scripts\python.exe -
```

Expected routing is `STRATEGY_EDUCATION`, `PAYOFF_VISUALIZATION`, and
`GREEKS_EDUCATION`; all three should return `COMPLETE` with
`simulation_result.status` equal to `NOT_RUN`.
