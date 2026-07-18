# Decision Tree

The enriched chapters do not present a single universal strategy tree. The practical decision tree below reflects the chapters’ emphasis on volatility, hedge quality, risk tolerance, and time horizon.

```mermaid
flowchart TD
    A[Start: What is your main view?] --> B{Is your edge about volatility rather than pure direction?}
    B -- Yes --> C{Do you expect realized volatility to exceed implied volatility?}
    C -- Yes --> D[Use long volatility: buy option and delta-hedge]
    C -- No --> E{Is implied volatility rich relative to your forecast?}
    E -- Yes --> F[Use short volatility: sell option and hedge, but size carefully]
    E -- No --> G[Do not force a volatility trade; wait for a clearer edge]

    B -- No --> H{Do you have a view on skew, term structure, or relative value?}
    H -- Yes --> I[Use a relative-value surface trade]
    H -- No --> J{Do you want a market-based volatility benchmark?}
    J -- Yes --> K[Use VIX-based exposure or a curve-aware VIX trade]
    J -- No --> L{Do you want short-horizon leverage and can tolerate volatility drag?}
    L -- Yes --> M[Use a leveraged ETF only with strong risk controls]
    L -- No --> N[Not covered in the source chapters]

    D --> O[Check hedge quality, liquidity, and risk budget]
    F --> O
    I --> O
    K --> O
    M --> O
```

## Practical interpretation

- If your view is mainly about volatility and you can hedge, the chapters favor long or short volatility trades rather than pure directional trades.
- If your view is about skew or term structure, use a surface-relative trade.
- If your view is about the market’s broad volatility benchmark, use a VIX-related approach.
- If your horizon is short and you want compounding leverage, be very cautious because leveraged ETFs are path-dependent and subject to volatility drag.
- If you cannot define the hedge, position size, or tail-risk plan, the source chapters strongly suggest waiting rather than forcing a trade.
