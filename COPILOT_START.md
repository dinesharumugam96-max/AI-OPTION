# Phase 7 Mermaid Copilot — Start Here

The repository now exposes a user-facing graph aligned to the approved Mermaid topology:

User -> Chief -> Workflow -> Specialist Analysis Join -> Risk Gate -> Trade Planner -> Portfolio Review -> Chief Synthesis -> User.

Research and Learning remain optional paths and are not silently inserted into the critical decision path.

## Run locally

From PowerShell:

    cd "D:\\AI Trading"
    .\\.venv\\Scripts\\Activate.ps1

Then:

    python -m scripts.run_mermaid_copilot "Run the Phase 7 admitted simulation"

For the NIFTY paper workflow:

    python -m scripts.run_mermaid_copilot "Analyze the admitted NIFTY paper snapshot"

The deterministic Phase 7 simulation path does not require an LLM. The conversational_copilot uses the OpenAI API when you interact with it.

## LangGraph Studio

The langgraph configuration registers mermaid_copilot alongside the existing graphs.

Start:

    .\\.venv\\Scripts\\langgraph.exe dev --config .\\langgraph.json

Open the local LangGraph Studio URL and select mermaid_copilot.

## Current capability

- Run the admitted Phase 7 simulation.
- Join Market, Volatility, Greeks, Strategy, Risk, Trade Planner and Portfolio evidence.
- Enforce Risk -> Planner -> Portfolio ordering.
- Produce a compact Chief synthesis.
- Expose replay, dataset and shadow-ledger hashes.
- Fail closed on missing specialist evidence or unsafe execution claims.

## Explicit boundary

- No broker connection.
- No real order creation or transmission.
- No real portfolio mutation.
- No live market data.
- No claim that a simulated fill is a real execution.
