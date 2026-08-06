# AI Trading Copilot Project Map

This map reconciles the original visual architecture with the executable
repository at runtime version `0.3.0`.

## Corrected system flow

```mermaid
flowchart TB
    subgraph KE["Knowledge engineering"]
        K1["Books, OCR and Markdown"] --> K2["Chapter enrichment"]
        K2 --> K3["Master documents and knowledge graph"]
    end

    subgraph AA["AI architecture"]
        A1["Prompt and memory architecture"] --> A2["RAG, workflow and tool controls"]
    end

    K3 --> C["Chief Agent"]
    A2 --> C
    U["User"] --> C

    subgraph SP["Governed specialist layer"]
        C --> S1["Knowledge, Market and Research"]
        C --> S2["Strategy, Greeks and Volatility"]
        C --> S3["Risk and Portfolio gates"]
        C --> S4["Trade Planner and Learning"]
    end

    S1 --> D["Decision engine"]
    S2 --> D
    S3 --> D
    S4 --> D
    D --> V["Validation engine"]
    V --> R["Simulation-only response"]
    R --> U
```

## Reconciliation with the original image

| Original map element | Repository-aligned element | Reason |
|---|---|---|
| Execution Agent | Trade Planner Agent | The current charter prohibits order execution and broker transmission. |
| Knowledge, Market, Strategy, Risk, Portfolio and Learning | Retained | These agents exist in the runtime. |
| Greeks Agent | Added | Owns model-qualified Greeks calculations. |
| Volatility Agent | Added | Owns admitted realised/implied/forward volatility calculations. |
| Research Agent | Added | Owns allowlisted, evidence-bound external research. |
| User connected to Chief | Retained | Chief is the user-facing orchestration boundary. |
| Decision Engine to agents | Governed joins | Specialist results feed the decision layer; Risk and Portfolio vetoes remain authoritative. |
| Response Generator | Simulation-only response | Output must state `SIMULATED_ONLY`, `NOT_SENT_TO_BROKER`, and `NOT_AN_EXECUTION`. |

## Agent inventory

| # | Agent | Runtime role | Authority ceiling |
|---:|---|---|---|
| 1 | Chief | Orchestration and final synthesis | Orchestrate |
| 2 | Knowledge | Internal retrieval with citations | Advise |
| 3 | Market | Read-only market observations | Observe |
| 4 | Strategy | Strategy comparison | Advise |
| 5 | Greeks | Quantitative Greeks calculations | Advise |
| 6 | Volatility | Volatility calculations | Advise |
| 7 | Risk | Risk-policy validation and veto | Validate |
| 8 | Trade Planner | Non-executable plan construction | Plan |
| 9 | Portfolio | Hypothetical compatibility and veto | Validate |
| 10 | Learning | Educational output | Advise |
| 11 | Research | Allowlisted external evidence | Observe / advise |

No agent has `EXECUTE` authority. The no-execution firewall is authoritative
over the LangGraph entry point, the runtime workflow, and every response.
