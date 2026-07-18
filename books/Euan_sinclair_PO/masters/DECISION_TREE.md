# Decision Tree

Use this as a practical guide for choosing a structure when the market view, volatility forecast, risk tolerance, and time horizon are known.

```mermaid
flowchart TD
    A[Start: What is your main market view?] --> B{Direction}
    B -->|Bullish| C{How strong is the view?}
    C -->|Strong| D[Use a long call]
    C -->|Moderate| E[Use a call spread]
    B -->|Bearish| F{How strong is the view?}
    F -->|Strong| G[Use a long put]
    F -->|Moderate| H[Use a bearish spread-style structure]
    B -->|Neutral or uncertain| I{Volatility view}
    I -->|Expect realized vol < implied vol| J[Use a short straddle or short strangle]
    I -->|Expect a large move and want direct volatility exposure| K[Use a straddle or strangle structure]

    D --> L{Risk tolerance}
    E --> L
    G --> L
    H --> L
    J --> L
    K --> L
    L -->|Low| M[Prefer defined-risk structures and conservative sizing]
    L -->|High| N[Accept more path dependence and larger drawdown risk]
```

## Practical interpretation

- If the directional view is clear and the move window is favorable, long calls and long puts are the straightforward choice.
- If the view is moderate and the trader wants to control cost and define risk, spreads are usually more suitable.
- If the trader believes the market will stay calm relative to implied volatility, short straddles or short strangles are the relevant structures.
- If the trader is uncertain about direction but wants to trade volatility, a straddle or strangle structure is more consistent with that goal.
- If the trader wants premium income with some upside sacrifice, covered calls and short puts can be appropriate.

Not covered in the source chapters: a formal decision tree with explicit numerical thresholds for each structure.
