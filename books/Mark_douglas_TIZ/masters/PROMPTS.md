# Reusable AI Prompts

## Use boundary

These prompts require the AI to answer only from the enriched chapters. If a requested concept is unavailable—especially named options strategies, Greeks, implied volatility, time decay, payoff equations, or McMillan concepts—the AI must respond: **“Not covered in the source chapters.”**

## Explain a strategy / execution method

```text
Using only the enriched Trading in the Zone chapters, explain this trading approach: [APPROACH].
State: (1) whether it is actually covered, (2) the required edge, predefined risk, execution rules, and exit rules, (3) psychological risks, and (4) cited chapter links. Do not add options payoff, volatility, or Greeks information unless the source chapters explicitly provide it.
```

## Compare strategies / approaches

```text
Using only the enriched chapters, compare [APPROACH A] and [APPROACH B] in a table: definition, edge requirements, risk definition, execution discipline, profit management, and source chapters. For fields not supplied by the chapters, write “Not covered in the source chapters.” Do not infer named options-strategy characteristics.
```

## Review a trade

```text
Review this trade only through the enriched Trading in the Zone framework:
[TRADE JOURNAL]
Classify the result as market-generated loss, self-generated error, or insufficient information. Check: objective edge, predefined/accepted risk, stop adherence, signal execution, scale-out plan, emotional interference, and rule changes. Give concise corrective actions with chapter links. Do not provide new market predictions.
```

## Select an execution approach

```text
Using only the enriched chapters, assess whether I am ready to trade this proposed edge:
[EDGE, ENTRY, STOP, PROFIT PLAN, POSITION SIZE, SAMPLE SIZE]
Apply the Chapter 11 mechanical-stage checklist: precise edge, structure-based stop, accepted per-trade and sample risk, ≥20-trade commitment, consistent timeframe, and no mid-sample changes. If I ask for a named options strategy selected by direction, IV, or theta, say “Not covered in the source chapters.”
```

## Explain Greeks

```text
Explain [DELTA/GAMMA/THETA/VEGA/RHO] using only the enriched Trading in the Zone chapters. If it is not discussed, answer exactly: “Not covered in the source chapters.” Then optionally identify the closest covered risk-management principle without presenting it as a Greek explanation.
```

## Apply the framework to Indian markets

```text
Apply only the enriched Trading in the Zone principles to this Indian-market trading plan:
[NIFTY / BANKNIFTY / STOCK PLAN]
Evaluate risk acceptance, position sizing from entry and stop, sample risk, mechanical execution, scale-out, and trade review. Cite chapters. Do not add exchange rules, option-chain analysis, IV, Greeks, or McMillan concepts unless they appear in the source chapters; otherwise state “Not covered in the source chapters.”
```

## Apply “McMillan concepts” to Indian markets

```text
Assess this request using only the enriched Trading in the Zone chapters: [REQUEST].
McMillan concepts are not covered in the source chapters. State that limitation, then provide only the closest applicable Douglas framework—defined edge, predefined and accepted risk, probability/sample-size thinking, mechanical execution, and scale-out—with chapter links.
```
