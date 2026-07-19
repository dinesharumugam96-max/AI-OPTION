# MASTER GLOSSARY — AI Trading Copilot

> **Document Type:** Master Glossary — Single Source of Truth
> **Version:** v1.0.0
> **Status:** Institutional Release
> **Last Updated:** 2026-07-19
> **Maintainer:** AI Trading Copilot Knowledge Engineering
> **RAG Optimization:** Enabled — Full keyword and embedding indexing
> **Knowledge Graph Integration:** Full — Every concept maps to KNOWLEDGE_GRAPH.md nodes
> **Primary Sources:** McMillan (MAC), Natenberg (NAT), Sinclair OTP (SOTP), Sinclair PO (SPO), Sinclair VT (SVT), Murphy (MUR), Mark Douglas TIZ (MD)
> **Secondary Sources:** CBOE, OCC, CME Group, NSE India, NSE Clearing, SEBI, CFA Institute, Hull
> **Total Concepts:** 750+ (v1.0.0)
> **Classification IDs:** GLS-001 through GLS-750+

---

## PURPOSE

This document is the SINGLE SOURCE OF TRUTH for every trading concept used anywhere inside the AI Trading repository. It standardizes terminology across all primary source books, eliminates duplicate or conflicting definitions, and provides a canonical reference layer for:

- **Knowledge Graph** — Every concept maps to a KNOWLEDGE_GRAPH.md node
- **Decision Engine** — Strategy selection, risk assessment, and trade management rules reference this glossary
- **AI Agents** — Retrieval-augmented generation (RAG) uses this as the primary embedding corpus
- **Retrieval Rules** — RETRIEVAL_RULES.md priority paths resolve to this document
- **Master Strategies** — Strategy definitions reference concept IDs from this glossary
- **Master Greeks** — Greek definitions are canonicalized here
- **Master Volatility** — Volatility concept definitions are standardized here
- **Master Formulas** — Formula variable names and interpretations align with this glossary
- **Risk Management** — Risk concept definitions are unified here
- **Every Enriched Book** — Book-specific master documents reference this glossary instead of redefining concepts
- **Every Future Document** — All new content must reference MASTER_GLOSSARY.md

---

## SCOPE

### In Scope

- All trading concepts from McMillan, Natenberg, Sinclair (OTP, PO, VT), Murphy, and Mark Douglas
- Options theory, pricing, Greeks, volatility, strategies, risk management, technical analysis, trading psychology, probability, statistics, portfolio management, execution, settlement, margin, regulations, and automation
- Institutional-grade definitions suitable for quantitative trading systems
- Indian market terminology (NSE, NSE Clearing, SEBI) where applicable
- CBOE, OCC, CME institutional standards

### Out of Scope

- Beginner-level simplifications or marketing explanations
- Definitions from blogs, forums, Wikipedia, Investopedia, or AI-generated sources
- Conflicting or duplicate definitions — every concept has exactly ONE canonical definition
- Concepts not grounded in the primary or secondary authoritative sources listed above

---

## CLASSIFICATION SYSTEM

### ID Format

Every concept receives a unique identifier:

```
GLS-{3-digit sequential number}
```

### Category Ranges

| Category | ID Range | Description |
|----------|----------|-------------|
| Market Structure | GLS-001 — GLS-050 | Market organization, participants, instruments |
| Options | GLS-051 — GLS-150 | Option contracts, properties, terminology |
| Greeks | GLS-151 — GLS-200 | Risk sensitivities, partial derivatives |
| Volatility | GLS-201 — GLS-280 | Volatility measurement, modeling, dynamics |
| Risk | GLS-281 — GLS-340 | Risk types, measurement, management |
| Strategies | GLS-341 — GLS-500 | Trading strategies, structures, adjustments |
| Settlement | GLS-501 — GLS-520 | Clearing, exercise, assignment, delivery |
| Margin | GLS-521 — GLS-540 | Margin requirements, calculations |
| Order Types | GLS-541 — GLS-560 | Order instructions, execution types |
| Technical Analysis | GLS-561 — GLS-630 | Chart patterns, indicators, analysis methods |
| Probability & Statistics | GLS-631 — GLS-670 | Statistical concepts, distributions, inference |
| Portfolio | GLS-671 — GLS-700 | Portfolio construction, metrics, optimization |
| Execution | GLS-701 — GLS-720 | Trade execution, algorithms, costs |
| Psychology | GLS-721 — GLS-750 | Trading psychology, behavioral biases |
| Regulations | GLS-751 — GLS-770 | Regulatory framework, compliance |
| Automation | GLS-771 — GLS-790 | Automated trading, systems, infrastructure |

### Concept Relationship Fields

Every concept entry includes:

| Field | Description |
|-------|-------------|
| **Depends On** | Prerequisite concepts required to understand this concept |
| **Used By** | Higher-level concepts or systems that reference this concept |
| **Parent Concept** | Broader category this concept belongs to |
| **Child Concepts** | Sub-concepts derived from or specialized by this concept |
| **Related Concepts** | Concepts at the same level with logical connections |
| **Opposite Concepts** | Concepts that are inverses or contraries |

### Stable vs. Dynamic Classification

| Classification | Definition | Examples |
|----------------|------------|----------|
| **Stable** | Concepts whose definition, formula, theory, and relationships do not change with market rules or regulations | Delta, Gamma, Put-Call Parity, BSM Model, Volatility Skew |
| **Dynamic** | Concepts whose values, rules, or parameters change based on exchange regulations, market conventions, or time | Lot Sizes, Margin Percentages, Settlement Cycles, Regulatory Capital Requirements |

---

## MASTER GLOSSARY

---

### MARKET STRUCTURE

---

#### GLS-001 — Underlying Asset

| Field | Value |
|-------|-------|
| **Abbreviation** | UA, Underlying |
| **Definition** | The financial instrument upon which a derivative contract is based. The option's value derives from the price movements of this asset. |
| **Purpose** | Provides the reference instrument for option pricing, payoff determination, and hedging operations. |
| **Types** | Equity (stocks), Index (NIFTY, BANKNIFTY, S&P 500), Futures, ETF, Currency, Commodity, Interest Rate |
| **Units** | Price in local currency per unit |
| **Interpretation** | The underlying price (S) is the primary input to all option pricing models. Changes in S drive delta, gamma, and all first-order Greeks. |
| **Dependencies** | Market liquidity, corporate actions (dividends, splits), index rebalancing |
| **Related Concepts** | GLS-002 Spot Price, GLS-003 Forward Price, GLS-004 Futures Price |
| **Used By** | All option strategies, pricing models, Greeks |
| **Primary Source** | NAT Ch. 1; MAC Ch. 1 |
| **Secondary Sources** | CBOE Options Institute; NSE India |
| **Knowledge Graph Node** | Core Concepts: Options |
| **Retrieval Synonyms** | underlying, spot, base asset, reference asset, U/A |
| **Classification** | Stable |

---

#### GLS-002 — Spot Price

| Field | Value |
|-------|-------|
| **Abbreviation** | S, S₀ |
| **Definition** | The current market price of the underlying asset for immediate delivery and payment. |
| **Purpose** | Primary input to option pricing models; determines intrinsic value; reference for all Greeks. |
| **Formula** | S = Current market price (observable) |
| **Units** | Currency units (INR, USD, etc.) |
| **Interpretation** | Spot price is the starting point for all option valuation. For calls, intrinsic value = max(0, S − K). For puts, intrinsic value = max(0, K − S). |
| **Dependencies** | Market supply and demand, order flow, news, fundamentals |
| **Related Concepts** | GLS-001 Underlying Asset, GLS-003 Forward Price, GLS-004 Futures Price |
| **Used By** | All pricing models, Greeks, strategy P&L calculations |
| **Primary Source** | NAT Ch. 1; MAC Ch. 1 |
| **Secondary Sources** | CBOE; NSE India |
| **Classification** | Stable |

---

#### GLS-003 — Forward Price

| Field | Value |
|-------|-------|
| **Abbreviation** | F |
| **Definition** | The agreed-upon price for future delivery of an asset in a forward contract. For non-dividend-paying assets, F = Se^(rT). |
| **Purpose** | Determines the theoretical future price based on carry costs; used in option pricing models and put-call parity. |
| **Formula** | F = Se^(rT) (non-dividend); F = (S − PV(Div))e^(rT) (with dividends); F = Se^((r−q)T) (with continuous dividend yield) |
| **Units** | Currency units |
| **Interpretation** | Forward price reflects the cost of carry. If F > S, the market is in contango. If F < S, the market is in backwardation. Options are often priced relative to the forward rather than the spot. |
| **Dependencies** | Spot price, interest rate, time to expiry, dividends/carry costs |
| **Related Concepts** | GLS-002 Spot Price, GLS-004 Futures Price, GLS-052 Put-Call Parity, GLS-055 Cost of Carry |
| **Used By** | BSM model, put-call parity, forward-start options, arbitrage strategies |
| **Primary Source** | NAT Ch. 3; SOTP Ch. 4 |
| **Secondary Sources** | Hull Ch. 5; CFA Institute |
| **Classification** | Stable |

---

#### GLS-004 — Futures Price

| Field | Value |
|-------|-------|
| **Abbreviation** | F_fut |
| **Definition** | The standardized exchange-traded price for future delivery of an asset, marked to market daily. Differs from forward price due to daily settlement and potential convexity adjustments. |
| **Purpose** | Provides a liquid, exchange-traded vehicle for hedging and speculation on future prices. Many options are written on futures. |
| **Formula** | F_fut ≈ Se^((r−c)T) where c is the convenience yield (for commodities) |
| **Units** | Currency units |
| **Interpretation** | Futures prices converge to spot at expiry. Daily marking-to-market creates cash flow differences from forwards. Options on futures use futures price as the underlying. |
| **Dependencies** | Spot price, interest rate, time to expiry, storage costs, convenience yield |
| **Related Concepts** | GLS-003 Forward Price, GLS-001 Underlying Asset, GLS-055 Cost of Carry |
| **Used By** | Futures options, hedging strategies, spread trading |
| **Primary Source** | NAT Ch. 15; MAC Ch. 31–35 |
| **Secondary Sources** | CME Group Education; NSE India; Hull Ch. 5 |
| **Classification** | Stable |

---

#### GLS-005 — Strike Price

| Field | Value |
|-------|-------|
| **Abbreviation** | K, X |
| **Definition** | The predetermined price at which the option buyer can buy (call) or sell (put) the underlying asset upon exercise. |
| **Purpose** | Defines the payoff structure of the option; determines whether the option is ITM, ATM, or OTM. |
| **Units** | Currency units |
| **Interpretation** | Strike selection is a critical trading decision. ITM strikes have intrinsic value; OTM strikes are pure time/volatility value. Strike spacing varies by market (e.g., 50 INR for NIFTY, 100 INR for BANKNIFTY). |
| **Dependencies** | Underlying price, option type (call/put), market convention |
| **Related Concepts** | GLS-006 In-the-Money, GLS-007 At-the-Money, GLS-008 Out-of-the-Money, GLS-009 Intrinsic Value |
| **Used By** | All option strategies, payoff calculations, Greeks |
| **Primary Source** | NAT Ch. 1; MAC Ch. 1 |
| **Secondary Sources** | CBOE; NSE India |
| **Classification** | Stable |

---

#### GLS-006 — In-the-Money (ITM)

| Field | Value |
|-------|-------|
| **Abbreviation** | ITM |
| **Definition** | An option with positive intrinsic value. For a call, S > K. For a put, S < K. |
| **Purpose** | Describes the moneyness state where immediate exercise would yield a positive cash flow. |
| **Formula** | Call ITM amount = max(0, S − K); Put ITM amount = max(0, K − S) |
| **Units** | Currency units |
| **Interpretation** | ITM options have delta approaching ±1.0. They have less time value as a percentage of premium. Deep ITM options behave similarly to the underlying. |
| **Dependencies** | Spot price, strike price |
| **Related Concepts** | GLS-007 At-the-Money, GLS-008 Out-of-the-Money, GLS-009 Intrinsic Value, GLS-010 Moneyness |
| **Used By** | Strategy selection, Greeks analysis, exercise decisions |
| **Primary Source** | NAT Ch. 1; MAC Ch. 1 |
| **Classification** | Stable |

---

#### GLS-007 — At-the-Money (ATM)

| Field | Value |
|-------|-------|
| **Abbreviation** | ATM |
| **Definition** | An option whose strike price is approximately equal to the current underlying price. For ATM options, S ≈ K. |
| **Purpose** | ATM options have the highest time value, the greatest gamma, and the most sensitivity to volatility changes. They are the most liquid and most actively traded. |
| **Formula** | ATM when |S − K| is minimized within available strikes |
| **Units** | N/A (classification) |
| **Interpretation** | ATM options have delta ≈ ±0.50 (calls/puts), maximum gamma, maximum vega, and maximum theta (in absolute value). They are the preferred instrument for volatility trading. |
| **Dependencies** | Spot price, strike price, available strike grid |
| **Related Concepts** | GLS-006 In-the-Money, GLS-008 Out-of-the-Money, GLS-010 Moneyness |
| **Used By** | Volatility trading, delta hedging, gamma scalping |
| **Primary Source** | NAT Ch. 1; MAC Ch. 1 |
| **Classification** | Stable |

---

#### GLS-008 — Out-of-the-Money (OTM)

| Field | Value |
|-------|-------|
| **Abbreviation** | OTM |
| **Definition** | An option with zero intrinsic value. For a call, S < K. For a put, S > K. |
| **Purpose** | OTM options are cheaper than ITM or ATM options, offering leveraged exposure to directional moves or tail risk protection. |
| **Formula** | OTM amount = 0 (no intrinsic value); Premium = pure time value |
| **Units** | N/A (classification) |
| **Interpretation** | OTM options have low delta, low gamma, low vega, and low theta (in absolute value). They are primarily used for defined-risk strategies, tail hedging, and premium collection. |
| **Dependencies** | Spot price, strike price |
| **Related Concepts** | GLS-006 In-the-Money, GLS-007 At-the-Money, GLS-010 Moneyness, GLS-009 Intrinsic Value |
| **Used By** | Credit spreads, short options, tail hedging, leveraged directional plays |
| **Primary Source** | NAT Ch. 1; MAC Ch. 1 |
| **Classification** | Stable |

---

#### GLS-009 — Intrinsic Value

| Field | Value |
|-------|-------|
| **Abbreviation** | IV (not to be confused with Implied Volatility) |
| **Definition** | The value of an option if it were exercised immediately. For calls: max(0, S − K). For puts: max(0, K − S). |
| **Purpose** | Represents the realizable value of an option at any point in time. The floor below which an option's premium cannot fall (for American options). |
| **Formula** | Call: IV_call = max(0, S − K); Put: IV_put = max(0, K − S) |
| **Units** | Currency units |
| **Interpretation** | Only ITM options have intrinsic value. ATM and OTM options have zero intrinsic value. Intrinsic value is stable and changes linearly with the underlying. |
| **Dependencies** | Spot price, strike price |
| **Related Concepts** | GLS-011 Time Value, GLS-012 Option Premium, GLS-006 In-the-Money |
| **Used By** | Premium decomposition, early exercise decisions, arbitrage |
| **Primary Source** | NAT Ch. 1; MAC Ch. 1 |
| **Classification** | Stable |

---

#### GLS-010 — Moneyness

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The relationship between the strike price of an option and the current price of the underlying asset, classified as ITM, ATM, or OTM. |
| **Purpose** | Provides a standardized classification for option behavior across different underlying prices and strikes. |
| **Formula** | Moneyness ratio = S/K (call perspective); K/S (put perspective) |
| **Units** | Ratio (dimensionless) |
| **Interpretation** | Moneyness affects all Greeks. ATM options have the most non-linear behavior. Forward moneyness (F/K) is often more relevant than spot moneyness for pricing. |
| **Dependencies** | Spot price, forward price, strike price |
| **Related Concepts** | GLS-006 ITM, GLS-007 ATM, GLS-008 OTM, GLS-003 Forward Price |
| **Used By** | Greeks analysis, volatility surface mapping, strategy selection |
| **Primary Source** | NAT Ch. 1; SOTP Ch. 2 |
| **Classification** | Stable |

---

#### GLS-011 — Time Value

| Field | Value |
|-------|-------|
| **Abbreviation** | TV |
| **Definition** | The portion of an option's premium that exceeds its intrinsic value, representing the value of time remaining until expiry and the potential for favorable price movement. |
| **Purpose** | Quantifies the uncertainty premium embedded in option prices. Time value decays as expiration approaches (theta). |
| **Formula** | Time Value = Option Premium − Intrinsic Value |
| **Units** | Currency units |
| **Interpretation** | ATM options have the highest time value. Time value decays non-linearly, accelerating in the final weeks before expiry. Time value is affected by volatility, time to expiry, and interest rates. |
| **Dependencies** | Time to expiry, volatility, interest rates, dividends |
| **Related Concepts** | GLS-009 Intrinsic Value, GLS-012 Option Premium, GLS-155 Theta, GLS-153 Vega |
| **Used By** | Premium decomposition, strategy selection, theta-positive/negative classification |
| **Primary Source** | NAT Ch. 1; MAC Ch. 1 |
| **Classification** | Stable |

---

#### GLS-012 — Option Premium

| Field | Value |
|-------|-------|
| **Abbreviation** | Premium, P |
| **Definition** | The price paid by the option buyer to the option seller for the rights conveyed by the option contract. |
| **Purpose** | Represents the market price of the option. The premium is the maximum loss for the buyer and the maximum profit for the seller (excluding margin). |
| **Formula** | Premium = Intrinsic Value + Time Value |
| **Units** | Currency units per share/unit (multiplied by contract multiplier for total cost) |
| **Interpretation** | Premium is determined by: underlying price, strike price, time to expiry, volatility, interest rates, and dividends. Premium is quoted per share in equity options and per point in index options. |
| **Dependencies** | S, K, T, σ, r, dividends |
| **Related Concepts** | GLS-009 Intrinsic Value, GLS-011 Time Value, GLS-051 Call Option, GLS-052 Put Option |
| **Used By** | All option transactions, P&L calculations, strategy construction |
| **Primary Source** | NAT Ch. 1; MAC Ch. 1 |
| **Secondary Sources** | CBOE; NSE India |
| **Classification** | Stable |

---

#### GLS-013 — Expiration Date (Expiry)

| Field | Value |
|-------|-------|
| **Abbreviation** | T, Expiry |
| **Definition** | The last date on which an option can be exercised. After expiry, the option ceases to exist and becomes worthless. |
| **Purpose** | Defines the time horizon for the option contract. All option pricing and strategy analysis depends on time to expiry. |
| **Units** | Days, weeks, or years (T in years for pricing models) |
| **Interpretation** | Time to expiry is a critical input to all pricing models. Options with longer expiries have more time value, higher vega, and lower theta (in absolute value). Weekly, monthly, and quarterly expiries serve different trading purposes. |
| **Dependencies** | Exchange listing schedule, option series |
| **Related Concepts** | GLS-155 Theta, GLS-011 Time Value, GLS-014 Time to Expiry |
| **Used By** | All option contracts, pricing models, strategy selection |
| **Primary Source** | NAT Ch. 1; MAC Ch. 1 |
| **Secondary Sources** | CBOE; NSE India; SEBI |
| **Classification** | Stable (concept); Dynamic (specific dates per exchange) |

---

#### GLS-014 — Time to Expiry

| Field | Value |
|-------|-------|
| **Abbreviation** | T, τ, t |
| **Definition** | The remaining time until an option's expiration date, typically measured in years for pricing models. |
| **Purpose** | Primary input to option pricing models; determines the magnitude of time value and the rate of time decay. |
| **Formula** | T = (Expiration Date − Current Date) / 365 (or /252 for trading days) |
| **Units** | Years (annualized convention) |
| **Interpretation** | Longer T → higher premium, higher vega, lower theta. Theta scales with 1/√T. Near-expiry options have rapid time decay and high gamma. |
| **Dependencies** | Current date, expiration date |
| **Related Concepts** | GLS-013 Expiration Date, GLS-155 Theta, GLS-011 Time Value |
| **Used By** | BSM model, Greeks calculations, strategy selection |
| **Primary Source** | NAT Ch. 1; SOTP Ch. 4 |
| **Classification** | Stable |

---

#### GLS-015 — Exercise

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The act of enforcing the rights conveyed by an option contract. For calls, buying the underlying at the strike price. For puts, selling the underlying at the strike price. |
| **Purpose** | The mechanism by which option holders realize the value of ITM options. |
| **Types** | American Exercise (any time before expiry), European Exercise (only at expiry), Automatic Exercise (exchange rules for ITM options) |
| **Interpretation** | Early exercise of American calls is generally suboptimal (except for dividends). Early exercise of American puts may be optimal when deep ITM. Most options are closed out rather than exercised. |
| **Dependencies** | Exercise style, dividend schedule, interest rates |
| **Related Concepts** | GLS-016 Assignment, GLS-017 American Option, GLS-018 European Option, GLS-501 Exercise Settlement |
| **Used By** | Option holders, clearing corporations, position management |
| **Primary Source** | NAT Ch. 1, 12; MAC Ch. 1 |
| **Secondary Sources** | OCC; NSE Clearing; SEBI |
| **Classification** | Stable |

---

#### GLS-016 — Assignment

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The process by which an option seller (writer) is notified that they have been selected to fulfill their obligation under the option contract. |
| **Purpose** | The mechanism that matches option buyers who exercise with option sellers who must fulfill. |
| **Interpretation** | Assignment is random for American options (OCC/NSE Clearing lottery). Short option holders face assignment risk at any time. Assignment risk increases near expiry and for ITM options. Early assignment is most common on deep ITM puts and calls just before dividends. |
| **Dependencies** | Exercise decisions, OCC/NSE Clearing allocation rules |
| **Related Concepts** | GLS-015 Exercise, GLS-501 Exercise Settlement, GLS-282 Assignment Risk |
| **Used By** | Option sellers, clearing corporations, risk management |
| **Primary Source** | NAT Ch. 1, 12; MAC Ch. 1 |
| **Secondary Sources** | OCC; NSE Clearing |
| **Classification** | Stable |

---

#### GLS-017 — American Option

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | An option that can be exercised at any time before its expiration date. |
| **Purpose** | Provides the holder with maximum flexibility. Most equity options and some index options are American-style. |
| **Interpretation** | American options are worth at least as much as European options due to the early exercise feature. Early exercise of calls is rarely optimal (except to capture dividends). Early exercise of puts may be optimal when deep ITM. |
| **Dependencies** | Dividend schedule, interest rates, time to expiry |
| **Related Concepts** | GLS-018 European Option, GLS-015 Exercise, GLS-016 Assignment |
| **Used By** | Equity options, some ETF options |
| **Primary Source** | NAT Ch. 1, 12; MAC Ch. 1 |
| **Secondary Sources** | OCC; CBOE |
| **Classification** | Stable |

---

#### GLS-018 — European Option

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | An option that can only be exercised at its expiration date, not before. |
| **Purpose** | Simplifies pricing (no early exercise premium) and is the standard assumption for the BSM model. Most index options are European-style. |
| **Interpretation** | European options are priced using the standard BSM model without early exercise adjustments. They cannot be assigned early, eliminating assignment risk for sellers. NIFTY and BANKNIFTY options are European-style. |
| **Dependencies** | Expiration date |
| **Related Concepts** | GLS-017 American Option, GLS-015 Exercise, GLS-051 BSM Model |
| **Used By** | Index options (NIFTY, BANKNIFTY, SPX), some currency options |
| **Primary Source** | NAT Ch. 1, 12; MAC Ch. 1 |
| **Secondary Sources** | CBOE; NSE India; SEBI |
| **Classification** | Stable |

---

#### GLS-019 — Contract Multiplier

| Field | Value |
|-------|-------|
| **Abbreviation** | Multiplier |
| **Definition** | The fixed number of units of the underlying asset represented by a single option contract. |
| **Purpose** | Converts per-unit option premium into total contract cost. Determines the notional exposure of each contract. |
| **Formula** | Total Premium = Quoted Premium × Contract Multiplier |
| **Units** | Shares per contract (equity), index points per contract (index) |
| **Interpretation** | NIFTY options: multiplier = 50 (1 contract = 50 units of NIFTY). BANKNIFTY options: multiplier = 25. Equity options in India: multiplier varies (typically 100–1000 shares). US equity options: multiplier = 100 shares. |
| **Dependencies** | Exchange specifications, underlying asset type |
| **Related Concepts** | GLS-020 Lot Size, GLS-001 Underlying Asset |
| **Used By** | Position sizing, margin calculations, P&L computation |
| **Primary Source** | NAT Ch. 1; MAC Ch. 1 |
| **Secondary Sources** | NSE India CONTRACT_SPECIFICATIONS; CBOE; OCC |
| **Classification** | Dynamic (exchange-specific) |

---

#### GLS-020 — Lot Size

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The standardized quantity of the underlying asset that constitutes one tradable unit in the derivatives market. |
| **Purpose** | Standardizes contract sizes for exchange trading. |
| **Units** | Number of shares or units per contract |
| **Interpretation** | Lot sizes are set by exchanges and may change over time. SEBI mandates lot sizes such that the contract value is approximately INR 5–10 lakhs at the time of revision. NIFTY lot = 50; BANKNIFTY lot = 25. |
| **Dependencies** | Exchange regulations, underlying price, SEBI guidelines |
| **Related Concepts** | GLS-019 Contract Multiplier, GLS-001 Underlying Asset |
| **Used By** | Position sizing, margin calculations |
| **Primary Source** | NSE India CONTRACT_SPECIFICATIONS |
| **Secondary Sources** | SEBI; CBOE; OCC |
| **Classification** | Dynamic (subject to exchange revision) |

---

#### GLS-021 — Open Interest

| Field | Value |
|-------|-------|
| **Abbreviation** | OI |
| **Definition** | The total number of outstanding option or futures contracts that have not been closed, exercised, or expired. |
| **Purpose** | Measures market participation and liquidity depth. Used as a sentiment indicator and for position limit monitoring. |
| **Units** | Number of contracts |
| **Interpretation** | Rising OI confirms trend strength. Falling OI suggests trend weakening. High OI at a strike can indicate support/resistance (max pain). OI concentration reveals where large positions are held. |
| **Dependencies** | Trading volume, contract expiration |
| **Related Concepts** | GLS-022 Trading Volume, GLS-023 Max Pain, GLS-024 Put-Call Ratio |
| **Used By** | Market analysis, position limit compliance, sentiment analysis |
| **Primary Source** | NAT Ch. 1; MUR Ch. 7 |
| **Secondary Sources** | NSE India; CBOE; OCC |
| **Classification** | Stable |

---

#### GLS-022 — Trading Volume

| Field | Value |
|-------|-------|
| **Abbreviation** | Volume, Vol |
| **Definition** | The total number of contracts traded during a given period. |
| **Purpose** | Measures market activity and liquidity. Confirms price movements in technical analysis. |
| **Units** | Number of contracts |
| **Interpretation** | Volume confirms trends (rising volume + rising price = strong uptrend). Volume divergence signals weakness. High volume at specific strikes indicates significant trading interest. |
| **Dependencies** | Market activity, time of day, news events |
| **Related Concepts** | GLS-021 Open Interest, GLS-024 Put-Call Ratio, GLS-561 Volume Analysis |
| **Used By** | Technical analysis, liquidity assessment, execution decisions |
| **Primary Source** | MUR Ch. 7; NAT Ch. 1 |
| **Secondary Sources** | NSE India; CBOE |
| **Classification** | Stable |

---

#### GLS-023 — Max Pain

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The strike price at which the total value of all outstanding option contracts (calls and puts) would be minimized at expiration. |
| **Purpose** | Identifies the price level where option buyers experience maximum financial pain and option sellers (typically market makers) have the greatest advantage. |
| **Formula** | Max Pain Strike = argmin_K Σ [OI_call(K) × max(0, S − K) + OI_put(K) × max(0, K − S)] |
| **Units** | Currency units (strike price level) |
| **Interpretation** | The underlying price tends to gravitate toward the max pain strike near expiration due to hedging activity by market makers. Used as a support/resistance level for near-expiry options. |
| **Dependencies** | Open interest distribution across strikes, time to expiry |
| **Related Concepts** | GLS-021 Open Interest, GLS-024 Put-Call Ratio |
| **Used By** | Near-expiry trading, strike selection, market analysis |
| **Primary Source** | NSE India MAX_PAIN; Market convention |
| **Secondary Sources** | CBOE |
| **Classification** | Stable |

---

#### GLS-024 — Put-Call Ratio

| Field | Value |
|-------|-------|
| **Abbreviation** | PCR |
| **Definition** | The ratio of put option volume (or open interest) to call option volume (or open interest). |
| **Purpose** | Used as a contrarian sentiment indicator. Extreme PCR values suggest market turning points. |
| **Formula** | PCR = Put Volume / Call Volume (volume-based); PCR = Put OI / Call OI (OI-based) |
| **Units** | Ratio (dimensionless) |
| **Interpretation** | High PCR (>1.2) suggests excessive bearishness (contrarian buy signal). Low PCR (<0.5) suggests excessive bullishness (contrarian sell signal). PCR can be calculated for the overall market, specific indices, or individual stocks. |
| **Dependencies** | Market sentiment, hedging activity, arbitrage activity |
| **Related Concepts** | GLS-021 Open Interest, GLS-022 Trading Volume |
| **Used By** | Sentiment analysis, market timing, contrarian strategies |
| **Primary Source** | MUR Ch. 15; NSE India PUT_CALL_RATIO |
| **Secondary Sources** | CBOE; NSE India |
| **Classification** | Stable |

---

#### GLS-025 — Bid-Ask Spread

| Field | Value |
|-------|-------|
| **Abbreviation** | Spread |
| **Definition** | The difference between the highest price a buyer is willing to pay (bid) and the lowest price a seller is willing to accept (ask) for an option. |
| **Purpose** | Measures market liquidity and transaction cost. The spread represents the cost of immediate execution. |
| **Formula** | Spread = Ask Price − Bid Price |
| **Units** | Currency units (per share/unit) |
| **Interpretation** | Narrow spreads indicate high liquidity. Wide spreads indicate low liquidity or high volatility. ATM options typically have the narrowest spreads. OTM and deep ITM options have wider spreads. Spread cost is a significant factor in short-term trading profitability. |
| **Dependencies** | Liquidity, volatility, time to expiry, moneyness, market conditions |
| **Related Concepts** | GLS-026 Market Liquidity, GLS-027 Market Maker, GLS-701 Execution Cost |
| **Used By** | Execution decisions, strategy profitability analysis, market microstructure |
| **Primary Source** | NAT Ch. 1; SOTP Ch. 10 |
| **Secondary Sources** | NSE India MARKET_MICROSTRUCTURE; CBOE |
| **Classification** | Dynamic (changes with market conditions) |

---

#### GLS-026 — Market Liquidity

| Field | Value |
|-------|-------|
| **Abbreviation** | Liquidity |
| **Definition** | The ability to execute a trade of a given size at or near the current market price without causing significant price impact. |
| **Purpose** | Determines the ease and cost of entering and exiting positions. A critical factor in strategy selection and position sizing. |
| **Interpretation** | High liquidity = narrow spreads, large market depth, low price impact. Low liquidity = wide spreads, thin order books, high price impact. ATM and near-term options are most liquid. Index options (NIFTY, BANKNIFTY) are more liquid than individual stock options. |
| **Dependencies** | Open interest, trading volume, number of market participants, time of day |
| **Related Concepts** | GLS-025 Bid-Ask Spread, GLS-027 Market Maker, GLS-283 Liquidity Risk |
| **Used By** | Strategy selection, position sizing, execution decisions |
| **Primary Source** | NAT Ch. 1; SOTP Ch. 10 |
| **Secondary Sources** | NSE India MARKET_MICROSTRUCTURE; CBOE; OCC |
| **Classification** | Dynamic |

---

#### GLS-027 — Market Maker

| Field | Value |
|-------|-------|
| **Abbreviation** | MM |
| **Definition** | A firm or individual that provides two-sided quotes (bid and ask) for options, earning the spread while managing inventory risk. |
| **Purpose** | Provides liquidity to the market, enabling other participants to trade at competitive prices. |
| **Interpretation** | Market makers profit from the bid-ask spread and from managing their option inventory. They are typically delta-neutral and gamma-negative. Their hedging activity can influence underlying price dynamics, especially near expiry. |
| **Dependencies** | Exchange regulations, capital requirements, risk management systems |
| **Related Concepts** | GLS-025 Bid-Ask Spread, GLS-026 Market Liquidity, GLS-284 Market Maker Risk |
| **Used By** | Exchange ecosystem, all market participants |
| **Primary Source** | SOTP Ch. 10; NAT Ch. 1 |
| **Secondary Sources** | NSE India MARKET_MICROSTRUCTURE; CBOE; SEBI |
| **Classification** | Stable |

---

#### GLS-028 — Index Option

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | An option whose underlying asset is a stock market index (e.g., NIFTY 50, BANKNIFTY, S&P 500). |
| **Purpose** | Provides exposure to a broad market or sector without requiring individual stock selection. Used for portfolio hedging, directional market bets, and volatility trading. |
| **Interpretation** | Index options are typically cash-settled and European-style. They cannot be exercised early. Settlement is based on the index closing value on expiry day. NIFTY and BANKNIFTY options are the most liquid derivatives in India. |
| **Dependencies** | Index composition, index calculation methodology |
| **Related Concepts** | GLS-029 Equity Option, GLS-030 Futures Option, GLS-501 Cash Settlement |
| **Used By** | Portfolio hedging, directional trading, volatility trading |
| **Primary Source** | MAC Ch. 29–30; NAT Ch. 15 |
| **Secondary Sources** | NSE India; CBOE; SEBI |
| **Classification** | Stable |

---

#### GLS-029 — Equity Option

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | An option whose underlying asset is an individual stock. |
| **Purpose** | Provides leveraged exposure to individual stock price movements. Used for directional trading, hedging stock positions, and income generation. |
| **Interpretation** | Equity options are typically American-style and physically settled. They are subject to corporate actions (dividends, stock splits, mergers). Liquidity varies significantly across stocks. |
| **Dependencies** | Stock price, dividends, corporate actions |
| **Related Concepts** | GLS-028 Index Option, GLS-030 Futures Option, GLS-502 Physical Settlement |
| **Used By** | Stock-specific trading, hedging, income strategies |
| **Primary Source** | MAC Ch. 1–28; NAT Ch. 1 |
| **Secondary Sources** | CBOE; NSE India; OCC |
| **Classification** | Stable |

---

#### GLS-030 — Futures Option

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | An option whose underlying asset is a futures contract. Exercise of the option results in a position in the underlying futures contract. |
| **Purpose** | Provides exposure to commodities, currencies, and interest rates with the efficiency of futures-based margining. |
| **Interpretation** | Futures options are priced using the futures price as the underlying. They are typically American-style. The BSM model for futures options uses the Black (1976) model. Futures options are popular in commodities (gold, crude oil) and currencies. |
| **Dependencies** | Futures price, cost of carry, convenience yield |
| **Related Concepts** | GLS-004 Futures Price, GLS-028 Index Option, GLS-029 Equity Option, GLS-052 Black Model |
| **Used By** | Commodity trading, currency hedging, interest rate speculation |
| **Primary Source** | MAC Ch. 31–35; NAT Ch. 15 |
| **Secondary Sources** | CME Group Education; NSE India |
| **Classification** | Stable |

---

#### GLS-031 — LEAPS

| Field | Value |
|-------|-------|
| **Abbreviation** | LEAPS |
| **Definition** | Long-term Equity AnticiPation Securities — long-dated options with expiration periods extending up to three years. |
| **Purpose** | Provides long-term exposure to underlying assets with limited risk (premium paid). Used for long-term hedging, directional bets, and volatility plays. |
| **Interpretation** | LEAPS have high time value and high vega. They are less sensitive to short-term volatility changes than near-term options. LEAPS can be used as stock substitutes (deep ITM calls) with lower capital outlay. |
| **Dependencies** | Long-term volatility, interest rates, dividends |
| **Related Concepts** | GLS-013 Expiration Date, GLS-014 Time to Expiry, GLS-153 Vega |
| **Used By** | Long-term investors, portfolio hedgers |
| **Primary Source** | MAC Ch. 1; NAT Ch. 1 |
| **Secondary Sources** | CBOE; OCC |
| **Classification** | Stable |

---

#### GLS-032 — Weekly Option

| Field | Value |
|-------|-------|
| **Abbreviation** | Weekly, Weeklies |
| **Definition** | Short-dated options that expire every week, as opposed to the traditional monthly cycle. |
| **Purpose** | Provides precise timing for short-term trading, earnings events, and economic data releases. |
| **Interpretation** | Weekly options have very high gamma and theta near expiry. They are popular for event-driven trading and premium collection. They require active management due to rapid time decay. |
| **Dependencies** | Exchange listing schedule, market demand |
| **Related Concepts** | GLS-013 Expiration Date, GLS-155 Theta, GLS-152 Gamma |
| **Used By** | Short-term traders, event traders, premium sellers |
| **Primary Source** | NAT Ch. 1; MAC Ch. 1 |
| **Secondary Sources** | CBOE; NSE India; SEBI |
| **Classification** | Dynamic (exchange-specific listing) |

---

#### GLS-033 — Quarterly Option

| Field | Value |
|-------|-------|
| **Abbreviation** | Quarterly |
| **Definition** | Options that expire on the last trading day of a calendar quarter (March, June, September, December). |
| **Purpose** | Provides longer-dated exposure with quarterly expiration cycles. Often used for portfolio hedging and institutional strategies. |
| **Interpretation** | Quarterly options have significant open interest and are used for portfolio rolling. They often have different settlement procedures (e.g., NSE quarterly expiry uses the final hour VWAP). |
| **Dependencies** | Exchange listing schedule, quarterly settlement rules |
| **Related Concepts** | GLS-013 Expiration Date, GLS-032 Weekly Option, GLS-501 Settlement |
| **Used By** | Institutional investors, portfolio managers |
| **Primary Source** | MAC Ch. 1; NAT Ch. 1 |
| **Secondary Sources** | NSE India; CBOE; SEBI |
| **Classification** | Dynamic (exchange-specific) |

---

#### GLS-034 — Synthetic Position

| Field | Value |
|-------|-------|
| **Abbreviation** | Synthetic |
| **Definition** | A position created using options that replicates the payoff profile of another instrument or position. |
| **Purpose** | Allows traders to create equivalent exposures using different instruments, often for cost, margin, or regulatory advantages. |
| **Formula** | Synthetic Long Stock = Long Call + Short Put (same strike, same expiry); Synthetic Short Stock = Short Call + Long Put; Synthetic Long Call = Long Stock + Long Put; Synthetic Short Put = Short Stock + Short Call |
| **Interpretation** | Synthetic positions rely on put-call parity. They are used to exploit pricing discrepancies, manage tax implications, and adjust position exposure without trading the underlying. |
| **Dependencies** | Put-call parity, interest rates, dividends |
| **Related Concepts** | GLS-052 Put-Call Parity, GLS-055 Cost of Carry, GLS-342 Conversion, GLS-343 Reversal |
| **Used By** | Arbitrageurs, position managers, tax-aware traders |
| **Primary Source** | NAT Ch. 11; MAC Ch. 21 |
| **Secondary Sources** | CBOE; OCC |
| **Classification** | Stable |

---

#### GLS-035 — Derivative

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | A financial instrument whose value is derived from the value of an underlying asset, index, or reference rate. |
| **Purpose** | Provides risk transfer, price discovery, and leverage. Options and futures are the primary exchange-traded derivatives. |
| **Interpretation** | Derivatives allow market participants to hedge, speculate, and arbitrage. They can be exchange-traded (standardized) or over-the-counter (customized). Options are a type of derivative with non-linear payoff profiles. |
| **Dependencies** | Underlying asset, market infrastructure, regulation |
| **Related Concepts** | GLS-001 Underlying Asset, GLS-051 Call Option, GLS-052 Put Option, GLS-036 Futures Contract |
| **Used By** | All market participants |
| **Primary Source** | NAT Ch. 1; MAC Ch. 1 |
| **Secondary Sources** | SEBI; CBOE; OCC; CFA Institute |
| **Classification** | Stable |

---

#### GLS-036 — Futures Contract

| Field | Value |
|-------|-------|
| **Abbreviation** | Futures |
| **Definition** | A standardized, exchange-traded contract to buy or sell an underlying asset at a predetermined price on a future date, with daily marking-to-market. |
| **Purpose** | Provides price discovery, hedging, and leveraged speculation. Futures are the underlying for futures options. |
| **Interpretation** | Futures differ from forwards in that they are marked to market daily (settlement cash flows occur daily). Futures prices converge to spot at expiry. Futures are used for delta hedging, directional exposure, and spread trading. |
| **Dependencies** | Spot price, interest rates, carry costs |
| **Related Concepts** | GLS-004 Futures Price, GLS-030 Futures Option, GLS-055 Cost of Carry |
| **Used By** | Hedgers, speculators, arbitrageurs |
| **Primary Source** | NAT Ch. 15; MAC Ch. 31 |
| **Secondary Sources** | CME Group; NSE India; SEBI |
| **Classification** | Stable |

---

#### GLS-037 — Index

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | A statistical measure of the value of a basket of stocks, representing a market segment or the overall market. |
| **Purpose** | Provides a benchmark for market performance, underlies index derivatives (futures and options), and serves as a basis for passive investment products. |
| **Interpretation** | NIFTY 50: 50 largest Indian stocks by market cap. BANKNIFTY: most liquid Indian banking stocks. S&P 500: 500 largest US stocks. Indices are calculated using free-float market capitalization weighting. |
| **Dependencies** | Constituent stock prices, index methodology, rebalancing schedule |
| **Related Concepts** | GLS-028 Index Option, GLS-036 Futures Contract |
| **Used By** | Passive investors, active managers, derivatives traders |
| **Primary Source** | MUR Ch. 1; NSE India NIFTY, BANKNIFTY |
| **Secondary Sources** | NSE Indices; S&P Dow Jones Indices; SEBI |
| **Classification** | Stable (concept); Dynamic (constituents) |

---

#### GLS-038 — NIFTY 50

| Field | Value |
|-------|-------|
| **Abbreviation** | NIFTY |
| **Definition** | The flagship index of the National Stock Exchange of India, comprising the 50 largest and most liquid Indian stocks across various sectors. |
| **Purpose** | Primary benchmark for Indian equity markets. Underlying for the most liquid index derivatives in India. |
| **Interpretation** | NIFTY options are European-style, cash-settled. Lot size = 50. Expiry: weekly (Thursday) and monthly (last Thursday). NIFTY is a free-float market capitalization-weighted index. |
| **Dependencies** | Constituent stocks, index methodology, SEBI regulations |
| **Related Concepts** | GLS-039 BANKNIFTY, GLS-028 Index Option, GLS-037 Index |
| **Used By** | All Indian market participants |
| **Primary Source** | NSE India NIFTY |
| **Secondary Sources** | NSE Indices; SEBI |
| **Classification** | Dynamic (constituents and methodology subject to change) |

---

#### GLS-039 — BANKNIFTY

| Field | Value |
|-------|-------|
| **Abbreviation** | BANKNIFTY |
| **Definition** | The banking sector index of the National Stock Exchange of India, comprising the most liquid and large-cap Indian banking stocks. |
| **Purpose** | Provides sector-specific exposure to the Indian banking industry. Underlying for highly liquid index derivatives. |
| **Interpretation** | BANKNIFTY options are European-style, cash-settled. Lot size = 25. Expiry: weekly (Tuesday) and monthly. BANKNIFTY is more volatile than NIFTY and has a distinct skew pattern. |
| **Dependencies** | Constituent banking stocks, RBI policy, economic conditions |
| **Related Concepts** | GLS-038 NIFTY 50, GLS-028 Index Option, GLS-037 Index |
| **Used By** | Indian market participants, sector traders |
| **Primary Source** | NSE India BANKNIFTY |
| **Secondary Sources** | NSE Indices; SEBI; RBI |
| **Classification** | Dynamic (constituents subject to change) |

---

#### GLS-040 — India VIX

| Field | Value |
|-------|-------|
| **Abbreviation** | India VIX |
| **Definition** | The volatility index for the Indian equity market, computed from the order book of NIFTY Option prices. It measures the market's expectation of 30-day forward volatility. |
| **Purpose** | Provides a real-time measure of market risk and sentiment. Used for volatility trading, hedging, and as a fear gauge. |
| **Formula** | India VIX = 100 × √(σ²) where σ² is the 30-day implied variance computed from a weighted portfolio of NIFTY options |
| **Units** | Percentage points (annualized) |
| **Interpretation** | India VIX above 25 indicates elevated fear/uncertainty. Below 15 indicates complacency. India VIX typically trades higher than VIX due to higher inherent market volatility. There is a negative correlation between India VIX and NIFTY (leverage effect). |
| **Dependencies** | NIFTY option prices, time to expiry, market conditions |
| **Related Concepts** | GLS-201 Implied Volatility, GLS-202 VIX, GLS-203 Volatility Index |
| **Used By** | Risk management, volatility trading, market timing |
| **Primary Source** | NSE India INDIA_VIX |
| **Secondary Sources** | NSE India; SEBI |
| **Classification** | Stable (methodology); Dynamic (value) |

---

#### GLS-041 — VIX

| Field | Value |
|-------|-------|
| **Abbreviation** | VIX |
| **Definition** | The CBOE Volatility Index, measuring the market's expectation of 30-day forward volatility implied by S&P 500 index option prices. |
| **Purpose** | The most widely followed measure of equity market volatility and investor sentiment. Underlying for VIX futures and options. |
| **Formula** | VIX = 100 × √(σ²) where σ² is computed from a weighted portfolio of SPX options across a range of strikes |
| **Units** | Percentage points (annualized) |
| **Interpretation** | VIX above 30 indicates high fear. Below 15 indicates low fear. VIX tends to spike during market crises and mean-revert afterward. VIX futures typically trade in contango. |
| **Dependencies** | SPX option prices, market conditions |
| **Related Concepts** | GLS-040 India VIX, GLS-201 Implied Volatility, GLS-203 Volatility Index |
| **Used By** | Risk management, volatility trading, portfolio hedging |
| **Primary Source** | CBOE; SVT Ch. 12 |
| **Secondary Sources** | CBOE; Hull |
| **Classification** | Stable (methodology); Dynamic (value) |

---

#### GLS-042 — National Stock Exchange (NSE)

| Field | Value |
|-------|-------|
| **Abbreviation** | NSE |
| **Definition** | The leading stock exchange of India, headquartered in Mumbai. It is the largest derivatives exchange in India by trading volume. |
| **Purpose** | Provides a transparent, electronic trading platform for equities, derivatives (futures and options), currencies, and debt securities. |
| **Interpretation** | NSE operates the NIFTY 50 and BANKNIFTY indices. It offers weekly and monthly option expiries. NSE Clearing (formerly NSCCL) acts as the central counterparty for all trades. |
| **Dependencies** | SEBI regulations, market participants, clearing infrastructure |
| **Related Concepts** | GLS-043 NSE Clearing, GLS-044 SEBI, GLS-038 NIFTY 50, GLS-039 BANKNIFTY |
| **Used By** | All Indian market participants |
| **Primary Source** | NSE India NSE |
| **Secondary Sources** | SEBI; NSE India |
| **Classification** | Dynamic (rules and regulations subject to change) |

---

#### GLS-043 — NSE Clearing

| Field | Value |
|-------|-------|
| **Abbreviation** | NSE Clearing (formerly NSCCL) |
| **Definition** | The clearing corporation of the National Stock Exchange of India, acting as the central counterparty (CCP) for all trades executed on NSE. |
| **Purpose** | Guarantees settlement of all trades, manages counterparty risk through margining, and ensures smooth clearing and settlement operations. |
| **Interpretation** | NSE Clearing novates all trades (becomes buyer to every seller and seller to every buyer). It collects initial and maintenance margins, marks positions to market daily, and manages default risk through a settlement guarantee fund. |
| **Dependencies** | SEBI regulations, NSE trading activity, member capital adequacy |
| **Related Concepts** | GLS-042 NSE, GLS-044 SEBI, GLS-521 Margin, GLS-501 Settlement |
| **Used By** | All NSE trading members, clearing members |
| **Primary Source** | NSE India; NSE Clearing |
| **Secondary Sources** | SEBI |
| **Classification** | Dynamic (rules subject to regulatory change) |

---

#### GLS-044 — SEBI

| Field | Value |
|-------|-------|
| **Abbreviation** | SEBI |
| **Definition** | The Securities and Exchange Board of India — the statutory regulatory body for the securities market in India. |
| **Purpose** | Protects investor interests, regulates securities markets, and promotes the development of the securities market. |
| **Interpretation** | SEBI regulates stock exchanges, clearing corporations, depositories, mutual funds, and market intermediaries. It sets margin rules, position limits, lot size guidelines, and settlement regulations for the derivatives market. |
| **Dependencies** | Securities market, government policy |
| **Related Concepts** | GLS-042 NSE, GLS-043 NSE Clearing, GLS-751 Regulatory Framework |
| **Used By** | All Indian market participants and intermediaries |
| **Primary Source** | SEBI |
| **Secondary Sources** | NSE India |
| **Classification** | Dynamic (regulations subject to change) |

---

#### GLS-045 — CBOE

| Field | Value |
|-------|-------|
| **Abbreviation** | CBOE |
| **Definition** | The Chicago Board Options Exchange — the largest options exchange in the United States and the creator of the VIX index. |
| **Purpose** | Provides a regulated marketplace for trading listed options, including equity, index, and volatility derivatives. |
| **Interpretation** | CBOE pioneered listed options trading in 1973. It offers SPX (S&P 500 index) options, VIX futures and options, and a wide range of equity options. CBOE is the primary source for US options market data and volatility indices. |
| **Dependencies** | SEC regulations, market participants |
| **Related Concepts** | GLS-041 VIX, GLS-028 Index Option, GLS-029 Equity Option |
| **Used By** | US and global options traders |
| **Primary Source** | CBOE Options Institute |
| **Secondary Sources** | OCC; SEC |
| **Classification** | Dynamic (rules subject to regulatory change) |

---

#### GLS-046 — OCC

| Field | Value |
|-------|-------|
| **Abbreviation** | OCC |
| **Definition** | The Options Clearing Corporation — the central counterparty (CCP) for all US-listed options. |
| **Purpose** | Guarantees the settlement of all US-listed options trades, manages counterparty risk, and standardizes clearing operations. |
| **Interpretation** | OCC novates all US options trades. It sets margin requirements, manages exercise and assignment, and maintains a clearing fund to cover member defaults. OCC is regulated by the SEC and CFTC. |
| **Dependencies** | SEC regulations, exchange trading activity |
| **Related Concepts** | GLS-045 CBOE, GLS-521 Margin, GLS-501 Settlement |
| **Used By** | All US options market participants |
| **Primary Source** | OCC |
| **Secondary Sources** | CBOE; SEC |
| **Classification** | Dynamic (rules subject to regulatory change) |

---

#### GLS-047 — CME Group

| Field | Value |
|-------|-------|
| **Abbreviation** | CME |
| **Definition** | The Chicago Mercantile Exchange Group — the world's largest derivatives exchange, offering futures and options on futures across all major asset classes. |
| **Purpose** | Provides a global marketplace for risk management and price discovery through listed derivatives. |
| **Interpretation** | CME offers options on futures for commodities (gold, crude oil, agricultural), currencies (EUR/USD, JPY/USD), interest rates (Eurodollars, Treasuries), and equity indices (E-mini S&P 500). CME Clearing acts as the CCP. |
| **Dependencies** | CFTC regulations, global market participants |
| **Related Concepts** | GLS-030 Futures Option, GLS-036 Futures Contract |
| **Used By** | Global institutional and retail traders |
| **Primary Source** | CME Group Education |
| **Secondary Sources** | CFTC |
| **Classification** | Dynamic (rules subject to regulatory change) |

---

#### GLS-048 — Contract Specifications

| Field | Value |
|-------|-------|
| **Abbreviation** | Specs |
| **Definition** | The standardized terms and conditions defining an option or futures contract as set by the exchange. |
| **Purpose** | Ensures all market participants trade identical contracts with known terms, enabling liquidity and price discovery. |
| **Key Fields** | Underlying asset, contract multiplier/lot size, strike price intervals, expiration cycle, exercise style, settlement method, last trading day, margin requirements |
| **Interpretation** | Contract specifications vary by exchange and underlying asset. Traders must verify specifications before trading. NSE publishes contract specifications for each derivative instrument. |
| **Dependencies** | Exchange rules, regulatory requirements |
| **Related Concepts** | GLS-019 Contract Multiplier, GLS-020 Lot Size, GLS-013 Expiration Date |
| **Used By** | All market participants |
| **Primary Source** | NSE India CONTRACT_SPECIFICATIONS; CBOE; CME |
| **Secondary Sources** | OCC; SEBI |
| **Classification** | Dynamic (subject to exchange revision) |

---

#### GLS-049 — Option Chain

| Field | Value |
|-------|-------|
| **Abbreviation** | Chain |
| **Definition** | A listing of all available option contracts for a given underlying asset, organized by strike price and expiration date, showing bid, ask, last price, volume, open interest, and implied volatility. |
| **Purpose** | Provides a comprehensive view of the option market for a given underlying, enabling price discovery, strategy construction, and market analysis. |
| **Interpretation** | The option chain is the primary data source for options traders. It reveals liquidity (bid-ask spreads, volume, OI), implied volatility (across strikes and expiries), and market sentiment (put-call ratio, skew). |
| **Dependencies** | Exchange data feed, market activity |
| **Related Concepts** | GLS-021 Open Interest, GLS-022 Trading Volume, GLS-025 Bid-Ask Spread, GLS-201 Implied Volatility |
| **Used By** | All options traders, market analysts, automated systems |
| **Primary Source** | NSE India OPTION_CHAIN; CBOE |
| **Secondary Sources** | NSE India; CBOE |
| **Classification** | Dynamic (real-time data) |

---

#### GLS-050 — Trading Hours

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The designated times during which an exchange is open for trading. |
| **Purpose** | Defines when market participants can enter, exit, and manage positions. |
| **Interpretation** | NSE equity derivatives: 9:15 AM to 3:30 PM IST (Monday–Friday). CBOE: 8:30 AM to 3:15 PM CT (regular hours). Some exchanges offer pre-market and after-hours sessions. Trading hours affect volatility patterns, liquidity, and strategy timing. |
| **Dependencies** | Exchange rules, regulatory approval |
| **Related Concepts** | GLS-042 NSE, GLS-045 CBOE |
| **Used By** | All market participants |
| **Primary Source** | NSE India; CBOE; CME |
| **Secondary Sources** | SEBI; SEC |
| **Classification** | Dynamic (subject to exchange revision) |

---

### OPTIONS

---

#### GLS-051 — Call Option

| Field | Value |
|-------|-------|
| **Abbreviation** | Call |
| **Definition** | An option contract that gives the buyer the right, but not the obligation, to buy the underlying asset at the strike price on or before expiration. |
| **Purpose** | Provides bullish directional exposure with limited risk (premium paid). Used for speculation, hedging short positions, and income generation (when sold). |
| **Formula** | Call Payoff at Expiry = max(0, S_T − K); Call Profit = max(0, S_T − K) − Premium |
| **Units** | Currency units per share/unit |
| **Interpretation** | Long calls profit from rising prices. Short calls profit from falling or stable prices but have unlimited risk. Call delta is positive (0 to +1). |
| **Dependencies** | S, K, T, σ, r, dividends |
| **Related Concepts** | GLS-052 Put Option, GLS-005 Strike Price, GLS-012 Option Premium, GLS-151 Delta |
| **Used By** | Directional traders, hedgers, income seekers |
| **Primary Source** | NAT Ch. 1; MAC Ch. 1 |
| **Secondary Sources** | CBOE; NSE India |
| **Classification** | Stable |

---

#### GLS-052 — Put Option

| Field | Value |
|-------|-------|
| **Abbreviation** | Put |
| **Definition** | An option contract that gives the buyer the right, but not the obligation, to sell the underlying asset at the strike price on or before expiration. |
| **Purpose** | Provides bearish directional exposure with limited risk (premium paid). Used for speculation, hedging long positions, and income generation (when sold). |
| **Formula** | Put Payoff at Expiry = max(0, K − S_T); Put Profit = max(0, K − S_T) − Premium |
| **Units** | Currency units per share/unit |
| **Interpretation** | Long puts profit from falling prices. Short puts profit from rising or stable prices but have significant risk (obligation to buy at strike). Put delta is negative (0 to −1). |
| **Dependencies** | S, K, T, σ, r, dividends |
| **Related Concepts** | GLS-051 Call Option, GLS-005 Strike Price, GLS-012 Option Premium, GLS-151 Delta |
| **Used By** | Directional traders, hedgers, income seekers |
| **Primary Source** | NAT Ch. 1; MAC Ch. 1 |
| **Secondary Sources** | CBOE; NSE India |
| **Classification** | Stable |

---

#### GLS-053 — Put-Call Parity

| Field | Value |
|-------|-------|
| **Abbreviation** | PCP |
| **Definition** | The fundamental no-arbitrage relationship linking the prices of European call and put options with the same strike price and expiration date. |
| **Purpose** | Provides a consistency check for option prices. Enables synthetic position construction and arbitrage detection. |
| **Formula** | C + Ke^(−rT) = P + S (for European options on non-dividend-paying assets); C + Ke^(−rT) = P + S − PV(Div) (with dividends) |
| **Units** | Currency units |
| **Interpretation** | Violations of put-call parity create arbitrage opportunities (conversion/reversal). The relationship is model-independent and holds under any pricing model that respects no-arbitrage. |
| **Dependencies** | Interest rates, dividends, time to expiry |
| **Related Concepts** | GLS-034 Synthetic Position, GLS-342 Conversion, GLS-343 Reversal, GLS-055 Cost of Carry |
| **Used By** | Arbitrageurs, option traders, pricing model validation |
| **Primary Source** | NAT Ch. 3, 11; SOTP Ch. 3 |
| **Secondary Sources** | Hull Ch. 9; CFA Institute |
| **Classification** | Stable |

---

#### GLS-054 — Black-Scholes-Merton Model

| Field | Value |
|-------|-------|
| **Abbreviation** | BSM, Black-Scholes |
| **Definition** | A mathematical model for pricing European options, developed by Fischer Black, Myron Scholes, and Robert Merton. It provides a closed-form solution for option prices under a set of simplifying assumptions. |
| **Purpose** | The foundational pricing model for European options. Used to compute theoretical option values, derive Greeks, and extract implied volatility. |
| **Formula** | Call: c = Se^(−qT)N(d₁) − Ke^(−rT)N(d₂); Put: p = Ke^(−rT)N(−d₂) − Se^(−qT)N(−d₁); where d₁ = [ln(S/K) + (r − q + σ²/2)T] / (σ√T); d₂ = d₁ − σ√T |
| **Units** | Currency units |
| **Interpretation** | BSM assumes: constant volatility, constant interest rates, continuous hedging, no transaction costs, lognormal returns, European exercise. Despite its limitations, BSM is the industry standard for quoting option prices (via implied volatility). |
| **Dependencies** | S, K, T, σ, r, dividends |
| **Related Concepts** | GLS-053 Put-Call Parity, GLS-151 Delta, GLS-152 Gamma, GLS-153 Vega, GLS-155 Theta, GLS-201 Implied Volatility |
| **Used By** | All options traders, risk managers, quantitative analysts |
| **Primary Source** | NAT Ch. 3; SOTP Ch. 4, 5; SVT Ch. 1 |
| **Secondary Sources** | Hull Ch. 13–15; CFA Institute |
| **Classification** | Stable |

---

#### GLS-055 — Cost of Carry

| Field | Value |
|-------|-------|
| **Abbreviation** | Carry |
| **Definition** | The net cost of holding a position in an asset, including financing costs, storage costs, and dividends or convenience yield. |
| **Purpose** | Determines the forward/futures price relative to spot. A critical input to option pricing models and arbitrage calculations. |
| **Formula** | Carry = r − q (for equity indices with continuous dividend yield); Carry = r + u − c (for commodities, where u = storage cost, c = convenience yield) |
| **Units** | Rate (decimal or percentage) |
| **Interpretation** | Positive carry (r > q) means futures trade at a premium to spot (contango). Negative carry (r < q) means futures trade at a discount (backwardation). Carry affects option pricing through the forward price. |
| **Dependencies** | Interest rates, dividend yield, storage costs, convenience yield |
| **Related Concepts** | GLS-003 Forward Price, GLS-004 Futures Price, GLS-053 Put-Call Parity |
| **Used By** | Pricing models, arbitrage strategies, futures trading |
| **Primary Source** | NAT Ch. 3; SOTP Ch. 4 |
| **Secondary Sources** | Hull Ch. 5; CFA Institute |
| **Classification** | Stable |

---

#### GLS-056 — Risk-Free Rate

| Field | Value |
|-------|-------|
| **Abbreviation** | r, R_f |
| **Definition** | The theoretical rate of return of an investment with zero risk of financial loss. In practice, typically proxied by government bond yields of the relevant currency and maturity. |
| **Purpose** | Input to option pricing models (BSM), discount rate for present value calculations, and benchmark for cost of carry. |
| **Units** | Rate (decimal or percentage, annualized) |
| **Interpretation** | Higher risk-free rates increase call prices and decrease put prices (through carry effects). The choice of risk-free rate (T-bill, OIS, government bond) depends on the market and model. |
| **Dependencies** | Central bank policy, economic conditions, time horizon |
| **Related Concepts** | GLS-055 Cost of Carry, GLS-054 BSM Model, GLS-156 Rho |
| **Used By** | All pricing models, arbitrage calculations, margin calculations |
| **Primary Source** | NAT Ch. 3; SOTP Ch. 4 |
| **Secondary Sources** | Hull Ch. 5; CFA Institute |
| **Classification** | Dynamic (changes with economic conditions) |

---

#### GLS-057 — Dividend Yield

| Field | Value |
|-------|-------|
| **Abbreviation** | q, δ |
| **Definition** | The annualized dividend payment as a percentage of the stock price. For indices, the weighted average dividend yield of constituent stocks. |
| **Purpose** | Input to option pricing models. Dividends reduce call prices and increase put prices by reducing the expected future stock price. |
| **Formula** | q = Annual Dividend per Share / Stock Price (for individual stocks); q = Σ (Dividend_i × Weight_i) (for indices) |
| **Units** | Rate (decimal or percentage, annualized) |
| **Interpretation** | Higher dividend yields decrease call values and increase put values. Dividends affect early exercise decisions for American calls. For index options, the dividend yield is the weighted average of constituent dividends. |
| **Dependencies** | Company dividend policy, index composition |
| **Related Concepts** | GLS-055 Cost of Carry, GLS-054 BSM Model, GLS-017 American Option |
| **Used By** | Pricing models, early exercise analysis, arbitrage |
| **Primary Source** | NAT Ch. 3; SOTP Ch. 4 |
| **Secondary Sources** | Hull Ch. 13; CFA Institute |
| **Classification** | Dynamic (changes with dividend declarations) |

---

#### GLS-058 — No-Arbitrage Principle

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The principle that two portfolios with identical future payoffs must have the same current price. If they do not, an arbitrage opportunity exists. |
| **Purpose** | The foundational principle underlying all derivative pricing models. Ensures internal consistency of market prices. |
| **Interpretation** | No-arbitrage is the basis for put-call parity, forward pricing, and synthetic relationships. In efficient markets, arbitrage opportunities are quickly exploited and eliminated. Transaction costs and trading restrictions create bounds within which prices can deviate. |
| **Dependencies** | Market efficiency, transaction costs, trading restrictions |
| **Related Concepts** | GLS-053 Put-Call Parity, GLS-003 Forward Price, GLS-034 Synthetic Position |
| **Used By** | All pricing models, arbitrage strategies |
| **Primary Source** | NAT Ch. 3; SOTP Ch. 3 |
| **Secondary Sources** | Hull Ch. 1; CFA Institute |
| **Classification** | Stable |

---

#### GLS-059 — Option Class

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | All options of the same type (call or put) on the same underlying asset. |
| **Purpose** | Classification system for options. All calls on NIFTY belong to the same option class. |
| **Interpretation** | Option class is used for position limit calculations and regulatory reporting. A trader's position in an option class is aggregated across all series. |
| **Dependencies** | Underlying asset, option type |
| **Related Concepts** | GLS-060 Option Series, GLS-061 Option Type |
| **Used By** | Position limit monitoring, regulatory compliance |
| **Primary Source** | NAT Ch. 1; OCC |
| **Secondary Sources** | NSE India; SEBI |
| **Classification** | Stable |

---

#### GLS-060 — Option Series

| Field | Value |
|-------|-------|
| **Abbreviation** | Series |
| **Definition** | All options of the same class with the same strike price and expiration date. |
| **Purpose** | Identifies a specific option contract. Each series has a unique symbol and is traded independently. |
| **Interpretation** | A specific option series (e.g., NIFTY 24,000 Call expiring July 30, 2026) has its own bid, ask, volume, OI, and implied volatility. Series are listed and delisted by the exchange. |
| **Dependencies** | Strike price, expiration date, option class |
| **Related Concepts** | GLS-059 Option Class, GLS-061 Option Type |
| **Used By** | Trade execution, position tracking |
| **Primary Source** | NAT Ch. 1; NSE India |
| **Secondary Sources** | CBOE; OCC |
| **Classification** | Stable |

---

#### GLS-061 — Option Type

| Field | Value |
|-------|-------|
| **Abbreviation** | Type |
| **Definition** | The classification of an option as either a call (right to buy) or a put (right to sell). |
| **Purpose** | Fundamental classification determining the option's payoff structure and behavior. |
| **Interpretation** | Call and put options have opposite delta signs, different intrinsic value formulas, and different strategy applications. All option strategies are constructed from combinations of calls and puts. |
| **Dependencies** | N/A |
| **Related Concepts** | GLS-051 Call Option, GLS-052 Put Option |
| **Used By** | All option analysis |
| **Primary Source** | NAT Ch. 1; MAC Ch. 1 |
| **Classification** | Stable |

---

#### GLS-062 — Exercise Style

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The rules governing when an option can be exercised: American (any time before expiry) or European (only at expiry). |
| **Purpose** | Determines pricing methodology, early exercise behavior, and assignment risk. |
| **Interpretation** | American options are more expensive than equivalent European options due to the early exercise feature. European options are simpler to price and have no assignment risk before expiry. |
| **Dependencies** | Exchange specifications, underlying asset type |
| **Related Concepts** | GLS-017 American Option, GLS-018 European Option, GLS-015 Exercise |
| **Used By** | Pricing models, strategy selection, risk management |
| **Primary Source** | NAT Ch. 1, 12; MAC Ch. 1 |
| **Secondary Sources** | CBOE; NSE India; OCC |
| **Classification** | Stable |

---

#### GLS-063 — Settlement Method

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The method by which an option contract is settled upon exercise: physical delivery of the underlying asset or cash payment of the intrinsic value. |
| **Purpose** | Determines what happens when an option is exercised. Affects margin requirements and position management. |
| **Types** | Physical Settlement (delivery of underlying shares); Cash Settlement (payment of intrinsic value in cash) |
| **Interpretation** | Index options are cash-settled. Equity options are physically settled in most markets. NSE index options (NIFTY, BANKNIFTY) are cash-settled based on the closing index value. |
| **Dependencies** | Exchange rules, underlying asset type |
| **Related Concepts** | GLS-501 Cash Settlement, GLS-502 Physical Settlement, GLS-015 Exercise |
| **Used By** | All option holders and writers |
| **Primary Source** | NAT Ch. 1; MAC Ch. 1 |
| **Secondary Sources** | NSE India; OCC; CBOE |
| **Classification** | Stable (concept); Dynamic (specific rules per exchange) |

---

#### GLS-064 — Premium Financing

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The cost of capital tied up in an option position. For long options, the premium paid represents an upfront capital outlay. For short options, margin is required. |
| **Purpose** | Accounts for the opportunity cost of capital in option trading. Affects strategy profitability calculations. |
| **Interpretation** | Long options require upfront premium payment, which has a financing cost. Short options generate premium income but require margin. The financing cost is captured in the BSM model through the risk-free rate. |
| **Dependencies** | Interest rates, margin requirements |
| **Related Concepts** | GLS-012 Option Premium, GLS-521 Margin, GLS-055 Cost of Carry |
| **Used By** | Position sizing, strategy evaluation, P&L attribution |
| **Primary Source** | NAT Ch. 3; SOTP Ch. 4 |
| **Classification** | Stable |

---

#### GLS-065 — Option Buyer

| Field | Value |
|-------|-------|
| **Abbreviation** | Holder, Long |
| **Definition** | The party that purchases an option contract by paying the premium, acquiring the right but not the obligation to exercise. |
| **Purpose** | The option buyer has limited risk (premium paid) and unlimited profit potential (for long calls). |
| **Interpretation** | Option buyers pay theta (time decay) and benefit from favorable price movements. They have no margin requirements (premium is paid in full). Maximum loss is the premium paid. |
| **Dependencies** | Premium payment |
| **Related Concepts** | GLS-066 Option Writer, GLS-012 Option Premium |
| **Used By** | All option traders |
| **Primary Source** | NAT Ch. 1; MAC Ch. 1 |
| **Classification** | Stable |

---

#### GLS-066 — Option Writer

| Field | Value |
|-------|-------|
| **Abbreviation** | Seller, Short |
| **Definition** | The party that sells an option contract, receiving the premium and assuming the obligation to fulfill the contract if assigned. |
| **Purpose** | The option writer collects premium income but assumes the risk of adverse price movements. |
| **Interpretation** | Option writers collect theta (time decay) but face significant risk. Short calls have unlimited risk. Short puts have significant risk (stock can fall to zero). Writers must post margin. Maximum profit is the premium received. |
| **Dependencies** | Margin requirements, assignment risk |
| **Related Concepts** | GLS-065 Option Buyer, GLS-012 Option Premium, GLS-521 Margin, GLS-282 Assignment Risk |
| **Used By** | Income seekers, hedgers, market makers |
| **Primary Source** | NAT Ch. 1; MAC Ch. 1 |
| **Classification** | Stable |

---

#### GLS-067 — Naked Option

| Field | Value |
|-------|-------|
| **Abbreviation** | Naked, Uncovered |
| **Definition** | An option position that is not accompanied by an offsetting position in the underlying asset or a related option. |
| **Purpose** | Describes a standalone short option position with no hedge. |
| **Interpretation** | Naked short calls have unlimited risk. Naked short puts have significant risk. Exchanges and brokers impose higher margin requirements for naked options. Most retail traders are restricted from trading naked options. |
| **Dependencies** | Margin requirements, broker policies |
| **Related Concepts** | GLS-066 Option Writer, GLS-521 Margin, GLS-285 Naked Option Risk |
| **Used By** | Advanced traders, market makers |
| **Primary Source** | NAT Ch. 2; MAC Ch. 1 |
| **Secondary Sources** | CBOE; OCC; SEBI |
| **Classification** | Stable |

---

#### GLS-068 — Covered Option

| Field | Value |
|-------|-------|
| **Abbreviation** | Covered |
| **Definition** | An option position that is accompanied by an offsetting position in the underlying asset. Specifically, a short call covered by a long stock position (covered call). |
| **Purpose** | Reduces the risk of option writing by holding the underlying asset. |
| **Interpretation** | A covered call (long stock + short call) limits upside but provides income and partial downside protection. A covered put (short stock + short put) is less common. Covered options have lower margin requirements than naked options. |
| **Dependencies** | Underlying position |
| **Related Concepts** | GLS-067 Naked Option, GLS-344 Covered Call, GLS-345 Protective Put |
| **Used By** | Income-oriented traders, conservative option sellers |
| **Primary Source** | NAT Ch. 2; MAC Ch. 4 |
| **Classification** | Stable |

---

#### GLS-069 — Option Spread

| Field | Value |
|-------|-------|
| **Abbreviation** | Spread |
| **Definition** | A position consisting of two or more options of the same type (calls or puts) on the same underlying asset, typically with different strikes or expiries. |
| **Purpose** | Creates defined-risk/reward profiles, reduces cost, and expresses specific market views (directional, volatility, time). |
| **Types** | Vertical Spread (different strikes, same expiry); Horizontal/Calendar Spread (same strike, different expiries); Diagonal Spread (different strikes and expiries) |
| **Interpretation** | Spreads limit both profit and loss compared to outright options. They are the building blocks of most advanced option strategies. Margin requirements for spreads are typically lower than for naked options. |
| **Dependencies** | Strike prices, expiration dates, option type |
| **Related Concepts** | GLS-346 Vertical Spread, GLS-347 Calendar Spread, GLS-348 Diagonal Spread |
| **Used By** | All option traders |
| **Primary Source** | NAT Ch. 7, 8, 10; MAC Ch. 7–14 |
| **Classification** | Stable |

---

#### GLS-070 — Vertical Spread

| Field | Value |
|-------|-------|
| **Abbreviation** | Vertical |
| **Definition** | An option spread involving options of the same type (calls or puts) with the same expiration date but different strike prices. |
| **Purpose** | Creates a defined-risk, defined-reward position that expresses a directional or volatility view within a specific price range. |
| **Types** | Bull Call Spread (long lower strike call + short higher strike call); Bear Put Spread (long higher strike put + short lower strike put); Bear Call Spread (short lower strike call + long higher strike call); Bull Put Spread (short higher strike put + long lower strike put) |
| **Interpretation** | Vertical spreads cap both profit and loss. Debit spreads (bull call, bear put) cost money to enter. Credit spreads (bear call, bull put) receive money to enter. Maximum profit/loss is known at entry. |
| **Dependencies** | Strike prices, expiration date |
| **Related Concepts** | GLS-069 Option Spread, GLS-346 Bull Call Spread, GLS-347 Bear Put Spread |
| **Used By** | Directional traders, income seekers |
| **Primary Source** | NAT Ch. 10; MAC Ch. 7, 8, 22 |
| **Classification** | Stable |

---

#### GLS-071 — Calendar Spread

| Field | Value |
|-------|-------|
| **Abbreviation** | Calendar, Time Spread, Horizontal Spread |
| **Definition** | An option spread involving options of the same type (calls or puts) with the same strike price but different expiration dates. |
| **Purpose** | Profits from the differential time decay between near-term and longer-term options. Expresses a view on volatility term structure. |
| **Interpretation** | A long calendar spread (buy longer-term option, sell near-term option) profits from stable prices and time decay of the short leg. Maximum profit occurs when the underlying is at the strike at the near-term expiry. Calendar spreads are vega-positive for the long leg and vega-negative for the short leg. |
| **Dependencies** | Strike price, expiration dates, volatility term structure |
| **Related Concepts** | GLS-069 Option Spread, GLS-348 Diagonal Spread, GLS-210 Term Structure |
| **Used By** | Volatility traders, theta collectors |
| **Primary Source** | NAT Ch. 8; MAC Ch. 11 |
| **Classification** | Stable |

---

#### GLS-072 — Diagonal Spread

| Field | Value |
|-------|-------|
| **Abbreviation** | Diagonal |
| **Definition** | An option spread involving options of the same type (calls or puts) with different strike prices and different expiration dates. |
| **Purpose** | Combines the features of vertical and calendar spreads. Allows traders to express both directional and volatility views simultaneously. |
| **Interpretation** | Diagonal spreads offer more flexibility than pure vertical or calendar spreads. A bullish diagonal might involve buying a longer-term call at a lower strike and selling a near-term call at a higher strike. The risk/reward profile is more complex than vertical or calendar spreads. |
| **Dependencies** | Strike prices, expiration dates |
| **Related Concepts** | GLS-070 Vertical Spread, GLS-071 Calendar Spread, GLS-069 Option Spread |
| **Used By** | Advanced option traders |
| **Primary Source** | NAT Ch. 8; MAC Ch. 11 |
| **Classification** | Stable |

---

#### GLS-073 — Debit Spread

| Field | Value |
|-------|-------|
| **Abbreviation** | Debit |
| **Definition** | An option spread that requires a net payment (debit) to establish. The premium paid exceeds the premium received. |
| **Purpose** | Used when the trader expects the spread to widen in value. The maximum loss is the net debit paid. |
| **Examples** | Bull Call Spread (buy lower strike call, sell higher strike call); Bear Put Spread (buy higher strike put, sell lower strike put) |
| **Interpretation** | Debit spreads have limited risk (net debit) and limited reward (spread width minus net debit). They are typically used for directional trades with defined risk. |
| **Dependencies** | Strike prices, option premiums |
| **Related Concepts** | GLS-074 Credit Spread, GLS-070 Vertical Spread |
| **Used By** | Directional traders |
| **Primary Source** | NAT Ch. 10; MAC Ch. 7 |
| **Classification** | Stable |

---

#### GLS-074 — Credit Spread

| Field | Value |
|-------|-------|
| **Abbreviation** | Credit |
| **Definition** | An option spread that generates a net receipt (credit) when established. The premium received exceeds the premium paid. |
| **Purpose** | Used to collect premium income with defined risk. The maximum profit is the net credit received. |
| **Examples** | Bear Call Spread (sell lower strike call, buy higher strike call); Bull Put Spread (sell higher strike put, buy lower strike put) |
| **Interpretation** | Credit spreads have limited profit (net credit) and limited loss (spread width minus net credit). They are theta-positive strategies that profit from time decay and stable prices. |
| **Dependencies** | Strike prices, option premiums |
| **Related Concepts** | GLS-073 Debit Spread, GLS-070 Vertical Spread |
| **Used By** | Income seekers, theta collectors |
| **Primary Source** | NAT Ch. 10; MAC Ch. 7, 22 |
| **Classification** | Stable |

---

#### GLS-075 — Ratio Spread

| Field | Value |
|-------|-------|
| **Abbreviation** | Ratio |
| **Definition** | An option spread where the number of options bought differs from the number sold, creating an unbalanced position. |
| **Purpose** | Allows traders to customize risk/reward profiles, often to reduce cost or express a specific volatility view. |
| **Examples** | Call Ratio Spread (buy 1 ATM call, sell 2 OTM calls); Put Ratio Spread (buy 1 ATM put, sell 2 OTM puts) |
| **Interpretation** | Ratio spreads can be debit or credit depending on strikes. They have unlimited risk on one side if the underlying moves beyond the short strikes. They are used when the trader expects limited movement or volatility contraction. |
| **Dependencies** | Strike prices, ratio of contracts |
| **Related Concepts** | GLS-069 Option Spread, GLS-349 Butterfly Spread |
| **Used By** | Advanced option traders |
| **Primary Source** | NAT Ch. 8; MAC Ch. 10 |
| **Classification** | Stable |

---

#### GLS-076 — Straddle

| Field | Value |
|-------|-------|
| **Abbreviation** | Straddle |
| **Definition** | A position consisting of a long call and a long put (long straddle) or a short call and a short put (short straddle) with the same strike price and expiration date. |
| **Purpose** | Long straddle profits from large price movements in either direction (volatility play). Short straddle profits from stable prices and time decay. |
| **Formula** | Long Straddle Payoff = max(0, S_T − K) + max(0, K − S_T) − (Call Premium + Put Premium) |
| **Interpretation** | Long straddles are vega-positive and theta-negative. They require a large move to break even. Short straddles are vega-negative and theta-positive. They profit from time decay but have unlimited risk. |
| **Dependencies** | Strike price, expiration date, implied volatility |
| **Related Concepts** | GLS-077 Strangle, GLS-350 Iron Condor, GLS-349 Butterfly Spread |
| **Used By** | Volatility traders, event traders |
| **Primary Source** | NAT Ch. 8; MAC Ch. 20, 23 |
| **Classification** | Stable |

---

#### GLS-077 — Strangle

| Field | Value |
|-------|-------|
| **Abbreviation** | Strangle |
| **Definition** | A position consisting of a long OTM call and a long OTM put (long strangle) or a short OTM call and a short OTM put (short strangle) with the same expiration date. |
| **Purpose** | Similar to straddle but with lower premium cost and wider break-even points. Long strangle profits from large moves. Short strangle profits from stable prices. |
| **Formula** | Long Strangle Payoff = max(0, S_T − K_call) + max(0, K_put − S_T) − (Call Premium + Put Premium) |
| **Interpretation** | Long strangles are cheaper than long straddles but require a larger move to profit. Short strangles have lower premium income than short straddles but wider break-even points (higher probability of profit). |
| **Dependencies** | Strike prices, expiration date, implied volatility |
| **Related Concepts** | GLS-076 Straddle, GLS-350 Iron Condor |
| **Used By** | Volatility traders, event traders |
| **Primary Source** | NAT Ch. 8; MAC Ch. 23 |
| **Classification** | Stable |

---

#### GLS-078 — Butterfly Spread

| Field | Value |
|-------|-------|
| **Abbreviation** | Butterfly |
| **Definition** | A limited-risk, limited-reward position constructed from three strikes: buy 1 lower strike, sell 2 middle strikes, buy 1 higher strike (all same type, same expiry). |
| **Purpose** | Profits from the underlying being at the middle strike at expiration. Expresses a view on low volatility and time decay. |
| **Formula** | Long Call Butterfly: Buy 1 K1 call, Sell 2 K2 calls, Buy 1 K3 call (where K1 < K2 < K3 and K2 − K1 = K3 − K2) |
| **Interpretation** | Butterflies have maximum profit at the middle strike and maximum loss equal to the net debit paid. They are vega-negative and theta-positive. They are used when the trader expects the underlying to stay near a specific price. |
| **Dependencies** | Strike prices, expiration date |
| **Related Concepts** | GLS-076 Straddle, GLS-077 Strangle, GLS-350 Iron Condor |
| **Used By** | Range-bound traders, volatility sellers |
| **Primary Source** | NAT Ch. 8; MAC Ch. 10 |
| **Classification** | Stable |

---

#### GLS-079 — Iron Condor

| Field | Value |
|-------|-------|
| **Abbreviation** | Iron Condor |
| **Definition** | A four-leg credit spread consisting of a bear call spread (higher strikes) and a bull put spread (lower strikes), all with the same expiration. |
| **Purpose** | Profits from the underlying staying within a defined range. A defined-risk, non-directional volatility strategy. |
| **Construction** | Sell OTM put (K1), Buy further OTM put (K2), Sell OTM call (K3), Buy further OTM call (K4); where K1 < K2 < K3 < K4 |
| **Interpretation** | Iron condors collect premium from both sides. Maximum profit is the net credit received. Maximum loss is the spread width minus the credit. They are theta-positive and vega-negative. They are popular for range-bound markets. |
| **Dependencies** | Strike prices, expiration date |
| **Related Concepts** | GLS-077 Strangle, GLS-078 Butterfly Spread, GLS-074 Credit Spread |
| **Used By** | Income seekers, range-bound traders |
| **Primary Source** | NAT Ch. 8; MAC Ch. 23 |
| **Classification** | Stable |

---

#### GLS-080 — Collar

| Field | Value |
|-------|-------|
| **Abbreviation** | Collar |
| **Definition** | A position consisting of a long stock position, a long protective put, and a short covered call, typically structured to have zero or low cost. |
| **Purpose** | Protects a long stock position against downside risk while capping upside, often at zero cost. |
| **Construction** | Long Stock + Long Put (K_put) + Short Call (K_call); where K_put < S < K_call |
| **Interpretation** | The collar creates a range within which the position is hedged. Below K_put, the put provides protection. Above K_call, upside is capped. The premium from the short call can offset the cost of the put (zero-cost collar). |
| **Dependencies** | Strike prices, expiration date, stock position |
| **Related Concepts** | GLS-344 Covered Call, GLS-345 Protective Put, GLS-351 Risk Reversal |
| **Used By** | Long-term stock holders, institutional investors |
| **Primary Source** | MAC Ch. 17; NAT Ch. 2 |
| **Classification** | Stable |

---

#### GLS-081 — Box Spread

| Field | Value |
|-------|-------|
| **Abbreviation** | Box |
| **Definition** | A four-leg arbitrage position combining a bull call spread and a bear put spread with the same two strikes and expiration, creating a synthetic risk-free position. |
| **Purpose** | Exploits mispricing between option combinations and their theoretical risk-free value. Used for arbitrage and financing. |
| **Construction** | Buy K1 call + Sell K2 call + Buy K2 put + Sell K1 put (where K1 < K2) |
| **Interpretation** | A box spread should be worth the present value of (K2 − K1) at expiration. Any deviation from this theoretical value represents an arbitrage opportunity. Box spreads are used to create synthetic loans or to exploit pricing inefficiencies. |
| **Dependencies** | Strike prices, expiration date, interest rates |
| **Related Concepts** | GLS-342 Conversion, GLS-343 Reversal, GLS-053 Put-Call Parity |
| **Used By** | Arbitrageurs, institutional traders |
| **Primary Source** | NAT Ch. 11; MAC Ch. 27 |
| **Classification** | Stable |

---

#### GLS-082 — Conversion / Reversal

| Field | Value |
|-------|-------|
| **Abbreviation** | Conversion, Reversal |
| **Definition** | Arbitrage positions that exploit violations of put-call parity. A conversion is short stock + short call + long put. A reversal is long stock + long call + short put. |
| **Purpose** | Captures risk-free profit when put-call parity is violated. |
| **Construction** | Conversion: Short Stock + Short Call + Long Put (same strike, same expiry); Reversal: Long Stock + Long Call + Short Put (same strike, same expiry) |
| **Interpretation** | A conversion should be worth (K − F) discounted. A reversal should be worth (F − K) discounted. Deviations represent arbitrage. In practice, transaction costs and short-selling constraints limit these opportunities. |
| **Dependencies** | Put-call parity, interest rates, dividends, short-selling availability |
| **Related Concepts** | GLS-053 Put-Call Parity, GLS-081 Box Spread, GLS-034 Synthetic Position |
| **Used By** | Arbitrageurs, market makers |
| **Primary Source** | NAT Ch. 11; MAC Ch. 27 |
| **Classification** | Stable |

---

#### GLS-083 — Risk Reversal

| Field | Value |
|-------|-------|
| **Abbreviation** | Risk Reversal |
| **Definition** | A position consisting of a long OTM call and a short OTM put (bullish risk reversal) or a short OTM call and a long OTM put (bearish risk reversal), with the same expiration. |
| **Purpose** | Creates synthetic directional exposure, often at zero or low cost. Used to express a directional view with favorable skew. |
| **Construction** | Bullish: Long OTM Call + Short OTM Put; Bearish: Short OTM Call + Long OTM Put |
| **Interpretation** | A bullish risk reversal has a payoff similar to a long futures position. It can be structured at zero cost if the call and put premiums offset. Risk reversals are sensitive to skew (the put side is typically more expensive). |
| **Dependencies** | Strike prices, expiration date, volatility skew |
| **Related Concepts** | GLS-034 Synthetic Position, GLS-080 Collar, GLS-207 Volatility Skew |
| **Used By** | Directional traders, skew traders |
| **Primary Source** | NAT Ch. 11; MAC Ch. 21 |
| **Classification** | Stable |

---

#### GLS-084 — Covered Call

| Field | Value |
|-------|-------|
| **Abbreviation** | Covered Call, Buy-Write |
| **Definition** | A strategy of buying (or holding) the underlying stock and selling a call option against it. |
| **Purpose** | Generates income (premium) from the stock position while accepting capped upside. Reduces the cost basis of the stock. |
| **Construction** | Long 100 shares + Short 1 Call Option (typically OTM) |
| **Interpretation** | Covered calls outperform pure stock ownership in flat to slightly up markets. They underperform in strongly rising markets (upside capped). They provide partial downside protection (premium received). This is one of the most popular option strategies for income. |
| **Dependencies** | Stock position, call strike selection |
| **Related Concepts** | GLS-068 Covered Option, GLS-080 Collar, GLS-345 Protective Put |
| **Used By** | Income-oriented investors, stock holders |
| **Primary Source** | MAC Ch. 4; NAT Ch. 2 |
| **Classification** | Stable |

---

#### GLS-085 — Protective Put

| Field | Value |
|-------|-------|
| **Abbreviation** | Protective Put, Married Put |
| **Definition** | A strategy of buying (or holding) the underlying stock and buying a put option to insure against downside risk. |
| **Purpose** | Provides downside protection for a stock position while maintaining upside potential. |
| **Construction** | Long 100 shares + Long 1 Put Option (typically ATM or OTM) |
| **Interpretation** | The protective put acts as insurance. The put strike determines the floor below which the position cannot lose value. The cost of the put reduces overall returns. Protective puts are the options equivalent of a stop-loss order but guarantee the floor price. |
| **Dependencies** | Stock position, put strike selection, put premium |
| **Related Concepts** | GLS-080 Collar, GLS-084 Covered Call, GLS-345 Hedging |
| **Used By** | Stock holders, portfolio hedgers |
| **Primary Source** | MAC Ch. 17; NAT Ch. 2 |
| **Classification** | Stable |

---

#### GLS-086 — Synthetic Long Stock

| Field | Value |
|-------|-------|
| **Abbreviation** | Synthetic Long |
| **Definition** | A position created by buying a call and selling a put with the same strike price and expiration date, replicating the payoff of a long stock position. |
| **Purpose** | Creates stock-like exposure with less capital outlay than buying the stock directly. Used for leverage, tax management, or when stock borrowing is difficult. |
| **Formula** | Synthetic Long Stock = Long Call + Short Put (same K, same T) |
| **Interpretation** | The synthetic long stock has the same delta as 100 shares of stock (approximately). It differs from actual stock in that it has time decay (theta) and volatility sensitivity (vega). It requires margin for the short put leg. |
| **Dependencies** | Put-call parity, strike price, expiration |
| **Related Concepts** | GLS-034 Synthetic Position, GLS-053 Put-Call Parity, GLS-083 Risk Reversal |
| **Used By** | Leveraged traders, arbitrageurs |
| **Primary Source** | NAT Ch. 11; MAC Ch. 21 |
| **Classification** | Stable |

---

#### GLS-087 — Synthetic Short Stock

| Field | Value |
|-------|-------|
| **Abbreviation** | Synthetic Short |
| **Definition** | A position created by selling a call and buying a put with the same strike price and expiration date, replicating the payoff of a short stock position. |
| **Purpose** | Creates short stock exposure without the need to borrow shares. Used for hedging, directional bets, and arbitrage. |
| **Formula** | Synthetic Short Stock = Short Call + Long Put (same K, same T) |
| **Interpretation** | The synthetic short stock has the same delta as −100 shares of stock. It differs from actual short stock in that it has time decay and volatility sensitivity. It requires margin for the short call leg. |
| **Dependencies** | Put-call parity, strike price, expiration |
| **Related Concepts** | GLS-034 Synthetic Position, GLS-053 Put-Call Parity, GLS-083 Risk Reversal |
| **Used By** | Directional traders, hedgers, arbitrageurs |
| **Primary Source** | NAT Ch. 11; MAC Ch. 21 |
| **Classification** | Stable |

---

#### GLS-088 — At-Expiry Behavior

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The characteristic behavior of options as expiration approaches, including accelerated time decay, gamma increases, and pin risk. |
| **Purpose** | Understanding at-expiry dynamics is critical for position management, especially for short options and near-expiry strategies. |
| **Interpretation** | As expiry approaches: theta accelerates (especially for ATM options), gamma increases dramatically (ATM options become highly non-linear), vega decreases, and liquidity may shift. Pin risk (the risk of the underlying settling exactly at the strike) is a significant concern for short options. |
| **Dependencies** | Time to expiry, moneyness |
| **Related Concepts** | GLS-155 Theta, GLS-152 Gamma, GLS-286 Pin Risk |
| **Used By** | All option traders, especially near-expiry position managers |
| **Primary Source** | NAT Ch. 6; SOTP Ch. 5 |
| **Classification** | Stable |

---

#### GLS-089 — Pin Risk

| Field | Value |
|-------|-------|
| **Abbreviation** | Pin |
| **Definition** | The risk that the underlying asset settles exactly at the strike price of a short option at expiration, creating uncertainty about whether the option will be assigned. |
| **Purpose** | Identifies a specific risk faced by option sellers near expiration when the underlying is at the strike. |
| **Interpretation** | When the underlying is exactly at the strike at expiry, the option is ATM. The option holder may or may not exercise. The seller does not know until after the exercise deadline whether they have been assigned. This creates overnight gap risk. Pin risk is most significant for American options and physical settlement. |
| **Dependencies** | Expiration mechanics, settlement method |
| **Related Concepts** | GLS-088 At-Expiry Behavior, GLS-016 Assignment, GLS-282 Assignment Risk |
| **Used By** | Option sellers, especially near expiry |
| **Primary Source** | NAT Ch. 9; SOTP Ch. 13 |
| **Secondary Sources** | OCC; NSE Clearing |
| **Classification** | Stable |

---

#### GLS-090 — Early Exercise

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The exercise of an American option before its expiration date. |
| **Purpose** | Allows option holders to capture value (dividends, interest) or avoid losses before expiry. |
| **Interpretation** | Early exercise of American calls is generally suboptimal because the holder loses time value and interest. Exceptions: just before an ex-dividend date when the dividend exceeds the remaining time value. Early exercise of American puts may be optimal when the put is deep ITM and interest rates are high. |
| **Dependencies** | Dividend schedule, interest rates, time value remaining |
| **Related Concepts** | GLS-017 American Option, GLS-015 Exercise, GLS-016 Assignment |
| **Used By** | American option holders |
| **Primary Source** | NAT Ch. 12; MAC Ch. 1 |
| **Secondary Sources** | Hull Ch. 9; OCC |
| **Classification** | Stable |

---

#### GLS-091 — Option Moneyness Classification

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | A refined classification of option moneyness based on the ratio of strike price to underlying price, used for volatility surface analysis and strategy selection. |
| **Categories** | Deep ITM (S >> K for calls, S << K for puts), ITM, ATM, OTM, Deep OTM |
| **Purpose** | Provides a standardized framework for analyzing option behavior across different moneyness levels. |
| **Interpretation** | Deep ITM options behave like the underlying (delta ≈ ±1). Deep OTM options are cheap but have low probability of expiring ITM. ATM options have maximum uncertainty (highest gamma, vega, theta). |
| **Dependencies** | Spot price, strike price |
| **Related Concepts** | GLS-006 ITM, GLS-007 ATM, GLS-008 OTM, GLS-010 Moneyness |
| **Used By** | Greeks analysis, volatility surface modeling, strategy selection |
| **Primary Source** | NAT Ch. 1; SOTP Ch. 2 |
| **Classification** | Stable |

---

#### GLS-092 — Option Pricing Bounds

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The upper and lower price limits for an option derived from no-arbitrage principles, independent of any pricing model. |
| **Purpose** | Provides model-free constraints on option prices. Any price outside these bounds represents an arbitrage opportunity. |
| **Formula** | Call: max(0, S − Ke^(−rT)) ≤ C ≤ S; Put: max(0, Ke^(−rT) − S) ≤ P ≤ Ke^(−rT) |
| **Interpretation** | The lower bound for a call is its intrinsic value discounted. The upper bound is the stock price. The lower bound for a put is its intrinsic value discounted. The upper bound is the present value of the strike. These bounds are model-independent. |
| **Dependencies** | Spot price, strike price, interest rates, time to expiry |
| **Related Concepts** | GLS-053 Put-Call Parity, GLS-058 No-Arbitrage Principle |
| **Used By** | Arbitrage detection, pricing model validation |
| **Primary Source** | SOTP Ch. 3; NAT Ch. 3 |
| **Secondary Sources** | Hull Ch. 9 |
| **Classification** | Stable |

---

#### GLS-093 — American Option Premium

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The additional value of an American option over an otherwise identical European option, arising from the right to exercise early. |
| **Purpose** | Quantifies the value of early exercise flexibility. |
| **Interpretation** | The American premium is always non-negative. It is largest for deep ITM puts and for calls just before ex-dividend dates. The American premium increases with volatility, time to expiry, and interest rates (for puts). |
| **Dependencies** | Dividend schedule, interest rates, volatility, time to expiry |
| **Related Concepts** | GLS-017 American Option, GLS-018 European Option, GLS-090 Early Exercise |
| **Used By** | American option pricing, early exercise analysis |
| **Primary Source** | NAT Ch. 12; SOTP Ch. 3 |
| **Secondary Sources** | Hull Ch. 9 |
| **Classification** | Stable |

---

#### GLS-094 — Implied Volatility Smile

| Field | Value |
|-------|-------|
| **Abbreviation** | Smile |
| **Definition** | The pattern where implied volatility is higher for deep ITM and deep OTM options compared to ATM options, creating a U-shaped curve when plotted against strike price. |
| **Purpose** | Describes the empirical observation that the BSM model's constant volatility assumption is violated in real markets. |
| **Interpretation** | The smile was most pronounced in equity markets before 1987. After the 1987 crash, the smile evolved into a skew (smirk) in equity indices. The smile persists in currency and commodity markets. The smile reflects the market's pricing of fat tails and jump risk. |
| **Dependencies** | Market conditions, asset class, time period |
| **Related Concepts** | GLS-207 Volatility Skew, GLS-206 Volatility Surface, GLS-201 Implied Volatility |
| **Used By** | Volatility trading, option pricing, risk management |
| **Primary Source** | NAT Ch. 14; SOTP Ch. 8; SVT Ch. 5 |
| **Secondary Sources** | Hull Ch. 16 |
| **Classification** | Stable |

---

#### GLS-095 — Volatility Risk Premium

| Field | Value |
|-------|-------|
| **Abbreviation** | VRP |
| **Definition** | The tendency for implied volatility to exceed subsequently realized volatility on average, representing the compensation investors demand for bearing volatility risk. |
| **Purpose** | The VRP is the structural edge in short volatility strategies. It represents the cost of hedging tail risk. |
| **Formula** | VRP = IV − RV (average over time) |
| **Units** | Percentage points (volatility) |
| **Interpretation** | The VRP is positive on average across most markets. It is larger for index options than for individual stock options. The VRP increases during periods of high uncertainty and contracts during calm periods. Short volatility strategies capture the VRP but face tail risk. |
| **Dependencies** | Market conditions, investor risk aversion, hedging demand |
| **Related Concepts** | GLS-201 Implied Volatility, GLS-202 Realized Volatility, GLS-208 Variance Premium |
| **Used By** | Volatility traders, risk managers |
| **Primary Source** | SPO Ch. 4; SVT Ch. 11 |
| **Secondary Sources** | Hull Ch. 16 |
| **Classification** | Stable |

---

#### GLS-096 — Option Leverage

| Field | Value |
|-------|-------|
| **Abbreviation** | Leverage |
| **Definition** | The magnification of percentage returns on an option position compared to the percentage return on the underlying asset. |
| **Purpose** | Options provide leveraged exposure to the underlying, allowing traders to control a larger position with less capital. |
| **Formula** | Leverage = (Option % Return) / (Underlying % Return) = Delta × (S / Option Price) |
| **Units** | Ratio (dimensionless) |
| **Interpretation** | OTM options have the highest leverage (lowest premium, highest percentage sensitivity). However, they also have the lowest probability of profit. Leverage magnifies both gains and losses. |
| **Dependencies** | Delta, option price, underlying price |
| **Related Concepts** | GLS-151 Delta, GLS-012 Option Premium |
| **Used By** | Speculators, position sizing |
| **Primary Source** | NAT Ch. 1; MAC Ch. 1 |
| **Classification** | Stable |

---

#### GLS-097 — Option Elasticity

| Field | Value |
|-------|-------|
| **Abbreviation** | Omega, Λ |
| **Definition** | The percentage change in option price for a 1% change in the underlying price. Also known as leverage or elasticity. |
| **Purpose** | Measures the leveraged sensitivity of an option to underlying price movements. |
| **Formula** | Ω = (∂C/C) / (∂S/S) = Δ × (S / C) |
| **Units** | Ratio (dimensionless) |
| **Interpretation** | Omega is always greater than 1 for long calls and puts (in absolute value). OTM options have the highest omega. ATM options have omega ≈ 2–5. Deep ITM options have omega approaching 1. |
| **Dependencies** | Delta, option price, underlying price |
| **Related Concepts** | GLS-151 Delta, GLS-096 Option Leverage |
| **Used By** | Risk assessment, position sizing |
| **Primary Source** | SOTP Ch. 5; NAT Ch. 6 |
| **Classification** | Stable |

---

#### GLS-098 — Option Implied Distribution

| Field | Value |
|-------|-------|
| **Abbreviation** | Risk-Neutral Distribution |
| **Definition** | The probability distribution of future underlying prices implied by option prices across all strikes, extracted using the Breeden-Litzenberger formula. |
| **Purpose** | Reveals the market's risk-neutral expectations about future price movements, including skewness and kurtosis. |
| **Formula** | f(S_T) = e^(rT) × (∂²C/∂K²) (Breeden-Litzenberger) |
| **Interpretation** | The implied distribution typically exhibits negative skewness (for equity indices) and excess kurtosis (fat tails) compared to the lognormal distribution assumed by BSM. Changes in the implied distribution signal shifts in market sentiment and risk pricing. |
| **Dependencies** | Option prices across strikes, interest rates, time to expiry |
| **Related Concepts** | GLS-201 Implied Volatility, GLS-207 Volatility Skew, GLS-631 Probability Distribution |
| **Used By** | Quantitative analysis, risk management, volatility trading |
| **Primary Source** | SVT Ch. 5; SOTP Ch. 8 |
| **Secondary Sources** | Hull Ch. 16 |
| **Classification** | Stable |

---

#### GLS-099 — Option Sensitivity Analysis

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The systematic evaluation of how an option's price changes in response to changes in market conditions, primarily through the Greeks. |
| **Purpose** | Enables traders to understand, measure, and manage the risk exposures of option positions. |
| **Interpretation** | Sensitivity analysis decomposes option price changes into: directional (delta), convexity (gamma), volatility (vega), time decay (theta), and interest rate (rho) components. This decomposition is essential for risk management and position analysis. |
| **Dependencies** | Pricing model, market conditions |
| **Related Concepts** | GLS-151 Delta, GLS-152 Gamma, GLS-153 Vega, GLS-155 Theta, GLS-156 Rho |
| **Used By** | All option traders, risk managers |
| **Primary Source** | NAT Ch. 6, 17; SOTP Ch. 5 |
| **Classification** | Stable |

---

#### GLS-100 — Option Payoff Diagram

| Field | Value |
|-------|-------|
| **Abbreviation** | Payoff Diagram, P&L Graph |
| **Definition** | A graphical representation of an option position's profit or loss at expiration as a function of the underlying price. |
| **Purpose** | Provides an intuitive visualization of the risk/reward profile of any option strategy. |
| **Interpretation** | Payoff diagrams show: maximum profit, maximum loss, break-even points, and the range of profitability. They are the primary tool for understanding strategy behavior at expiration. They do not show pre-expiration behavior (Greeks effects). |
| **Dependencies** | Strike prices, option type, premiums |
| **Related Concepts** | GLS-012 Option Premium, GLS-051 Call Option, GLS-052 Put Option |
| **Used By** | All option traders, strategy education |
| **Primary Source** | NAT Ch. 2; MAC Ch. 1 |
| **Classification** | Stable |

---

### GREEKS

---

#### GLS-151 — Delta

| Field | Value |
|-------|-------|
| **Abbreviation** | Δ |
| **Definition** | The first derivative of option value with respect to the underlying asset price. Measures the rate of change of option price for a one-unit change in the underlying. |
| **Purpose** | Primary measure of directional exposure. Used as a hedge ratio (how many shares to buy/sell to delta-hedge). |
| **Formula** | Δ_call = N(d₁); Δ_put = N(d₁) − 1 (from BSM); Δ_call − Δ_put = 1 (put-call parity relationship) |
| **Units** | Change in option price per 1-unit change in underlying (range: 0 to +1 for calls, 0 to −1 for puts) |
| **Interpretation** | ATM calls: Δ ≈ 0.50. ATM puts: Δ ≈ −0.50. Deep ITM calls: Δ → 1. Deep OTM calls: Δ → 0. Delta changes with underlying price (gamma), volatility (vanna), and time (charm). |
| **Common Misconceptions** | Delta is NOT the probability of expiring ITM (though numerically similar for ATM options). Delta is a local sensitivity measure, valid only for small price changes. |
| **Dependencies** | S, K, T, σ, r, dividends |
| **Related Concepts** | GLS-152 Gamma, GLS-157 Vanna, GLS-158 Charm, GLS-151 Position Delta |
| **Used By** | All option traders, hedgers, risk managers |
| **Primary Source** | NAT Ch. 6; SOTP Ch. 5; SVT Ch. 1 |
| **Secondary Sources** | Hull Ch. 17; CFA Institute |
| **Knowledge Graph Node** | Core Concepts: Greeks |
| **Retrieval Synonyms** | delta, hedge ratio, directional sensitivity |
| **Classification** | Stable |

---

#### GLS-152 — Gamma

| Field | Value |
|-------|-------|
| **Abbreviation** | Γ |
| **Definition** | The second derivative of option value with respect to the underlying asset price. Measures the rate of change of delta for a one-unit change in the underlying. |
| **Purpose** | Measures the convexity or non-linearity of option price. Determines how often a delta hedge needs to be rebalanced. |
| **Formula** | Γ = N'(d₁) / (Sσ√T) (from BSM); where N'(x) = e^(−x²/2) / √(2π) |
| **Units** | Change in delta per 1-unit change in underlying |
| **Interpretation** | Gamma is highest for ATM options and decreases as options move ITM or OTM. Gamma increases as expiry approaches (ATM gamma → infinity). Long options have positive gamma; short options have negative gamma. Gamma determines the profit from delta-hedging (gamma scalping). |
| **Common Misconceptions** | Gamma is NOT constant — it changes with the underlying price, volatility, and time. High gamma is not always good — it depends on position direction. |
| **Dependencies** | S, K, T, σ |
| **Related Concepts** | GLS-151 Delta, GLS-153 Vega, GLS-159 Speed, GLS-160 Zomma |
| **Used By** | Delta hedgers, gamma scalpers, risk managers |
| **Primary Source** | NAT Ch. 6; SOTP Ch. 5; SVT Ch. 1, 6 |
| **Secondary Sources** | Hull Ch. 17 |
| **Classification** | Stable |

---

#### GLS-153 — Vega

| Field | Value |
|-------|-------|
| **Abbreviation** | ν (nu), Vega |
| **Definition** | The first derivative of option value with respect to implied volatility. Measures the sensitivity of option price to a 1% change in implied volatility. |
| **Purpose** | Measures volatility exposure. Used to size volatility trades and manage volatility risk. |
| **Formula** | ν = S√T × N'(d₁) (from BSM, for non-dividend options); ν = S√T × e^(−qT) × N'(d₁) (with dividends) |
| **Units** | Change in option price per 1 percentage point change in implied volatility |
| **Interpretation** | Vega is highest for ATM options and increases with time to expiry. Long options have positive vega; short options have negative vega. Vega is not a Greek in the strict sense (volatility is not a market variable) but is universally treated as one. |
| **Common Misconceptions** | Vega is NOT constant — it changes with volatility itself (vomma). Vega is highest for ATM, not ITM or OTM options. |
| **Dependencies** | S, K, T, σ |
| **Related Concepts** | GLS-152 Gamma, GLS-161 Vomma, GLS-162 Ultima, GLS-201 Implied Volatility |
| **Used By** | Volatility traders, risk managers |
| **Primary Source** | NAT Ch. 6; SOTP Ch. 5; SVT Ch. 1 |
| **Secondary Sources** | Hull Ch. 17 |
| **Classification** | Stable |

---

#### GLS-154 — Vega-Gamma Relationship

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The mathematical relationship linking vega and gamma in the BSM model: vega = σTS²Γ. |
| **Purpose** | Shows that vega and gamma are not independent — they are linked through volatility, time, and the square of the underlying price. |
| **Formula** | ν = σ × T × S² × Γ |
| **Units** | Dimensional consistency check |
| **Interpretation** | This relationship implies that for a delta-hedged position, the vega exposure is proportional to the gamma exposure. A position that is long gamma is also long vega (and vice versa). This is why short volatility strategies are both short gamma and short vega. |
| **Dependencies** | S, T, σ, Γ |
| **Related Concepts** | GLS-152 Gamma, GLS-153 Vega, GLS-154 Delta-Hedged P&L |
| **Used By** | Volatility traders, quantitative analysis |
| **Primary Source** | SVT Ch. 1; SOTP Ch. 5 |
| **Classification** | Stable |

---

#### GLS-155 — Theta

| Field | Value |
|-------|-------|
| **Abbreviation** | Θ, θ |
| **Definition** | The first derivative of option value with respect to time. Measures the rate of time decay of an option's price as expiration approaches. |
| **Purpose** | Quantifies the cost of holding an option position over time. Theta-positive strategies profit from time decay; theta-negative strategies lose from it. |
| **Formula** | θ = −(SσN'(d₁)) / (2√T) − rKe^(−rT)N(d₂) (for BSM call); θ = −(SσN'(d₁)) / (2√T) + rKe^(−rT)N(−d₂) (for BSM put) |
| **Units** | Change in option price per unit of time (typically per day) |
| **Interpretation** | Theta is typically negative for long options (time decay is a cost) and positive for short options. ATM options have the highest absolute theta. Theta accelerates as expiry approaches (non-linear decay). Theta and gamma are linked in a delta-hedged portfolio. |
| **Common Misconceptions** | Theta is NOT linear — it accelerates near expiry. Deep OTM options have near-zero theta. |
| **Dependencies** | S, K, T, σ, r |
| **Related Concepts** | GLS-152 Gamma, GLS-011 Time Value, GLS-088 At-Expiry Behavior |
| **Used By** | All option traders, especially premium sellers |
| **Primary Source** | NAT Ch. 6; SOTP Ch. 5 |
| **Secondary Sources** | Hull Ch. 17 |
| **Classification** | Stable |

---

#### GLS-156 — Rho

| Field | Value |
|-------|-------|
| **Abbreviation** | ρ, Rho |
| **Definition** | The first derivative of option value with respect to the risk-free interest rate. Measures the sensitivity of option price to changes in interest rates. |
| **Purpose** | Measures interest rate exposure. Most relevant for long-dated options and interest rate derivatives. |
| **Formula** | ρ_call = KTe^(−rT)N(d₂); ρ_put = −KTe^(−rT)N(−d₂) |
| **Units** | Change in option price per 1% change in interest rate |
| **Interpretation** | Rho is positive for calls (higher rates increase call prices) and negative for puts (higher rates decrease put prices). Rho is small for short-dated options and becomes significant for LEAPS. Rho is the least important Greek for most equity/index option traders. |
| **Dependencies** | K, T, r, moneyness |
| **Related Concepts** | GLS-056 Risk-Free Rate, GLS-031 LEAPS |
| **Used By** | Long-dated option traders, fixed-income options traders |
| **Primary Source** | NAT Ch. 6; SOTP Ch. 5 |
| **Secondary Sources** | Hull Ch. 17 |
| **Classification** | Stable |

---

#### GLS-157 — Vanna

| Field | Value |
|-------|-------|
| **Abbreviation** | Vanna |
| **Definition** | A second-order cross-Greek measuring the sensitivity of delta to changes in implied volatility, or equivalently, the sensitivity of vega to changes in the underlying price. |
| **Purpose** | Captures the interaction between directional and volatility exposure. Important for managing skew risk and dynamic hedging. |
| **Formula** | Vanna = ∂Δ/∂σ = ∂ν/∂S = −e^(−qT) × N'(d₁) × d₂ / σ |
| **Units** | Change in delta per 1% change in volatility (or change in vega per 1-unit change in underlying) |
| **Interpretation** | Vanna is positive for OTM calls and ITM puts. Vanna is negative for ITM calls and OTM puts. Vanna is zero for ATM options. Vanna is important for understanding how delta changes when volatility changes (e.g., during market crashes when both price and volatility move). |
| **Dependencies** | S, K, T, σ, r, q |
| **Related Concepts** | GLS-151 Delta, GLS-153 Vega, GLS-158 Charm, GLS-207 Volatility Skew |
| **Used By** | Advanced option traders, volatility surface traders |
| **Primary Source** | SOTP Ch. 5; SVT Ch. 1 |
| **Secondary Sources** | Hull Ch. 17 |
| **Classification** | Stable |

---

#### GLS-158 — Charm

| Field | Value |
|-------|-------|
| **Abbreviation** | Charm |
| **Definition** | A second-order Greek measuring the sensitivity of delta to changes in time (time decay of delta). Also known as delta decay. |
| **Purpose** | Captures how directional exposure changes as time passes. Important for managing positions over time. |
| **Formula** | Charm = ∂Δ/∂T = −e^(−qT) × N'(d₁) × [2(r − q)T − d₂σ√T] / (2Tσ√T) |
| **Units** | Change in delta per unit of time |
| **Interpretation** | Charm is positive for OTM calls and ITM puts (delta increases toward 0 as time passes). Charm is negative for ITM calls and OTM puts (delta decreases toward 0). ATM options have near-zero charm. |
| **Dependencies** | S, K, T, σ, r, q |
| **Related Concepts** | GLS-151 Delta, GLS-155 Theta, GLS-157 Vanna |
| **Used By** | Advanced option traders, position managers |
| **Primary Source** | SOTP Ch. 5; SVT Ch. 1 |
| **Classification** | Stable |

---

#### GLS-159 — Speed

| Field | Value |
|-------|-------|
| **Abbreviation** | Speed |
| **Definition** | A third-order Greek measuring the sensitivity of gamma to changes in the underlying price (third derivative of option value with respect to underlying price). |
| **Purpose** | Captures the rate of change of gamma. Important for understanding how convexity changes with the underlying price. |
| **Formula** | Speed = ∂Γ/∂S = −e^(−qT) × N'(d₁) / (S²σ√T) × [d₁/(σ√T) + 1] |
| **Units** | Change in gamma per 1-unit change in underlying |
| **Interpretation** | Speed is positive for OTM calls and ITM puts. Speed is negative for ITM calls and OTM puts. Speed is zero for ATM options. Speed is most significant near expiry when gamma changes rapidly. |
| **Dependencies** | S, K, T, σ, r, q |
| **Related Concepts** | GLS-152 Gamma, GLS-160 Zomma |
| **Used By** | Advanced option traders, gamma scalpers |
| **Primary Source** | SOTP Ch. 5; SVT Ch. 1 |
| **Classification** | Stable |

---

#### GLS-160 — Zomma

| Field | Value |
|-------|-------|
| **Abbreviation** | Zomma |
| **Definition** | A third-order Greek measuring the sensitivity of gamma to changes in implied volatility. |
| **Purpose** | Captures how convexity changes with volatility. Important for managing gamma in changing volatility environments. |
| **Formula** | Zomma = ∂Γ/∂σ = e^(−qT) × N'(d₁) × [d₁d₂ − 1] / (Sσ²√T) |
| **Units** | Change in gamma per 1% change in volatility |
| **Interpretation** | Zomma is positive for ATM options. It is negative for deep ITM and deep OTM options. Zomma is important when volatility changes significantly, as it affects the gamma exposure of the position. |
| **Dependencies** | S, K, T, σ, r, q |
| **Related Concepts** | GLS-152 Gamma, GLS-153 Vega, GLS-159 Speed |
| **Used By** | Advanced option traders, volatility traders |
| **Primary Source** | SOTP Ch. 5; SVT Ch. 1 |
| **Classification** | Stable |

---

#### GLS-161 — Vomma

| Field | Value |
|-------|-------|
| **Abbreviation** | Vomma, Volga |
| **Definition** | A second-order Greek measuring the sensitivity of vega to changes in implied volatility (second derivative of option value with respect to volatility). |
| **Purpose** | Captures the convexity of option price with respect to volatility. Important for sizing volatility positions. |
| **Formula** | Vomma = ∂ν/∂σ = S√T × e^(−qT) × N'(d₁) × d₁d₂ / σ |
| **Units** | Change in vega per 1% change in volatility |
| **Interpretation** | Vomma is positive for ATM options (vega increases as volatility increases). Vomma is negative for deep ITM and deep OTM options. ATM options have the highest vomma. Vomma is important for understanding how vega exposure changes in different volatility regimes. |
| **Dependencies** | S, K, T, σ, r, q |
| **Related Concepts** | GLS-153 Vega, GLS-162 Ultima |
| **Used By** | Advanced option traders, volatility traders |
| **Primary Source** | SOTP Ch. 5; SVT Ch. 1 |
| **Classification** | Stable |

---

#### GLS-162 — Ultima

| Field | Value |
|-------|-------|
| **Abbreviation** | Ultima |
| **Definition** | A third-order Greek measuring the sensitivity of vomma to changes in implied volatility (third derivative of option value with respect to volatility). |
| **Purpose** | Captures the rate of change of volatility convexity. Important for very sophisticated volatility position management. |
| **Formula** | Ultima = ∂Vomma/∂σ |
| **Units** | Change in vomma per 1% change in volatility |
| **Interpretation** | Ultima is most significant for ATM options. It is positive for short-dated ATM options and negative for long-dated ATM options. Ultima is a third-order effect and is typically ignored by most traders. |
| **Dependencies** | S, K, T, σ, r, q |
| **Related Concepts** | GLS-153 Vega, GLS-161 Vomma |
| **Used By** | Quantitative analysts, advanced volatility traders |
| **Primary Source** | SOTP Ch. 5; SVT Ch. 1 |
| **Classification** | Stable |

---

#### GLS-163 — Position Delta

| Field | Value |
|-------|-------|
| **Abbreviation** | Pos Delta |
| **Definition** | The aggregate delta exposure of a multi-leg option position, calculated as the sum of the deltas of all individual legs multiplied by their contract counts. |
| **Purpose** | Measures the total directional exposure of a position. Used for hedging and risk assessment. |
| **Formula** | Position Delta = Σ (Contract Delta × Number of Contracts × Contract Multiplier) |
| **Units** | Shares or units of underlying exposure |
| **Interpretation** | A position delta of +100 means the position behaves like 100 shares of the underlying (for small moves). Delta-neutral positions have position delta ≈ 0. Position delta changes as the underlying moves (gamma effect). |
| **Dependencies** | Individual leg deltas, contract counts |
| **Related Concepts** | GLS-151 Delta, GLS-152 Gamma, GLS-164 Position Gamma |
| **Used By** | All option traders, risk managers |
| **Primary Source** | NAT Ch. 17; SOTP Ch. 5 |
| **Classification** | Stable |

---

#### GLS-164 — Position Gamma

| Field | Value |
|-------|-------|
| **Abbreviation** | Pos Gamma |
| **Definition** | The aggregate gamma exposure of a multi-leg option position, calculated as the sum of the gammas of all individual legs multiplied by their contract counts. |
| **Purpose** | Measures the total convexity exposure of a position. Determines how the position's delta changes as the underlying moves. |
| **Formula** | Position Gamma = Σ (Contract Gamma × Number of Contracts × Contract Multiplier) |
| **Units** | Change in position delta per 1-unit change in underlying |
| **Interpretation** | Positive position gamma means the position becomes more bullish as the underlying rises and more bearish as it falls (good for trending markets). Negative position gamma means the opposite (good for range-bound markets). |
| **Dependencies** | Individual leg gammas, contract counts |
| **Related Concepts** | GLS-152 Gamma, GLS-163 Position Delta, GLS-165 Position Vega |
| **Used By** | All option traders, risk managers |
| **Primary Source** | NAT Ch. 17; SOTP Ch. 5 |
| **Classification** | Stable |

---

#### GLS-165 — Position Vega

| Field | Value |
|-------|-------|
| **Abbreviation** | Pos Vega |
| **Definition** | The aggregate vega exposure of a multi-leg option position, calculated as the sum of the vegas of all individual legs multiplied by their contract counts. |
| **Purpose** | Measures the total volatility exposure of a position. |
| **Formula** | Position Vega = Σ (Contract Vega × Number of Contracts × Contract Multiplier) |
| **Units** | Change in position value per 1% change in implied volatility |
| **Interpretation** | Positive position vega means the position profits from rising implied volatility. Negative position vega means the position profits from falling implied volatility. Vega exposure must be managed relative to the volatility surface (different expiries and strikes have different vegas). |
| **Dependencies** | Individual leg vegas, contract counts |
| **Related Concepts** | GLS-153 Vega, GLS-164 Position Gamma, GLS-154 Vega-Gamma Relationship |
| **Used By** | All option traders, volatility traders |
| **Primary Source** | NAT Ch. 17; SOTP Ch. 5 |
| **Classification** | Stable |

---

#### GLS-166 — Position Theta

| Field | Value |
|-------|-------|
| **Abbreviation** | Pos Theta |
| **Definition** | The aggregate theta exposure of a multi-leg option position, calculated as the sum of the thetas of all individual legs multiplied by their contract counts. |
| **Purpose** | Measures the total time decay exposure of a position. |
| **Formula** | Position Theta = Σ (Contract Theta × Number of Contracts × Contract Multiplier) |
| **Units** | Change in position value per day |
| **Interpretation** | Positive position theta means the position profits from the passage of time (short options, credit spreads). Negative position theta means the position loses from the passage of time (long options, debit spreads). Theta is typically reported as daily decay. |
| **Dependencies** | Individual leg thetas, contract counts |
| **Related Concepts** | GLS-155 Theta, GLS-163 Position Delta, GLS-164 Position Gamma |
| **Used By** | All option traders, premium sellers |
| **Primary Source** | NAT Ch. 17; SOTP Ch. 5 |
| **Classification** | Stable |

---

#### GLS-167 — Delta-Hedged P&L

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The profit or loss of a delta-hedged option position, decomposed into gamma, theta, and financing components. |
| **Purpose** | Provides the analytical framework for understanding the sources of P&L in a hedged option position. |
| **Formula** | δΠ = ½ΓS²[(ΔS/S)² − σ²Δt] + θΔt + r(C − ΔS)Δt (approximate decomposition) |
| **Units** | Currency units |
| **Interpretation** | The gamma component profits from large moves (realized volatility > implied). The theta component is the cost of time decay. The financing component reflects the cost of carry. In a delta-hedged position, the P&L is driven by the difference between realized and implied volatility. |
| **Dependencies** | Γ, S, σ_realized, σ_implied, θ, r |
| **Related Concepts** | GLS-152 Gamma, GLS-155 Theta, GLS-154 Vega-Gamma Relationship, GLS-201 Implied Volatility |
| **Used By** | Volatility traders, quantitative analysts |
| **Primary Source** | SVT Ch. 6, 7; SOTP Ch. 9 |
| **Classification** | Stable |

---

#### GLS-168 — Greeks-Based Risk Limits

| Field | Value |
|-------|-------|
| **Abbreviation** | Greek Limits |
| **Definition** | Risk limits expressed in terms of Greek exposures (e.g., maximum position delta, gamma, vega, theta). |
| **Purpose** | Provides a quantitative framework for controlling option position risk. |
| **Interpretation** | Common limits: maximum net delta (directional exposure), maximum gamma (convexity risk), maximum vega (volatility risk), minimum theta (time decay cost). Limits are typically set per strategy, per underlying, and in aggregate. |
| **Dependencies** | Account size, risk tolerance, strategy type |
| **Related Concepts** | GLS-163 Position Delta, GLS-164 Position Gamma, GLS-165 Position Vega, GLS-166 Position Theta |
| **Used By** | Risk managers, institutional traders |
| **Primary Source** | NAT Ch. 17; SOTP Ch. 13 |
| **Classification** | Stable |

---

### VOLATILITY

---

#### GLS-201 — Implied Volatility

| Field | Value |
|-------|-------|
| **Abbreviation** | IV, σ_imp, σ_IV |
| **Definition** | The volatility input that makes an option pricing model's theoretical value equal the market price. Represents the market's consensus forecast of future volatility over the option's remaining life. |
| **Purpose** | Central input for option valuation. Reflects market pricing of risk. Enables volatility arbitrage by comparing to realized volatility. |
| **Formula** | IV is the solution σ to: C_market = C_BSM(S, K, T, σ, r, q) (solved numerically via root-finding) |
| **Units** | Percentage points (annualized) |
| **Interpretation** | IV varies across strikes (skew/smile) and maturities (term structure). IV tends to exceed realized volatility on average (variance premium). IV changes with supply/demand for options. High IV indicates elevated uncertainty; low IV indicates complacency. |
| **Common Misconceptions** | IV is NOT the same as historical volatility. IV is NOT directly observable — it must be inferred from market prices. IV is NOT constant — it changes dynamically. |
| **Dependencies** | Option market prices, pricing model, S, K, T, r, q |
| **Related Concepts** | GLS-202 Realized Volatility, GLS-206 Volatility Surface, GLS-207 Volatility Skew, GLS-208 Variance Premium |
| **Used By** | All options traders, volatility traders, risk managers |
| **Primary Source** | NAT Ch. 4, 14; SOTP Ch. 8; SVT Ch. 5; SPO Ch. 4 |
| **Secondary Sources** | Hull Ch. 16; CBOE |
| **Knowledge Graph Node** | Core Concepts: Implied Volatility |
| **Retrieval Synonyms** | implied vol, IV, implied, market volatility |
| **Classification** | Stable |

---

#### GLS-202 — Realized Volatility

| Field | Value |
|-------|-------|
| **Abbreviation** | RV, σ_real, HV |
| **Definition** | The actual volatility of an asset's returns observed over a historical period. Also called historical volatility. |
| **Purpose** | Measures actual price variation. Used to compare against implied volatility to assess option richness/cheapness. |
| **Formula** | σ_RV = √(252/N × Σ(ln(S_i/S_{i−1}) − μ)²) (annualized standard deviation of log returns) |
| **Units** | Percentage points (annualized) |
| **Interpretation** | RV is backward-looking. The choice of estimation window (e.g., 10-day, 20-day, 252-day) significantly affects the RV value. RV is used as a benchmark to evaluate whether options are expensive or cheap relative to actual price variation. |
| **Dependencies** | Historical price data, estimation window, sampling frequency |
| **Related Concepts** | GLS-201 Implied Volatility, GLS-203 Volatility Clustering, GLS-204 Mean Reversion |
| **Used By** | Volatility traders, risk managers, quantitative analysts |
| **Primary Source** | NAT Ch. 4; SOTP Ch. 7; SVT Ch. 2 |
| **Secondary Sources** | Hull Ch. 16 |
| **Classification** | Stable |

---

#### GLS-203 — Volatility Clustering

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The empirical observation that large changes in asset prices tend to be followed by large changes, and small changes tend to be followed by small changes. Volatility is positively autocorrelated over short horizons. |
| **Purpose** | Explains why volatility is predictable to some degree and why GARCH-type models are effective for volatility forecasting. |
| **Interpretation** | Volatility clustering means that high-volatility periods persist (crises take time to resolve) and low-volatility periods persist (calm markets can remain calm). This property is captured by GARCH and EWMA models. Volatility clustering violates the BSM assumption of constant volatility. |
| **Dependencies** | Market microstructure, information flow, investor behavior |
| **Related Concepts** | GLS-204 Mean Reversion, GLS-205 Leverage Effect, GLS-209 GARCH |
| **Used By** | Volatility forecasting, risk management, option pricing |
| **Primary Source** | SVT Ch. 3; SOTP Ch. 7 |
| **Secondary Sources** | Hull Ch. 16 |
| **Classification** | Stable |

---

#### GLS-204 — Mean Reversion (Volatility)

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The tendency of volatility to return to a long-run average level over time. While volatility clusters in the short run, it mean-reverts in the long run. |
| **Purpose** | Provides the basis for volatility forecasting models and the expectation that extreme volatility levels are temporary. |
| **Interpretation** | Volatility mean reversion implies that periods of very high IV are likely to be followed by declining IV, and periods of very low IV are likely to be followed by rising IV. The speed of mean reversion varies by market and regime. Mean reversion is the foundation of short volatility strategies (selling when IV is high relative to historical norms). |
| **Dependencies** | Market regime, time horizon |
| **Related Concepts** | GLS-203 Volatility Clustering, GLS-201 Implied Volatility, GLS-202 Realized Volatility |
| **Used By** | Volatility forecasting, mean-reversion strategies |
| **Primary Source** | SVT Ch. 3; SOTP Ch. 7 |
| **Classification** | Stable |

---

#### GLS-205 — Leverage Effect

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The empirical observation that asset volatility tends to increase when prices fall and decrease when prices rise. Named for the effect of financial leverage on equity volatility. |
| **Purpose** | Explains the negative correlation between price returns and volatility changes. The basis for the volatility skew in equity markets. |
| **Interpretation** | When stock prices fall, the debt-to-equity ratio increases (financial leverage), making equity returns more volatile. This creates a negative correlation between returns and volatility. The leverage effect is the primary explanation for the volatility skew (OTM puts have higher IV than OTM calls). |
| **Dependencies** | Capital structure, market conditions |
| **Related Concepts** | GLS-207 Volatility Skew, GLS-201 Implied Volatility, GLS-203 Volatility Clustering |
| **Used By** | Volatility trading, skew trading, risk management |
| **Primary Source** | SVT Ch. 3; SOTP Ch. 7 |
| **Secondary Sources** | Hull Ch. 16 |
| **Classification** | Stable |

---

#### GLS-206 — Volatility Surface

| Field | Value |
|-------|-------|
| **Abbreviation** | Surface |
| **Definition** | A three-dimensional representation of implied volatility across strike prices (moneyness) and expiration dates (time to expiry). |
| **Purpose** | Provides a complete picture of how the market prices volatility across all available options. Used for relative value trading, risk management, and model calibration. |
| **Interpretation** | The volatility surface has two dimensions: the skew (IV across strikes for a given expiry) and the term structure (IV across expiries for a given strike). The surface is dynamic and changes with market conditions. Surface dynamics are often analyzed using PCA. |
| **Dependencies** | Option prices, market conditions, time |
| **Related Concepts** | GLS-207 Volatility Skew, GLS-210 Term Structure, GLS-201 Implied Volatility |
| **Used By** | Volatility traders, quantitative analysts, risk managers |
| **Primary Source** | SVT Ch. 5; SOTP Ch. 8; NAT Ch. 14 |
| **Secondary Sources** | Hull Ch. 16 |
| **Classification** | Stable |

---

#### GLS-207 — Volatility Skew

| Field | Value |
|-------|-------|
| **Abbreviation** | Skew |
| **Definition** | The pattern of implied volatility across strike prices for a given expiration date. In equity markets, OTM puts have higher IV than OTM calls (negative skew). |
| **Purpose** | Reflects the market's pricing of tail risk and the asymmetric demand for downside protection. |
| **Interpretation** | Negative skew (equity indices): OTM puts are expensive relative to OTM calls, reflecting demand for crash protection. Positive skew (some commodities): OTM calls are expensive. The slope of the skew measures the cost of tail risk. Skew changes with market conditions (steepens during crises, flattens in calm markets). |
| **Dependencies** | Market conditions, investor sentiment, hedging demand |
| **Related Concepts** | GLS-206 Volatility Surface, GLS-094 Implied Volatility Smile, GLS-205 Leverage Effect |
| **Used By** | Skew trading, tail risk hedging, relative value trading |
| **Primary Source** | SVT Ch. 5; SOTP Ch. 8; NAT Ch. 14 |
| **Secondary Sources** | Hull Ch. 16 |
| **Classification** | Stable |

---

#### GLS-208 — Variance Premium

| Field | Value |
|-------|-------|
| **Abbreviation** | VP |
| **Definition** | The tendency for implied variance to exceed subsequently realized variance on average. The difference between the risk-neutral expected variance and the statistical expected variance. |
| **Purpose** | Represents the structural edge in short volatility strategies. Quantifies the cost of volatility risk. |
| **Formula** | VP = E_Q[σ²] − E_P[σ²] (risk-neutral minus physical expectation) |
| **Units** | Variance units (volatility squared) |
| **Interpretation** | The variance premium is positive on average across most equity markets. It is larger for index options than for single stocks. It varies over time, increasing during periods of uncertainty. The variance premium can be traded via variance swaps or through option portfolios. |
| **Dependencies** | Market conditions, investor risk aversion |
| **Related Concepts** | GLS-095 Volatility Risk Premium, GLS-201 Implied Volatility, GLS-202 Realized Volatility |
| **Used By** | Volatility traders, variance swap traders |
| **Primary Source** | SPO Ch. 4; SVT Ch. 11 |
| **Secondary Sources** | Hull Ch. 16 |
| **Classification** | Stable |

---

#### GLS-209 — GARCH

| Field | Value |
|-------|-------|
| **Abbreviation** | GARCH |
| **Definition** | Generalized Autoregressive Conditional Heteroskedasticity — a time-series model that captures volatility clustering by modeling conditional variance as a function of past squared returns and past variances. |
| **Purpose** | The most widely used statistical model for volatility forecasting. Captures the empirical properties of financial time series (clustering, mean reversion). |
| **Formula** | GARCH(1,1): σ²_t = γV + αr²_{t−1} + βσ²_{t−1}; where γ + α + β = 1 |
| **Units** | Variance units |
| **Interpretation** | α measures the reaction to new information (how quickly volatility responds to shocks). β measures the persistence of volatility (how long shocks last). The sum α + β measures the persistence of the volatility process. Values close to 1 indicate high persistence. |
| **Dependencies** | Historical returns, model parameters |
| **Related Concepts** | GLS-203 Volatility Clustering, GLS-204 Mean Reversion, GLS-211 EWMA |
| **Used By** | Volatility forecasting, risk management, option pricing |
| **Primary Source** | SVT Ch. 4; SOTP Ch. 7 |
| **Secondary Sources** | Hull Ch. 16 |
| **Classification** | Stable |

---

#### GLS-210 — Term Structure (Volatility)

| Field | Value |
|-------|-------|
| **Abbreviation** | Term Structure |
| **Definition** | The pattern of implied volatility across different expiration dates for a given strike price (typically ATM). |
| **Purpose** | Reveals the market's expectation of how volatility will evolve over time. Used for calendar spread trading and volatility forecasting. |
| **Interpretation** | Normal (upward-sloping): longer-dated IV > near-dated IV (expectation of increasing volatility). Inverted (downward-sloping): near-dated IV > longer-dated IV (elevated short-term fear). Flat: similar IV across maturities. The term structure is closely related to the VIX futures curve. |
| **Dependencies** | Market conditions, time horizon, expected events |
| **Related Concepts** | GLS-206 Volatility Surface, GLS-201 Implied Volatility, GLS-071 Calendar Spread |
| **Used By** | Calendar spread traders, volatility forecasters |
| **Primary Source** | SVT Ch. 5; NAT Ch. 14 |
| **Classification** | Stable |

---

#### GLS-211 — EWMA

| Field | Value |
|-------|-------|
| **Abbreviation** | EWMA |
| **Definition** | Exponentially Weighted Moving Average — a volatility estimation method that assigns exponentially decreasing weights to past observations, giving more weight to recent data. |
| **Purpose** | Provides a simple, adaptive volatility estimate that responds quickly to new information. |
| **Formula** | σ²_t = λσ²_{t−1} + (1−λ)r²_{t−1}; where λ is the decay factor (typically 0.94 for daily data) |
| **Units** | Variance units |
| **Interpretation** | λ controls the responsiveness: higher λ = smoother estimate (more weight on past), lower λ = more responsive (more weight on recent). λ = 0.94 is the standard RiskMetrics parameter for daily data. EWMA is a special case of GARCH(1,1) with γ = 0 and α + β = 1. |
| **Dependencies** | Historical returns, decay factor λ |
| **Related Concepts** | GLS-209 GARCH, GLS-202 Realized Volatility |
| **Used By** | Risk management (RiskMetrics), volatility estimation |
| **Primary Source** | SVT Ch. 2; SOTP Ch. 7 |
| **Secondary Sources** | Hull Ch. 16 |
| **Classification** | Stable |

---

#### GLS-212 — Parkinson Volatility

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | A range-based volatility estimator that uses the high and low prices of a period to estimate volatility, rather than closing prices. |
| **Purpose** | Provides a more efficient volatility estimate than close-to-close estimators, especially in trending markets. |
| **Formula** | σ_Parkinson = √(1/(4N ln2) × Σ(ln(H_i/L_i))²) |
| **Units** | Percentage points (annualized) |
| **Interpretation** | Parkinson's estimator is approximately 5x more efficient than close-to-close estimators (lower standard error for the same sample size). It assumes continuous trading and no jumps. It is biased upward in the presence of bid-ask bounce. |
| **Dependencies** | High and low prices, sampling frequency |
| **Related Concepts** | GLS-202 Realized Volatility, GLS-213 Garman-Klass Volatility |
| **Used By** | Volatility estimation, high-frequency trading |
| **Primary Source** | SVT Ch. 2 |
| **Classification** | Stable |

---

#### GLS-213 — Garman-Klass Volatility

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | A range-based volatility estimator that uses open, high, low, and close prices to estimate volatility with greater efficiency than close-to-close estimators. |
| **Purpose** | Provides a more accurate volatility estimate by incorporating intraday price range information. |
| **Formula** | σ_GK = √(1/N × Σ[½(ln(H_i/L_i))² − (2ln2 − 1)(ln(C_i/O_i))²]) |
| **Units** | Percentage points (annualized) |
| **Interpretation** | The Garman-Klass estimator is more efficient than Parkinson's because it uses additional information (open and close). It assumes continuous trading and no jumps. It is affected by bid-ask bounce and market microstructure noise. |
| **Dependencies** | Open, high, low, close prices |
| **Related Concepts** | GLS-212 Parkinson Volatility, GLS-202 Realized Volatility |
| **Used By** | Volatility estimation, quantitative analysis |
| **Primary Source** | SVT Ch. 2 |
| **Classification** | Stable |

---

#### GLS-214 — Volatility Regime

| Field | Value |
|-------|-------|
| **Abbreviation** | Regime |
| **Definition** | A persistent state of market volatility characterized by a distinct level and dynamics. Common regimes include low volatility, normal volatility, high volatility, and crisis volatility. |
| **Purpose** | Provides a framework for strategy selection and risk management based on the prevailing volatility environment. |
| **Interpretation** | Different strategies perform differently across volatility regimes. Short volatility strategies perform well in low/normal regimes but face tail risk in high/crisis regimes. Long volatility strategies underperform in low volatility but excel during crises. Regime identification uses IV rank/percentile, VIX levels, and volatility of volatility. |
| **Dependencies** | Market conditions, volatility measures |
| **Related Concepts** | GLS-201 Implied Volatility, GLS-040 India VIX, GLS-041 VIX |
| **Used By** | Strategy selection, risk management, position sizing |
| **Primary Source** | SVT Ch. 3; SPO Ch. 4 |
| **Classification** | Stable |

---

#### GLS-215 — Volatility of Volatility

| Field | Value |
|-------|-------|
| **Abbreviation** | Vol of Vol, VoV |
| **Definition** | The volatility of implied volatility itself. Measures how much implied volatility changes over time. |
| **Purpose** | Captures the uncertainty about future volatility. Important for pricing volatility derivatives and managing vega exposure. |
| **Interpretation** | High vol of vol means IV is unstable and unpredictable. Low vol of vol means IV is stable. Vol of vol is a key input to stochastic volatility models. It affects the pricing of VIX options and variance swaps. |
| **Dependencies** | Market conditions, volatility regime |
| **Related Concepts** | GLS-201 Implied Volatility, GLS-161 Vomma, GLS-214 Volatility Regime |
| **Used By** | Volatility derivatives traders, quantitative analysts |
| **Primary Source** | SVT Ch. 5 |
| **Classification** | Stable |

---

#### GLS-216 — Fat Tails

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The property of financial return distributions where extreme outcomes occur more frequently than predicted by the normal distribution. Also known as leptokurtosis. |
| **Purpose** | Explains why extreme market moves (crashes, rallies) happen more often than BSM's lognormal assumption predicts. |
| **Interpretation** | Fat tails imply that tail risk is underpriced by models assuming normality. This is the justification for the volatility smile/skew and for tail hedging strategies. The degree of fat-tailedness can be measured by kurtosis. |
| **Dependencies** | Market conditions, asset class, time horizon |
| **Related Concepts** | GLS-631 Normal Distribution, GLS-632 Kurtosis, GLS-633 Tail Risk |
| **Used By** | Risk management, option pricing, tail hedging |
| **Primary Source** | SVT Ch. 3; SOTP Ch. 7; NAT Ch. 14 |
| **Secondary Sources** | Hull Ch. 16 |
| **Classification** | Stable |

---

#### GLS-217 — Jump Risk

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The risk of sudden, discontinuous price movements in the underlying asset. Jumps cannot be hedged continuously and create gaps in delta-hedged portfolios. |
| **Purpose** | Explains a significant component of option prices (especially OTM options) that is not captured by continuous diffusion models. |
| **Interpretation** | Jumps create P&L that is not captured by the gamma-theta decomposition of delta-hedged positions. Jump risk is priced into options through higher IV for OTM options (skew). Jump-diffusion models (Merton) add a jump component to the BSM framework. |
| **Dependencies** | News events, market structure, liquidity |
| **Related Concepts** | GLS-216 Fat Tails, GLS-207 Volatility Skew, GLS-286 Gap Risk |
| **Used By** | Option pricing, risk management, tail hedging |
| **Primary Source** | SVT Ch. 3; SOTP Ch. 7 |
| **Secondary Sources** | Hull Ch. 16 |
| **Classification** | Stable |

---

#### GLS-218 — Stochastic Volatility

| Field | Value |
|-------|-------|
| **Abbreviation** | SV |
| **Definition** | A modeling framework where volatility itself is a random process, rather than a constant (BSM) or deterministic function (local volatility). |
| **Purpose** | Provides a more realistic description of financial markets by allowing volatility to change randomly over time. |
| **Interpretation** | Stochastic volatility models (Heston, SABR) capture the volatility smile/skew and the volatility of volatility. They have more parameters than BSM and are harder to calibrate but provide better pricing for exotic options and better risk management. |
| **Dependencies** | Model parameters, calibration data |
| **Related Concepts** | GLS-054 BSM Model, GLS-215 Volatility of Volatility, GLS-206 Volatility Surface |
| **Used By** | Quantitative analysts, exotic options traders |
| **Primary Source** | SVT Ch. 1; SOTP Ch. 4 |
| **Secondary Sources** | Hull Ch. 16 |
| **Classification** | Stable |

---

#### GLS-219 — Local Volatility

| Field | Value |
|-------|-------|
| **Abbreviation** | LV |
| **Definition** | A volatility modeling framework where volatility is a deterministic function of the underlying price and time. The local volatility surface is calibrated to match market option prices. |
| **Purpose** | Provides a model that exactly reproduces the observed volatility surface. Used for pricing exotic options consistently with the surface. |
| **Interpretation** | Local volatility models (Derman-Kani, Dupire) are calibrated to the entire volatility surface. They are widely used by derivatives desks for exotic option pricing. However, they make unrealistic assumptions about future volatility dynamics (the "sticky strike" vs. "sticky delta" debate). |
| **Dependencies** | Volatility surface, calibration methodology |
| **Related Concepts** | GLS-218 Stochastic Volatility, GLS-206 Volatility Surface, GLS-054 BSM Model |
| **Used By** | Quantitative analysts, exotic options traders |
| **Primary Source** | SVT Ch. 1; SOTP Ch. 4 |
| **Secondary Sources** | Hull Ch. 16 |
| **Classification** | Stable |

---

#### GLS-220 — Variance Swap

| Field | Value |
|-------|-------|
| **Abbreviation** | Var Swap |
| **Definition** | An over-the-counter derivative that pays the difference between realized variance and a fixed strike variance. Provides pure exposure to realized variance without the path-dependence of delta-hedged options. |
| **Purpose** | Allows traders to take pure positions on realized variance without the complications of delta hedging and gamma exposure. |
| **Formula** | Payoff = Notional × (σ²_realized − σ²_strike) |
| **Units** | Variance units |
| **Interpretation** | Variance swaps are the cleanest way to trade volatility. They can be replicated by a portfolio of options (the "log contract"). The strike of a variance swap is the implied variance. Variance swaps are sensitive to jumps (which create a gap between realized and implied variance). |
| **Dependencies** | Realized variance, implied variance, jump risk |
| **Related Concepts** | GLS-208 Variance Premium, GLS-202 Realized Volatility, GLS-201 Implied Volatility |
| **Used By** | Institutional volatility traders, hedge funds |
| **Primary Source** | SVT Ch. 11; SPO Ch. 4 |
| **Secondary Sources** | Hull Ch. 16 |
| **Classification** | Stable |

---

#### GLS-221 — Volatility Arbitrage

| Field | Value |
|-------|-------|
| **Abbreviation** | Vol Arb |
| **Definition** | A trading strategy that seeks to profit from the difference between implied volatility (priced into options) and realized volatility (subsequently observed), typically by delta-hedging option positions. |
| **Purpose** | Isolates the volatility component of option returns by removing directional exposure through delta hedging. |
| **Interpretation** | Long volatility arbitrage: buy options and delta-hedge, profiting if realized > implied. Short volatility arbitrage: sell options and delta-hedge, profiting if realized < implied. The P&L is path-dependent due to discrete hedging and gamma exposure. |
| **Dependencies** | IV, RV, gamma, hedging frequency, transaction costs |
| **Related Concepts** | GLS-167 Delta-Hedged P&L, GLS-201 Implied Volatility, GLS-202 Realized Volatility |
| **Used By** | Volatility traders, hedge funds |
| **Primary Source** | SVT Ch. 6, 7, 11; SOTP Ch. 11 |
| **Classification** | Stable |

---

#### GLS-222 — Gamma Scalping

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | A trading technique that profits from the gamma of a long option position by repeatedly delta-hedging as the underlying moves. The profits from re-hedging accumulate as the underlying oscillates. |
| **Purpose** | Captures the value of gamma in a long option position. The primary mechanism by which long volatility positions generate P&L. |
| **Interpretation** | Gamma scalping works by buying more underlying as it rises (selling as it falls) to maintain delta neutrality. Each re-hedge captures a small profit. The total profit from gamma scalping depends on the path of the underlying and the frequency of re-hedging. Gamma scalping is the practical implementation of the gamma component of the delta-hedged P&L. |
| **Dependencies** | Gamma, hedging frequency, transaction costs, volatility |
| **Related Concepts** | GLS-152 Gamma, GLS-167 Delta-Hedged P&L, GLS-221 Volatility Arbitrage |
| **Used By** | Volatility traders, market makers |
| **Primary Source** | SVT Ch. 6; SOTP Ch. 9 |
| **Classification** | Stable |

---

#### GLS-223 — IV Rank / Percentile

| Field | Value |
|-------|-------|
| **Abbreviation** | IV Rank, IV Percentile |
| **Definition** | Statistical measures that compare current implied volatility to its historical range. IV Rank: (current IV − min IV) / (max IV − min IV). IV Percentile: percentage of days IV was below current level. |
| **Purpose** | Provides context for whether current IV is high or low relative to its own history. Used for strategy selection and volatility regime identification. |
| **Formula** | IV Rank = (IV_current − IV_min) / (IV_max − IV_min); IV Percentile = count(IV_historical < IV_current) / N |
| **Units** | Percentage (0–100%) |
| **Interpretation** | IV Rank > 80%: IV is high (favor short volatility). IV Rank < 20%: IV is low (favor long volatility). IV Percentile provides similar information but is less sensitive to outliers. These measures are used with a lookback period (typically 1–3 years). |
| **Dependencies** | Historical IV data, lookback period |
| **Related Concepts** | GLS-201 Implied Volatility, GLS-214 Volatility Regime |
| **Used By** | Strategy selection, volatility trading |
| **Primary Source** | SPO Ch. 4; SVT Ch. 5 |
| **Classification** | Stable |

---

### RISK

---

#### GLS-281 — Market Risk

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The risk of losses in on- and off-balance sheet positions arising from adverse movements in market prices, including interest rates, foreign exchange rates, equity prices, and commodity prices. |
| **Purpose** | The primary risk category for all trading activities. Market risk is the risk that the overall market moves against a position. |
| **Interpretation** | For option traders, market risk is decomposed into directional (delta), convexity (gamma), volatility (vega), time decay (theta), and interest rate (rho) components. Market risk is managed through diversification, hedging, position limits, and stop-losses. |
| **Dependencies** | Market conditions, position size, hedging |
| **Related Concepts** | GLS-282 Assignment Risk, GLS-283 Liquidity Risk, GLS-284 Counterparty Risk |
| **Used By** | All traders, risk managers |
| **Primary Source** | NAT Ch. 9; SOTP Ch. 13; SPO Ch. 9, 10 |
| **Secondary Sources** | CFA Institute; SEBI |
| **Classification** | Stable |

---

#### GLS-282 — Assignment Risk

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The risk that an option writer is assigned an exercise notice, requiring them to fulfill the obligation of the option contract. |
| **Purpose** | A specific risk faced by short option positions, particularly American options and near-expiry positions. |
| **Interpretation** | Assignment risk is highest for: ITM options near expiry, options just before ex-dividend dates (calls), and deep ITM puts. Assignment is random and can occur at any time for American options. European options have no assignment risk before expiry. |
| **Dependencies** | Exercise style, moneyness, time to expiry, dividends |
| **Related Concepts** | GLS-016 Assignment, GLS-015 Exercise, GLS-089 Pin Risk |
| **Used By** | Option writers, risk managers |
| **Primary Source** | NAT Ch. 9, 12; MAC Ch. 1 |
| **Secondary Sources** | OCC; NSE Clearing |
| **Classification** | Stable |

---

#### GLS-283 — Liquidity Risk

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The risk that a position cannot be traded quickly enough at a fair price due to insufficient market depth or trading volume. |
| **Purpose** | A critical risk for option traders, especially in less liquid series (deep OTM, far-dated, individual stock options). |
| **Interpretation** | Liquidity risk manifests as: wide bid-ask spreads, significant price impact for large orders, inability to exit positions quickly. Liquidity varies by: moneyness (ATM most liquid), time to expiry (near-term most liquid), underlying (index > stock), and market conditions (liquidity dries up during crises). |
| **Dependencies** | Open interest, trading volume, market conditions |
| **Related Concepts** | GLS-025 Bid-Ask Spread, GLS-026 Market Liquidity, GLS-701 Execution Cost |
| **Used By** | All traders, risk managers |
| **Primary Source** | SOTP Ch. 10; NAT Ch. 1 |
| **Secondary Sources** | NSE India MARKET_MICROSTRUCTURE |
| **Classification** | Stable |

---

#### GLS-284 — Counterparty Risk

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The risk that the counterparty to a transaction defaults before the final settlement of the transaction's cash flows. |
| **Purpose** | A key risk in OTC derivatives and uncleared trades. Exchange-traded options mitigate this risk through central counterparty clearing. |
| **Interpretation** | For exchange-traded options, counterparty risk is effectively eliminated by the clearing corporation (OCC, NSE Clearing) acting as CCP. For OTC options, counterparty risk must be assessed and managed through collateral agreements, credit limits, and netting arrangements. |
| **Dependencies** | Clearing method, counterparty creditworthiness |
| **Related Concepts** | GLS-043 NSE Clearing, GLS-046 OCC, GLS-521 Margin |
| **Used By** | All traders, especially OTC participants |
| **Primary Source** | SOTP Ch. 13; SPO Ch. 10 |
| **Secondary Sources** | OCC; NSE Clearing; SEBI |
| **Classification** | Stable |

---

#### GLS-285 — Naked Option Risk

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The risk associated with writing an option without an offsetting position in the underlying asset or a related option. |
| **Purpose** | Identifies the specific risk profile of unhedged short options. |
| **Interpretation** | Naked short calls have unlimited risk (the underlying can rise without bound). Naked short puts have significant risk (the underlying can fall to zero). Margin requirements for naked options are higher. Most brokers restrict naked option writing for retail traders. |
| **Dependencies** | Option type, underlying price, margin requirements |
| **Related Concepts** | GLS-067 Naked Option, GLS-521 Margin, GLS-066 Option Writer |
| **Used By** | Option writers, risk managers, compliance |
| **Primary Source** | NAT Ch. 2; MAC Ch. 1 |
| **Secondary Sources** | CBOE; OCC; SEBI |
| **Classification** | Stable |

---

#### GLS-286 — Gap Risk

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The risk that the underlying price moves significantly between the close of one trading session and the open of the next, creating a gap that cannot be hedged. |
| **Purpose** | A critical risk for option positions, especially short options and near-expiry positions. |
| **Interpretation** | Gap risk is most significant for: short options (unlimited loss potential), positions held overnight, positions held over weekends, and positions held through earnings announcements or economic data releases. Gap risk cannot be fully hedged and must be managed through position sizing and stop-losses. |
| **Dependencies** | News events, market hours, position type |
| **Related Concepts** | GLS-089 Pin Risk, GLS-217 Jump Risk, GLS-281 Market Risk |
| **Used By** | All traders, especially option sellers |
| **Primary Source** | NAT Ch. 9; SOTP Ch. 13 |
| **Classification** | Stable |

---

#### GLS-287 — Tail Risk

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The risk of extreme, low-probability adverse events that fall in the tails of the return distribution. |
| **Purpose** | Captures the risk of market crashes and black swan events that are underestimated by normal distribution models. |
| **Interpretation** | Tail risk is priced into options through the volatility skew (OTM puts are expensive). Tail risk cannot be diversified away and must be explicitly hedged or accepted. Tail hedging strategies (buying OTM puts) are expensive but provide crisis protection. |
| **Dependencies** | Market conditions, distribution assumptions |
| **Related Concepts** | GLS-216 Fat Tails, GLS-207 Volatility Skew, GLS-633 Tail Risk Hedging |
| **Used By** | Risk managers, portfolio hedgers |
| **Primary Source** | SPO Ch. 10; SVT Ch. 8 |
| **Secondary Sources** | Hull Ch. 16 |
| **Classification** | Stable |

---

#### GLS-288 — Risk of Ruin

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The probability of losing all trading capital to the point where continued trading is not possible. |
| **Purpose** | The ultimate risk measure for a trading strategy. Determines the maximum acceptable position size. |
| **Formula** | ROR = (1 − (1 − R)/(1 + R))^N (for fixed fraction sizing, where R = risk/reward ratio) |
| **Units** | Probability (0–1) |
| **Interpretation** | Risk of ruin approaches 1 as position size increases. Even a profitable strategy can lead to ruin if positions are oversized. The Kelly criterion provides the mathematically optimal position size to minimize risk of ruin while maximizing long-term growth. |
| **Dependencies** | Position size, win rate, risk/reward ratio, number of trades |
| **Related Concepts** | GLS-289 Kelly Criterion, GLS-290 Maximum Drawdown, GLS-291 Position Sizing |
| **Used By** | Risk managers, position sizing |
| **Primary Source** | SPO Ch. 9; SVT Ch. 8 |
| **Classification** | Stable |

---

#### GLS-289 — Kelly Criterion

| Field | Value |
|-------|-------|
| **Abbreviation** | Kelly |
| **Definition** | A mathematical formula that determines the optimal fraction of capital to allocate to a single trade to maximize long-term geometric growth. |
| **Purpose** | Provides a theoretically optimal position sizing framework. |
| **Formula** | f* = (bp − q) / b; where f* = optimal fraction, b = net odds (profit/loss), p = win probability, q = loss probability (1−p) |
| **Units** | Fraction of capital (0–1) |
| **Interpretation** | Full Kelly maximizes long-term growth but is very aggressive (high volatility, large drawdowns). Fractional Kelly (25–50% of full Kelly) is recommended in practice. Kelly assumes known probabilities and independent bets — both are approximations in trading. |
| **Dependencies** | Win rate, risk/reward ratio |
| **Related Concepts** | GLS-288 Risk of Ruin, GLS-291 Position Sizing, GLS-631 Expected Value |
| **Used By** | Position sizing, money management |
| **Primary Source** | SPO Ch. 9; SVT Ch. 8 |
| **Classification** | Stable |

---

#### GLS-290 — Maximum Drawdown

| Field | Value |
|-------|-------|
| **Abbreviation** | Max DD |
| **Definition** | The maximum observed loss from a peak to a trough in a trading account's equity curve, before a new peak is reached. |
| **Purpose** | Measures the worst-case historical decline in account value. A key risk metric for strategy evaluation and position sizing. |
| **Formula** | Max DD = max(Peak − Trough) / Peak |
| **Units** | Percentage |
| **Interpretation** | Maximum drawdown is a function of position sizing, strategy volatility, and market conditions. Traders should size positions so that the expected maximum drawdown is within their risk tolerance. A 20–30% max drawdown is typical for aggressive strategies; 5–10% for conservative strategies. |
| **Dependencies** | Position size, strategy volatility, market conditions |
| **Related Concepts** | GLS-288 Risk of Ruin, GLS-291 Position Sizing, GLS-671 Sharpe Ratio |
| **Used By** | Risk managers, strategy evaluation |
| **Primary Source** | SPO Ch. 9; SVT Ch. 8 |
| **Classification** | Stable |

---

#### GLS-291 — Position Sizing

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The process of determining the amount of capital to allocate to a single trade or strategy. |
| **Purpose** | The single most important risk control. Proper position sizing ensures that an edge can survive the natural variance of trading outcomes. |
| **Formula** | Position Size = (Account Capital × Risk Per Trade %) / (Entry − Stop Loss) |
| **Units** | Number of contracts or shares |
| **Interpretation** | Position sizing should be based on the risk of the trade (stop-loss distance), not the potential reward. Options require more conservative sizing due to non-linear risk. Common methods: fixed fractional, Kelly-based, volatility-adjusted. |
| **Dependencies** | Account size, risk tolerance, strategy edge, volatility |
| **Related Concepts** | GLS-289 Kelly Criterion, GLS-288 Risk of Ruin, GLS-290 Maximum Drawdown |
| **Used By** | All traders |
| **Primary Source** | SPO Ch. 9; SVT Ch. 8; MUR Ch. 16 |
| **Classification** | Stable |

---

#### GLS-292 — Meta Risks

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | Risks that are not directly related to market movements but affect trading operations and profitability. Includes operational, regulatory, counterparty, model, and behavioral risks. |
| **Purpose** | Captures the non-market risks that can destroy a trading operation. |
| **Interpretation** | Meta risks include: broker failure, exchange outages, regulatory changes, model errors, data feed failures, execution system failures, and trader psychology breakdowns. These risks are often overlooked but can be more dangerous than market risk. |
| **Dependencies** | Operational infrastructure, regulatory environment |
| **Related Concepts** | GLS-284 Counterparty Risk, GLS-751 Regulatory Framework, GLS-771 Automated Trading |
| **Used By** | Risk managers, trading operations |
| **Primary Source** | SPO Ch. 10 |
| **Classification** | Stable |

---

#### GLS-293 — Model Risk

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The risk that a pricing or risk model is incorrect, mis-specified, or misapplied, leading to inaccurate valuations or risk measures. |
| **Purpose** | A critical risk for quantitative trading operations that rely on models for pricing, hedging, and risk management. |
| **Interpretation** | Model risk arises from: incorrect assumptions (e.g., BSM's constant volatility), parameter estimation errors, implementation errors, and model misuse. Model risk is managed through model validation, stress testing, and using multiple models for cross-validation. |
| **Dependencies** | Model complexity, calibration data, validation processes |
| **Related Concepts** | GLS-054 BSM Model, GLS-218 Stochastic Volatility, GLS-219 Local Volatility |
| **Used By** | Quantitative analysts, risk managers |
| **Primary Source** | SPO Ch. 10; SVT Ch. 1 |
| **Secondary Sources** | Hull Ch. 16 |
| **Classification** | Stable |

---

#### GLS-294 — Hedging Error

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The P&L variance introduced by imperfect hedging in practice, due to discrete rebalancing, transaction costs, and model assumptions. |
| **Purpose** | Quantifies the difference between theoretical continuous hedging and practical discrete hedging. |
| **Interpretation** | Hedging error arises from: discrete rebalancing (gamma exposure between hedges), transaction costs (spreads, commissions), model assumptions (constant volatility, continuous prices), and gap risk (jumps). Hedging error is path-dependent and can be significant. |
| **Dependencies** | Hedging frequency, transaction costs, volatility, gamma |
| **Related Concepts** | GLS-167 Delta-Hedged P&L, GLS-152 Gamma, GLS-286 Gap Risk |
| **Used By** | Volatility traders, hedgers |
| **Primary Source** | SVT Ch. 6, 7; SOTP Ch. 9 |
| **Classification** | Stable |

---

#### GLS-295 — Scenario Analysis

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | A risk management technique that evaluates the P&L impact of specific hypothetical market scenarios on a portfolio. |
| **Purpose** | Provides a comprehensive view of portfolio risk beyond Greeks-based analysis. Captures non-linear and cross-asset effects. |
| **Interpretation** | Common scenarios: market up/down X%, volatility up/down Y%, skew steepening/flattening, term structure shifts, combined moves (e.g., market down + vol up). Scenario analysis is used for stress testing and position sizing. |
| **Dependencies** | Portfolio composition, scenario definitions |
| **Related Concepts** | GLS-168 Greeks-Based Risk Limits, GLS-296 Stress Testing |
| **Used By** | Risk managers, portfolio managers |
| **Primary Source** | NAT Ch. 17; SOTP Ch. 13 |
| **Classification** | Stable |

---

#### GLS-296 — Stress Testing

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | A risk management technique that evaluates portfolio P&L under extreme but plausible market conditions, including historical crises and hypothetical scenarios. |
| **Purpose** | Identifies portfolio vulnerabilities to tail events and ensures capital adequacy. |
| **Interpretation** | Stress tests include: historical scenarios (2008 crash, 2020 COVID, 2022 rate hikes), hypothetical scenarios (market crash, volatility spike, liquidity freeze), and reverse stress tests (what scenario would cause a specified loss). |
| **Dependencies** | Portfolio composition, scenario definitions |
| **Related Concepts** | GLS-295 Scenario Analysis, GLS-287 Tail Risk |
| **Used By** | Risk managers, regulators |
| **Primary Source** | SPO Ch. 10; SVT Ch. 8 |
| **Secondary Sources** | SEBI; CFA Institute |
| **Classification** | Stable |

---

#### GLS-297 — Value at Risk (VaR)

| Field | Value |
|-------|-------|
| **Abbreviation** | VaR |
| **Definition** | A statistical risk measure that estimates the maximum loss a portfolio could suffer over a given time horizon at a given confidence level. |
| **Purpose** | Provides a standardized, quantifiable measure of downside risk. Used for regulatory capital calculations and internal risk limits. |
| **Formula** | VaR(α, T) = percentile of portfolio P&L distribution at confidence level α over horizon T |
| **Units** | Currency units |
| **Interpretation** | A 95% 1-day VaR of INR 1,00,000 means there is a 5% chance of losing more than INR 1,00,000 in one day. VaR does not capture losses beyond the confidence level (tail risk). VaR is not sub-additive (can penalize diversification). |
| **Dependencies** | Portfolio composition, confidence level, time horizon, estimation method |
| **Related Concepts** | GLS-298 Expected Shortfall, GLS-287 Tail Risk, GLS-296 Stress Testing |
| **Used By** | Risk managers, regulators |
| **Primary Source** | SVT Ch. 8; SPO Ch. 9 |
| **Secondary Sources** | CFA Institute; SEBI |
| **Classification** | Stable |

---

#### GLS-298 — Expected Shortfall (CVaR)

| Field | Value |
|-------|-------|
| **Abbreviation** | ES, CVaR |
| **Definition** | A risk measure that estimates the expected loss given that the loss exceeds the VaR threshold. Captures tail risk that VaR ignores. |
| **Purpose** | Provides a more complete measure of downside risk than VaR by considering the magnitude of losses beyond the confidence level. |
| **Formula** | ES(α) = E[Loss | Loss > VaR(α)] |
| **Units** | Currency units |
| **Interpretation** | Expected Shortfall is sub-additive (rewards diversification) and captures tail risk. It is the preferred risk measure under Basel III/IV for regulatory capital. ES is more sensitive to the shape of the tail than VaR. |
| **Dependencies** | Portfolio composition, confidence level, estimation method |
| **Related Concepts** | GLS-297 Value at Risk, GLS-287 Tail Risk, GLS-296 Stress Testing |
| **Used By** | Risk managers, regulators |
| **Primary Source** | SVT Ch. 8 |
| **Secondary Sources** | CFA Institute; SEBI |
| **Classification** | Stable |

---

### SETTLEMENT

---

#### GLS-501 — Cash Settlement

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | A settlement method where the option's intrinsic value is paid in cash upon exercise, rather than through delivery of the underlying asset. |
| **Purpose** | Used for index options and other options where physical delivery is impractical. |
| **Interpretation** | Cash settlement is based on the difference between the strike price and the settlement price of the underlying index. NIFTY and BANKNIFTY options are cash-settled. The settlement price is typically the closing value of the index on expiry day (or VWAP of the last hour for NSE quarterly expiries). |
| **Dependencies** | Exchange rules, settlement price determination |
| **Related Concepts** | GLS-502 Physical Settlement, GLS-063 Settlement Method, GLS-015 Exercise |
| **Used By** | Index option holders and writers |
| **Primary Source** | NAT Ch. 1; MAC Ch. 1 |
| **Secondary Sources** | NSE India SETTLEMENT; OCC; SEBI |
| **Classification** | Stable (concept); Dynamic (specific rules per exchange) |

---

#### GLS-502 — Physical Settlement

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | A settlement method where the underlying asset is delivered upon exercise of the option. For calls, the buyer pays the strike price and receives the underlying. For puts, the buyer delivers the underlying and receives the strike price. |
| **Purpose** | Used for equity options and futures options where physical delivery is feasible and standard. |
| **Interpretation** | Physical settlement requires the option holder to have sufficient funds (for calls) or shares (for puts) to complete the transaction. Physical settlement creates additional operational complexity and costs (brokerage, transfer fees). |
| **Dependencies** | Exchange rules, clearing corporation procedures |
| **Related Concepts** | GLS-501 Cash Settlement, GLS-063 Settlement Method, GLS-015 Exercise |
| **Used By** | Equity option holders and writers |
| **Primary Source** | NAT Ch. 1; MAC Ch. 1 |
| **Secondary Sources** | OCC; NSE India; SEBI |
| **Classification** | Stable (concept); Dynamic (specific rules per exchange) |

---

#### GLS-503 — Automatic Exercise

| Field | Value |
|-------|-------|
| **Abbreviation** | Auto-Exercise |
| **Definition** | The exchange or clearing corporation's rule that automatically exercises options that are in-the-money by a specified amount at expiration. |
| **Purpose** | Protects option holders from accidentally letting valuable options expire worthless. |
| **Interpretation** | OCC auto-exercises options that are ITM by $0.01 or more. NSE Clearing auto-exercises options that are ITM at expiry. Option holders who do not want to exercise must submit a do-not-exercise (DNE) instruction. |
| **Dependencies** | Exchange rules, ITM threshold |
| **Related Concepts** | GLS-015 Exercise, GLS-016 Assignment, GLS-501 Cash Settlement |
| **Used By** | All option holders |
| **Primary Source** | OCC; NSE Clearing |
| **Secondary Sources** | CBOE; NSE India |
| **Classification** | Dynamic (rules vary by exchange) |

---

#### GLS-504 — Exercise by Exception

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | A procedure where options are NOT automatically exercised at expiration unless the holder specifically instructs exercise. |
| **Purpose** | Used in some markets as an alternative to automatic exercise. |
| **Interpretation** | Under exercise by exception, the option holder must actively submit exercise instructions. Options that are ITM but not exercised expire worthless. This creates risk for option holders who forget to exercise. Most major markets have moved to automatic exercise. |
| **Dependencies** | Exchange rules |
| **Related Concepts** | GLS-503 Automatic Exercise, GLS-015 Exercise |
| **Used By** | Option holders in markets with this rule |
| **Primary Source** | OCC; NSE Clearing |
| **Classification** | Dynamic (rules vary by exchange) |

---

#### GLS-505 — Settlement Cycle

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The timeline for the settlement of trades, including the trade date (T) and settlement date (T + n). |
| **Purpose** | Defines when cash and securities are exchanged after a trade. |
| **Interpretation** | Indian equity derivatives: T + 1 settlement. US equity options: T + 1 settlement (moved from T + 2 in 2024). Index options: typically T + 1 cash settlement. Futures: daily mark-to-market with final settlement at expiry. |
| **Dependencies** | Exchange rules, regulatory requirements |
| **Related Concepts** | GLS-501 Cash Settlement, GLS-502 Physical Settlement |
| **Used By** | All market participants |
| **Primary Source** | NSE India SETTLEMENT; OCC; SEBI |
| **Classification** | Dynamic (subject to regulatory change) |

---

### MARGIN

---

#### GLS-521 — Initial Margin

| Field | Value |
|-------|-------|
| **Abbreviation** | IM |
| **Definition** | The collateral required to be deposited before opening a position, serving as a performance bond against potential future losses. |
| **Purpose** | Protects the clearing corporation and brokers against default risk. |
| **Interpretation** | Initial margin for options is calculated using SPAN (Standard Portfolio Analysis of Risk) or similar risk-based margining systems. Short options require higher margin than long options (which are fully paid). Spread positions have lower margin requirements than naked positions. |
| **Dependencies** | Position risk, volatility, exchange rules |
| **Related Concepts** | GLS-522 Maintenance Margin, GLS-523 SPAN Margin, GLS-524 Premium Margin |
| **Used By** | All traders with marginable positions |
| **Primary Source** | NSE India MARGIN; OCC; SEBI |
| **Classification** | Dynamic (rates subject to change) |

---

#### GLS-522 — Maintenance Margin

| Field | Value |
|-------|-------|
| **Abbreviation** | MM |
| **Definition** | The minimum amount of collateral that must be maintained in a margin account at all times. If the account falls below this level, a margin call is issued. |
| **Purpose** | Ensures that sufficient collateral is maintained to cover potential losses. |
| **Interpretation** | Maintenance margin is typically lower than initial margin (e.g., 80% of initial margin). If account equity falls below maintenance margin, the broker issues a margin call requiring additional funds or position closure. Failure to meet a margin call results in forced liquidation. |
| **Dependencies** | Initial margin, position P&L, exchange rules |
| **Related Concepts** | GLS-521 Initial Margin, GLS-525 Margin Call |
| **Used By** | All traders with marginable positions |
| **Primary Source** | NSE India MARGIN; OCC; SEBI |
| **Classification** | Dynamic (rates subject to change) |

---

#### GLS-523 — SPAN Margin

| Field | Value |
|-------|-------|
| **Abbreviation** | SPAN |
| **Definition** | Standard Portfolio Analysis of Risk — a risk-based margining system developed by the CME that calculates margin requirements by simulating portfolio P&L under various market scenarios. |
| **Purpose** | Provides a more accurate and portfolio-sensitive margin calculation than simple percentage-based methods. |
| **Interpretation** | SPAN scans a range of possible price and volatility changes and sets margin at the maximum loss across these scenarios. It recognizes offsets between correlated positions (e.g., long call + short put). SPAN is used by most major clearing corporations, including NSE Clearing. |
| **Dependencies** | Portfolio composition, volatility, exchange parameters |
| **Related Concepts** | GLS-521 Initial Margin, GLS-295 Scenario Analysis |
| **Used By** | Clearing corporations, brokers |
| **Primary Source** | NSE India MARGIN; CME Group; SEBI |
| **Classification** | Dynamic (parameters subject to change) |

---

#### GLS-524 — Premium Margin

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The margin requirement for long option positions, equal to the full premium paid. Long options are not margined in the traditional sense because the maximum loss is the premium. |
| **Purpose** | Ensures that the option buyer has sufficient funds to pay for the option. |
| **Interpretation** | Long options must be paid for in full (no leverage on the premium). The premium margin is the cost of the option. This is not a performance bond but a payment for the asset. |
| **Dependencies** | Option premium |
| **Related Concepts** | GLS-521 Initial Margin, GLS-012 Option Premium |
| **Used By** | Option buyers |
| **Primary Source** | NSE India MARGIN; OCC |
| **Classification** | Stable |

---

#### GLS-525 — Margin Call

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | A demand by a broker or clearing corporation for additional funds or collateral to bring a margin account back to the required level. |
| **Purpose** | Protects the broker and clearing corporation from losses due to adverse price movements. |
| **Interpretation** | A margin call occurs when account equity falls below the maintenance margin level. The trader must deposit additional funds or close positions. Failure to meet a margin call results in forced liquidation of positions. Margin calls are a significant risk for leveraged option positions, especially short options during volatile markets. |
| **Dependencies** | Position P&L, maintenance margin level |
| **Related Concepts** | GLS-521 Initial Margin, GLS-522 Maintenance Margin |
| **Used By** | All margined traders |
| **Primary Source** | NSE India MARGIN; OCC; SEBI |
| **Classification** | Stable |

---

### ORDER TYPES

---

#### GLS-541 — Market Order

| Field | Value |
|-------|-------|
| **Abbreviation** | MKT |
| **Definition** | An order to buy or sell immediately at the best available current price. |
| **Purpose** | Provides immediate execution at the cost of price certainty. |
| **Interpretation** | Market orders are executed against the best available bids/asks. They guarantee execution but not price. In fast-moving markets, market orders can be filled at significantly different prices than expected (slippage). Market orders are not recommended for illiquid options. |
| **Dependencies** | Market liquidity, order book depth |
| **Related Concepts** | GLS-542 Limit Order, GLS-543 Stop Order, GLS-701 Slippage |
| **Used By** | All traders |
| **Primary Source** | NAT Ch. 1; MUR Ch. 16 |
| **Secondary Sources** | NSE India; CBOE |
| **Classification** | Stable |

---

#### GLS-542 — Limit Order

| Field | Value |
|-------|-------|
| **Abbreviation** | LMT |
| **Definition** | An order to buy or sell at a specified price or better. The order will only be executed at the limit price or a more favorable price. |
| **Purpose** | Provides price certainty at the cost of execution certainty. |
| **Interpretation** | A buy limit order is placed below the current market price. A sell limit order is placed above the current market price. Limit orders may not be filled if the market does not reach the limit price. They are the primary order type for options trading to control entry and exit prices. |
| **Dependencies** | Market price, limit price, liquidity |
| **Related Concepts** | GLS-541 Market Order, GLS-543 Stop Order |
| **Used By** | All traders |
| **Primary Source** | NAT Ch. 1; MUR Ch. 16 |
| **Secondary Sources** | NSE India; CBOE |
| **Classification** | Stable |

---

#### GLS-543 — Stop Order (Stop-Loss)

| Field | Value |
|-------|-------|
| **Abbreviation** | STOP, S/L |
| **Definition** | An order that becomes a market order when a specified price level (the stop price) is reached or breached. |
| **Purpose** | Used to limit losses (stop-loss) or protect profits (trailing stop). |
| **Interpretation** | A sell stop order is placed below the current market price to limit losses on a long position. A buy stop order is placed above the current market price to limit losses on a short position. Stop orders do not guarantee the execution price (they become market orders). |
| **Dependencies** | Stop price, market conditions, liquidity |
| **Related Concepts** | GLS-541 Market Order, GLS-544 Stop-Limit Order |
| **Used By** | All traders |
| **Primary Source** | MUR Ch. 16; NAT Ch. 9 |
| **Secondary Sources** | NSE India; CBOE |
| **Classification** | Stable |

---

#### GLS-544 — Stop-Limit Order

| Field | Value |
|-------|-------|
| **Abbreviation** | S/L LMT |
| **Definition** | An order that becomes a limit order when a specified stop price is reached or breached. Combines the features of a stop order and a limit order. |
| **Purpose** | Provides price control on stop orders by specifying the limit price at which the order can be filled. |
| **Interpretation** | A stop-limit order has two prices: the stop price (which triggers the order) and the limit price (the worst price at which the order will be filled). The order may not be filled if the market moves through the limit price. |
| **Dependencies** | Stop price, limit price, market conditions |
| **Related Concepts** | GLS-542 Limit Order, GLS-543 Stop Order |
| **Used By** | All traders |
| **Secondary Sources** | NSE India; CBOE |
| **Classification** | Stable |

---

#### GLS-545 — Fill-or-Kill (FOK)

| Field | Value |
|-------|-------|
| **Abbreviation** | FOK |
| **Definition** | An order that must be filled in its entirety immediately or it is cancelled. |
| **Purpose** | Used when a trader needs to execute a specific quantity at a specific price without partial fills. |
| **Interpretation** | FOK orders are used for large executions where partial fills are undesirable. They are common in institutional trading and algorithmic execution. |
| **Dependencies** | Market liquidity, order size |
| **Related Concepts** | GLS-546 Immediate-or-Cancel, GLS-547 All-or-None |
| **Used By** | Institutional traders, algorithmic traders |
| **Secondary Sources** | NSE India; CBOE |
| **Classification** | Stable |

---

#### GLS-546 — Immediate-or-Cancel (IOC)

| Field | Value |
|-------|-------|
| **Abbreviation** | IOC |
| **Definition** | An order that must be executed immediately. Any portion of the order that cannot be filled immediately is cancelled. |
| **Purpose** | Used when a trader wants immediate execution but accepts partial fills. |
| **Interpretation** | IOC orders are useful for large orders in liquid markets where partial fills are acceptable. The unfilled portion is cancelled and does not remain on the order book. |
| **Dependencies** | Market liquidity, order size |
| **Related Concepts** | GLS-545 Fill-or-Kill, GLS-547 All-or-None |
| **Used By** | All traders |
| **Secondary Sources** | NSE India; CBOE |
| **Classification** | Stable |

---

#### GLS-547 — All-or-None (AON)

| Field | Value |
|-------|-------|
| **Abbreviation** | AON |
| **Definition** | An order that must be filled in its entirety or not at all. Unlike FOK, AON orders can remain on the order book until filled or cancelled. |
| **Purpose** | Used when a trader needs a specific quantity and is willing to wait for full execution. |
| **Interpretation** | AON orders remain on the order book until filled or cancelled. They are visible to other market participants. They may take longer to fill than FOK orders. |
| **Dependencies** | Market liquidity, order size |
| **Related Concepts** | GLS-545 Fill-or-Kill, GLS-546 Immediate-or-Cancel |
| **Used By** | Institutional traders |
| **Secondary Sources** | NSE India; CBOE |
| **Classification** | Stable |

---

### TECHNICAL ANALYSIS

---

#### GLS-561 — Trend Analysis

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The identification and classification of price movements into primary (major), secondary (intermediate), and minor (near-term) trends based on direction and duration. |
| **Purpose** | Provides the directional framework for all technical trading decisions. |
| **Interpretation** | An uptrend is defined by a series of higher highs and higher lows. A downtrend is defined by a series of lower highs and lower lows. Trends are classified as primary (>1 year), secondary (1–6 months), and minor (<1 month). The trend is more likely to continue than to reverse. |
| **Dependencies** | Price data, timeframe |
| **Related Concepts** | GLS-562 Support and Resistance, GLS-563 Dow Theory, GLS-564 Moving Average |
| **Used By** | Technical traders, strategy selection |
| **Primary Source** | MUR Ch. 1, 3, 4 |
| **Classification** | Stable |

---

#### GLS-562 — Support and Resistance

| Field | Value |
|-------|-------|
| **Abbreviation** | S&R |
| **Definition** | Price levels where buying (support) or selling (resistance) pressure is expected to emerge, potentially stopping or reversing the current trend. |
| **Purpose** | Identifies potential entry and exit points, stop-loss placement, and price targets. |
| **Interpretation** | Support is a price level where demand is strong enough to prevent further decline. Resistance is a price level where supply is strong enough to prevent further advance. Support and resistance levels can be identified from: previous highs/lows, trend lines, moving averages, round numbers, and option open interest concentrations (max pain). |
| **Dependencies** | Price history, volume, market psychology |
| **Related Concepts** | GLS-561 Trend Analysis, GLS-565 Chart Patterns, GLS-023 Max Pain |
| **Used By** | Technical traders, option strike selection |
| **Primary Source** | MUR Ch. 4 |
| **Classification** | Stable |

---

#### GLS-563 — Dow Theory

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | A theory of market behavior based on the writings of Charles Dow, establishing the framework for modern technical analysis. It defines trends, their phases, and confirmation principles. |
| **Purpose** | Provides the foundational principles for trend analysis and market cycle identification. |
| **Six Tenets** | (1) The market discounts everything; (2) Three trends (primary, secondary, minor); (3) Primary trends have three phases (accumulation, public participation, distribution); (4) Indices must confirm each other; (5) Volume confirms the trend; (6) A trend is assumed to be in effect until a clear reversal signal occurs. |
| **Dependencies** | Price data, volume data |
| **Related Concepts** | GLS-561 Trend Analysis, GLS-562 Support and Resistance |
| **Used By** | Technical analysts, market strategists |
| **Primary Source** | MUR Ch. 1, 3 |
| **Classification** | Stable |

---

#### GLS-564 — Moving Average

| Field | Value |
|-------|-------|
| **Abbreviation** | MA |
| **Definition** | A lagging technical indicator that smooths price data by creating a constantly updated average price over a specified period. |
| **Purpose** | Identifies trend direction, provides support/resistance levels, and generates trading signals through crossovers. |
| **Types** | Simple Moving Average (SMA), Exponential Moving Average (EMA), Weighted Moving Average (WMA) |
| **Formula** | SMA = (1/n) × ΣP_i; EMA = α × P_t + (1−α) × EMA_{t−1} |
| **Units** | Price units |
| **Interpretation** | Price above MA = uptrend. Price below MA = downtrend. MA crossover (short-term MA crossing above long-term MA) = bullish signal. MA crossover (short-term crossing below) = bearish signal. Common periods: 20, 50, 200 days. |
| **Dependencies** | Price data, period length |
| **Related Concepts** | GLS-561 Trend Analysis, GLS-562 Support and Resistance |
| **Used By** | Technical traders, algorithmic systems |
| **Primary Source** | MUR Ch. 6 |
| **Classification** | Stable |

---

#### GLS-565 — Chart Patterns

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | Distinctive formations on price charts that signal potential trend reversals or continuations. |
| **Purpose** | Provides visual recognition of market psychology and potential future price movements. |
| **Types** | Reversal Patterns: Head and Shoulders, Double Top/Bottom, Triple Top/Bottom, Rounding Bottom. Continuation Patterns: Triangles (ascending, descending, symmetrical), Flags, Pennants, Wedges. |
| **Interpretation** | Chart patterns have measured move targets (e.g., head and shoulders target = neckline − height). Patterns are more reliable on longer timeframes and with volume confirmation. False breakouts are common. |
| **Dependencies** | Price data, volume, timeframe |
| **Related Concepts** | GLS-561 Trend Analysis, GLS-562 Support and Resistance |
| **Used By** | Technical traders |
| **Primary Source** | MUR Ch. 5, 8 |
| **Classification** | Stable |

---

#### GLS-566 — Relative Strength Index (RSI)

| Field | Value |
|-------|-------|
| **Abbreviation** | RSI |
| **Definition** | A momentum oscillator that measures the speed and magnitude of recent price changes to identify overbought and oversold conditions. |
| **Purpose** | Identifies potential reversal points, confirms trend strength through divergence, and generates timing signals. |
| **Formula** | RSI = 100 − 100 / (1 + RS); RS = Average Gain / Average Loss over n periods (typically 14) |
| **Units** | Index (0–100) |
| **Interpretation** | RSI > 70: overbought (potential sell). RSI < 30: oversold (potential buy). RSI divergence (price makes higher high, RSI makes lower high) = bearish divergence. RSI divergence (price makes lower low, RSI makes higher low) = bullish divergence. RSI centerline cross (50) confirms trend direction. |
| **Dependencies** | Price data, period length |
| **Related Concepts** | GLS-567 MACD, GLS-568 Stochastic Oscillator |
| **Used By** | Technical traders |
| **Primary Source** | MUR Ch. 10 |
| **Classification** | Stable |

---

#### GLS-567 — MACD

| Field | Value |
|-------|-------|
| **Abbreviation** | MACD |
| **Definition** | Moving Average Convergence Divergence — a trend-following momentum indicator that shows the relationship between two moving averages of price. |
| **Purpose** | Identifies trend direction, momentum strength, and potential trend reversals through crossovers and divergences. |
| **Formula** | MACD Line = EMA_12 − EMA_26; Signal Line = EMA_9 of MACD Line; Histogram = MACD Line − Signal Line |
| **Units** | Price units |
| **Interpretation** | MACD line crossing above signal line = bullish. MACD line crossing below signal line = bearish. MACD crossing above zero = bullish momentum. MACD crossing below zero = bearish momentum. Divergence between MACD and price signals potential reversals. |
| **Dependencies** | Price data |
| **Related Concepts** | GLS-566 RSI, GLS-564 Moving Average |
| **Used By** | Technical traders |
| **Primary Source** | MUR Ch. 10 |
| **Classification** | Stable |

---

#### GLS-568 — Stochastic Oscillator

| Field | Value |
|-------|-------|
| **Abbreviation** | Stochastic |
| **Definition** | A momentum indicator that compares a security's closing price to its price range over a specified period. |
| **Purpose** | Identifies overbought and oversold conditions and generates reversal signals. |
| **Formula** | %K = (C − L_n) / (H_n − L_n) × 100; %D = SMA_3 of %K |
| **Units** | Index (0–100) |
| **Interpretation** | %K > 80: overbought. %K < 20: oversold. %K crossing above %D = bullish. %K crossing below %D = bearish. Divergence signals potential reversals. The stochastic is more sensitive than RSI and generates more signals. |
| **Dependencies** | Price data, period length |
| **Related Concepts** | GLS-566 RSI, GLS-567 MACD |
| **Used By** | Technical traders |
| **Primary Source** | MUR Ch. 10 |
| **Classification** | Stable |

---

#### GLS-569 — Bollinger Bands

| Field | Value |
|-------|-------|
| **Abbreviation** | BB |
| **Definition** | A volatility-based technical indicator consisting of a middle band (SMA) and two outer bands set at a specified number of standard deviations from the middle band. |
| **Purpose** | Measures price volatility and identifies overbought/oversold conditions relative to recent price action. |
| **Formula** | Middle Band = SMA_20; Upper Band = SMA_20 + k × σ; Lower Band = SMA_20 − k × σ (typically k = 2) |
| **Units** | Price units |
| **Interpretation** | Price touching upper band = overbought (potential reversal or continuation of strong trend). Price touching lower band = oversold. Band contraction (squeeze) = low volatility, potential breakout. Band expansion = high volatility. |
| **Dependencies** | Price data, period length, standard deviation multiplier |
| **Related Concepts** | GLS-564 Moving Average, GLS-202 Realized Volatility |
| **Used By** | Technical traders |
| **Primary Source** | MUR Ch. 10 |
| **Classification** | Stable |

---

#### GLS-570 — Volume Analysis

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The analysis of trading volume to confirm price movements and identify potential reversals. |
| **Purpose** | Volume confirms the strength or weakness of price trends. |
| **Interpretation** | Rising volume + rising price = strong uptrend. Rising volume + falling price = strong downtrend. Falling volume + rising price = weakening uptrend (potential reversal). Falling volume + falling price = weakening downtrend. Volume precedes price (volume peaks before price peaks). |
| **Dependencies** | Volume data, price data |
| **Related Concepts** | GLS-022 Trading Volume, GLS-561 Trend Analysis |
| **Used By** | Technical traders |
| **Primary Source** | MUR Ch. 7 |
| **Classification** | Stable |

---

#### GLS-571 — Candlestick Patterns

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | Visual patterns formed by one or more candlesticks on a price chart, used to predict short-term price movements. |
| **Purpose** | Provides short-term trading signals based on the relationship between open, high, low, and close prices. |
| **Types** | Single Candle: Doji, Hammer, Shooting Star, Marubozu. Two Candle: Bullish/Bearish Engulfing, Harami, Piercing Line, Dark Cloud Cover. Three Candle: Morning Star, Evening Star, Three White Soldiers, Three Black Crows. |
| **Interpretation** | Candlestick patterns are most reliable on longer timeframes and with volume confirmation. They should be used in conjunction with trend analysis and support/resistance. |
| **Dependencies** | Price data (open, high, low, close) |
| **Related Concepts** | GLS-565 Chart Patterns, GLS-562 Support and Resistance |
| **Used By** | Technical traders |
| **Primary Source** | MUR Ch. 5 |
| **Classification** | Stable |

---

### PROBABILITY & STATISTICS

---

#### GLS-631 — Normal Distribution

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | A continuous probability distribution characterized by a symmetric, bell-shaped curve defined by its mean (μ) and standard deviation (σ). |
| **Purpose** | The assumed distribution of log returns in the BSM model. The foundation for many statistical concepts in finance. |
| **Formula** | f(x) = 1/(σ√(2π)) × e^(−(x−μ)²/(2σ²)) |
| **Interpretation** | The normal distribution is used in the BSM model (N(d₁), N(d₂) are cumulative normal probabilities). However, financial returns exhibit fat tails and skewness, violating the normality assumption. This limitation is the source of many volatility and risk concepts. |
| **Dependencies** | Mean, standard deviation |
| **Related Concepts** | GLS-632 Log-Normal Distribution, GLS-216 Fat Tails, GLS-054 BSM Model |
| **Used By** | Pricing models, risk models, statistics |
| **Primary Source** | NAT Ch. 3; SOTP Ch. 4 |
| **Secondary Sources** | Hull Ch. 13; CFA Institute |
| **Classification** | Stable |

---

#### GLS-632 — Log-Normal Distribution

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | A continuous probability distribution where the logarithm of the variable is normally distributed. Asset prices are assumed to be log-normally distributed in the BSM model. |
| **Purpose** | The assumed distribution of asset prices in the BSM model. Ensures that prices cannot become negative. |
| **Interpretation** | If log returns are normally distributed, prices are log-normally distributed. The log-normal distribution is positively skewed (right-skewed). This is the basis for the BSM model's assumption about the distribution of future prices. |
| **Dependencies** | Mean, standard deviation of log returns |
| **Related Concepts** | GLS-631 Normal Distribution, GLS-054 BSM Model |
| **Used By** | Pricing models |
| **Primary Source** | NAT Ch. 3; SOTP Ch. 4 |
| **Secondary Sources** | Hull Ch. 13 |
| **Classification** | Stable |

---

#### GLS-633 — Expected Value

| Field | Value |
|-------|-------|
| **Abbreviation** | EV |
| **Definition** | The probability-weighted average of all possible outcomes of a random variable. |
| **Purpose** | The fundamental concept for evaluating trading strategies. A positive expected value (edge) is required for long-term profitability. |
| **Formula** | EV = Σ(p_i × x_i); for a trade: EV = (Win% × Avg Win) − (Loss% × Avg Loss) |
| **Units** | Same as the outcome variable |
| **Interpretation** | A positive EV trade is expected to be profitable over many repetitions. EV does not guarantee any single trade outcome. EV must be combined with proper position sizing to realize the edge. |
| **Dependencies** | Probabilities, outcomes |
| **Related Concepts** | GLS-289 Kelly Criterion, GLS-291 Position Sizing, GLS-634 Probability |
| **Used By** | All traders, strategy evaluation |
| **Primary Source** | SPO Ch. 5; SVT Ch. 8; MD Ch. 7 |
| **Classification** | Stable |

---

#### GLS-634 — Probability

| Field | Value |
|-------|-------|
| **Abbreviation** | P, Pr |
| **Definition** | A measure of the likelihood of an event occurring, expressed as a number between 0 and 1. |
| **Purpose** | The foundation for all probabilistic thinking in trading. Used for expected value, position sizing, and risk assessment. |
| **Interpretation** | In trading, probabilities are never known with certainty. They must be estimated from historical data, option prices (risk-neutral probabilities), or subjective judgment. The probability mindset (Mark Douglas) treats each trade as one observation in a large sample. |
| **Dependencies** | Data, model, assumptions |
| **Related Concepts** | GLS-633 Expected Value, GLS-631 Normal Distribution, GLS-721 Probability Mindset |
| **Used By** | All traders |
| **Primary Source** | MD Ch. 6, 7; SPO Ch. 5 |
| **Classification** | Stable |

---

#### GLS-635 — Standard Deviation

| Field | Value |
|-------|-------|
| **Abbreviation** | σ, SD |
| **Definition** | A measure of the dispersion of a set of values from their mean. The square root of variance. |
| **Purpose** | The primary measure of volatility in finance. Used in option pricing, risk measurement, and statistics. |
| **Formula** | σ = √(1/N × Σ(x_i − μ)²) |
| **Units** | Same as the original variable |
| **Interpretation** | In finance, standard deviation of returns is the definition of volatility. One standard deviation move encompasses approximately 68% of observations (under normality). Two standard deviations encompass approximately 95%. |
| **Dependencies** | Data, mean |
| **Related Concepts** | GLS-202 Realized Volatility, GLS-201 Implied Volatility, GLS-631 Normal Distribution |
| **Used By** | All quantitative analysis |
| **Primary Source** | NAT Ch. 4; SOTP Ch. 7 |
| **Secondary Sources** | CFA Institute |
| **Classification** | Stable |

---

#### GLS-636 — Correlation

| Field | Value |
|-------|-------|
| **Abbreviation** | ρ, Corr |
| **Definition** | A statistical measure of the degree to which two variables move in relation to each other, ranging from −1 (perfect inverse) to +1 (perfect direct). |
| **Purpose** | Used for diversification analysis, hedging, and multi-asset strategy construction. |
| **Formula** | ρ_xy = Cov(x,y) / (σ_x × σ_y) |
| **Units** | Dimensionless (−1 to +1) |
| **Interpretation** | Correlation measures linear relationship only. Correlation does not imply causation. Correlations are not stable — they change over time and tend to increase during market crises (correlation breakdown). |
| **Dependencies** | Data, time period |
| **Related Concepts** | GLS-635 Standard Deviation, GLS-671 Portfolio Diversification |
| **Used By** | Portfolio managers, risk managers |
| **Primary Source** | SVT Ch. 8; SPO Ch. 9 |
| **Secondary Sources** | CFA Institute |
| **Classification** | Stable |

---

### PSYCHOLOGY

---

#### GLS-721 — Probability Mindset

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The mental framework of treating each individual trade as one occurrence in a large sample, focusing on the expected value across many trades rather than the outcome of any single trade. |
| **Purpose** | Eliminates emotional attachment to individual trade outcomes and enables consistent execution of an edge. |
| **Interpretation** | The probability mindset is the foundation of Mark Douglas's trading psychology framework. It requires accepting that: (1) anything can happen in any single trade, (2) you don't need to know what will happen next to make money, (3) edge is only a higher probability — not certainty, (4) every moment in the market is unique. |
| **Dependencies** | Self-awareness, acceptance of uncertainty |
| **Related Concepts** | GLS-633 Expected Value, GLS-634 Probability, GLS-722 Risk Acceptance |
| **Used By** | All traders seeking consistency |
| **Primary Source** | MD Ch. 6, 7 |
| **Classification** | Stable |

---

#### GLS-722 — Risk Acceptance

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The complete mental acceptance of the possibility of losing money on any given trade before entering the position. |
| **Purpose** | Eliminates fear-based decision-making and enables objective trade execution. |
| **Interpretation** | Risk acceptance means defining the maximum loss before entry and being completely willing to accept that loss. Without risk acceptance, traders hesitate, second-guess, and deviate from their plan. Risk acceptance is the foundation of discipline. |
| **Dependencies** | Self-awareness, predefined risk limits |
| **Related Concepts** | GLS-721 Probability Mindset, GLS-723 Discipline, GLS-291 Position Sizing |
| **Used By** | All traders |
| **Primary Source** | MD Ch. 3, 7 |
| **Classification** | Stable |

---

#### GLS-723 — Discipline

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The ability to consistently execute a trading plan according to predefined rules, regardless of emotional state or recent outcomes. |
| **Purpose** | The mechanism by which an edge is realized over many trades. Without discipline, even a positive EV strategy will fail. |
| **Interpretation** | Discipline is not about willpower — it is about creating a framework where the desired behavior is the path of least resistance. Discipline means: following entry/exit rules, respecting stop-losses, adhering to position sizing, and not deviating from the plan based on fear or greed. |
| **Dependencies** | Clear rules, risk acceptance, process orientation |
| **Related Concepts** | GLS-722 Risk Acceptance, GLS-724 Process vs. Outcome, GLS-721 Probability Mindset |
| **Used By** | All traders |
| **Primary Source** | MD Ch. 3, 11 |
| **Classification** | Stable |

---

#### GLS-724 — Process vs. Outcome

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The principle of evaluating trading decisions based on the quality of the decision process, not the outcome of any individual trade. |
| **Purpose** | Prevents traders from being misled by random outcomes. A good decision can have a bad outcome, and a bad decision can have a good outcome. |
| **Interpretation** | Process-based evaluation requires: reviewing trades based on whether rules were followed, not whether the trade was profitable. A losing trade that followed the plan is a good trade. A winning trade that broke the rules is a bad trade. This framework is essential for learning and improvement. |
| **Dependencies** | Defined trading process, self-honesty |
| **Related Concepts** | GLS-723 Discipline, GLS-721 Probability Mindset |
| **Used By** | All traders |
| **Primary Source** | MD Ch. 7, 11 |
| **Classification** | Stable |

---

#### GLS-725 — Five Fundamental Truths

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | Mark Douglas's five truths about the nature of trading that form the foundation of a probability mindset. |
| **Purpose** | Provides a mental framework for accepting uncertainty and trading without fear. |
| **The Five Truths** | (1) Anything can happen in the market. (2) You don't need to know what will happen next to make money. (3) There is a random distribution between wins and losses for any given set of variables that define an edge. (4) An edge is nothing more than an indicator of a higher probability of one thing happening over another. (5) Every moment in the market is unique. |
| **Dependencies** | Acceptance of uncertainty |
| **Related Concepts** | GLS-721 Probability Mindset, GLS-722 Risk Acceptance |
| **Used By** | All traders |
| **Primary Source** | MD Ch. 6, 7 |
| **Classification** | Stable |

---

#### GLS-726 — Fear and Greed

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The two primary emotional drivers of trading behavior. Fear causes premature exits and missed opportunities. Greed causes oversized positions and failure to take profits. |
| **Purpose** | Understanding these emotions is the first step to managing them. |
| **Interpretation** | Fear manifests as: exiting winning trades too early, not entering trades, moving stop-losses, hesitating. Greed manifests as: increasing position size after wins, holding losing positions too long, overtrading, refusing to take profits. Both emotions are rooted in the need to be right and the fear of being wrong. |
| **Dependencies** | Self-awareness, belief systems |
| **Related Concepts** | GLS-722 Risk Acceptance, GLS-723 Discipline, GLS-727 Overconfidence |
| **Used By** | All traders |
| **Primary Source** | MD Ch. 3, 4; SVT Ch. 10 |
| **Classification** | Stable |

---

#### GLS-727 — Overconfidence

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | A cognitive bias where traders overestimate their ability, knowledge, or the precision of their information, leading to excessive risk-taking. |
| **Purpose** | Identifies a common psychological pitfall that follows winning streaks. |
| **Interpretation** | Overconfidence typically follows a series of winning trades. It manifests as: increasing position size, taking on more risk, deviating from the plan, ignoring stop-losses, and trading more frequently. Overconfidence is one of the most dangerous psychological states because it feels good. |
| **Dependencies** | Recent trading results, self-awareness |
| **Related Concepts** | GLS-726 Fear and Greed, GLS-723 Discipline |
| **Used By** | All traders |
| **Primary Source** | SVT Ch. 10; MD Ch. 4 |
| **Classification** | Stable |

---

### REGULATIONS

---

#### GLS-751 — Regulatory Framework

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The body of laws, rules, and regulations governing securities markets, including derivatives trading. |
| **Purpose** | Ensures market integrity, investor protection, and systemic stability. |
| **Interpretation** | Key regulators: SEBI (India), SEC (US), CFTC (US futures/options). Key regulations: position limits, margin requirements, reporting requirements, insider trading prohibitions, market manipulation rules. The regulatory framework is dynamic and varies by jurisdiction. |
| **Dependencies** | Jurisdiction, market type |
| **Related Concepts** | GLS-044 SEBI, GLS-042 NSE, GLS-045 CBOE |
| **Used By** | All market participants |
| **Primary Source** | SEBI; SEC; CFTC |
| **Classification** | Dynamic (subject to change) |

---

#### GLS-752 — Position Limits

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The maximum number of option or futures contracts that a trader or group of traders can hold in a single class or across all classes. |
| **Purpose** | Prevents market manipulation and excessive concentration of positions. |
| **Interpretation** | Position limits are set by exchanges and regulators. They vary by: underlying liquidity, contract type, and trader classification (hedge vs. speculative). SEBI sets position limits for Indian markets. Exemptions are available for bona fide hedging. |
| **Dependencies** | Exchange rules, regulatory requirements |
| **Related Concepts** | GLS-059 Option Class, GLS-044 SEBI |
| **Used By** | All traders, compliance departments |
| **Primary Source** | SEBI; NSE India; CBOE; OCC |
| **Classification** | Dynamic (subject to change) |

---

#### GLS-753 — Insider Trading

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | The illegal practice of trading securities based on material, non-public information. |
| **Purpose** | Prohibited to ensure fair and transparent markets. |
| **Interpretation** | Insider trading is strictly prohibited in all major markets. Penalties include fines, imprisonment, and trading bans. Chinese walls between research and trading are required. Pre-clearance of trades by insiders is mandatory. |
| **Dependencies** | Regulatory framework |
| **Related Concepts** | GLS-751 Regulatory Framework |
| **Used By** | All market participants (compliance obligation) |
| **Primary Source** | SEBI; SEC |
| **Classification** | Stable |

---

### AUTOMATION

---

#### GLS-771 — Algorithmic Trading

| Field | Value |
|-------|-------|
| **Abbreviation** | Algo Trading |
| **Definition** | The use of computer programs to execute trades based on predefined rules, without manual intervention. |
| **Purpose** | Enables faster execution, removes emotional bias, and allows for complex multi-leg strategies. |
| **Interpretation** | Algorithmic trading can be: rule-based (if-then logic), quantitative (statistical models), or machine learning-based. Key components: market data feed, strategy logic, order management system, risk controls. Algorithmic trading requires robust infrastructure and risk management. |
| **Dependencies** | Technology infrastructure, market data, strategy logic |
| **Related Concepts** | GLS-772 Automated Risk Controls, GLS-773 Execution Algorithm |
| **Used By** | Institutional traders, hedge funds, proprietary traders |
| **Primary Source** | SOTP Ch. 10; SVT Ch. 14 |
| **Secondary Sources** | SEBI; NSE India |
| **Classification** | Stable |

---

#### GLS-772 — Automated Risk Controls

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | Pre-programmed risk limits and controls embedded in an automated trading system to prevent catastrophic losses. |
| **Purpose** | Provides a safety layer for algorithmic trading operations. |
| **Interpretation** | Common automated risk controls: maximum position size, maximum order size, maximum loss limits (daily, per trade), kill switch (ability to halt all trading), price collars (reject orders outside a price range), rate limits (maximum orders per second). |
| **Dependencies** | Trading system architecture, risk parameters |
| **Related Concepts** | GLS-771 Algorithmic Trading, GLS-168 Greeks-Based Risk Limits |
| **Used By** | Algorithmic traders, proprietary trading firms |
| **Primary Source** | SOTP Ch. 10; SVT Ch. 14 |
| **Classification** | Stable |

---

#### GLS-773 — Execution Algorithm

| Field | Value |
|-------|-------|
| **Abbreviation** | — |
| **Definition** | An algorithm designed to execute a trade order with minimal market impact and at the best possible price. |
| **Purpose** | Reduces execution costs for large orders. |
| **Types** | VWAP (Volume-Weighted Average Price), TWAP (Time-Weighted Average Price), Implementation Shortfall, Iceberg Orders |
| **Interpretation** | Execution algorithms slice large orders into smaller pieces and execute them over time to minimize market impact. The choice of algorithm depends on: order size, liquidity, urgency, and market conditions. |
| **Dependencies** | Market liquidity, order size, urgency |
| **Related Concepts** | GLS-771 Algorithmic Trading, GLS-701 Execution Cost |
| **Used By** | Institutional traders |
| **Primary Source** | SOTP Ch. 10 |
| **Secondary Sources** | CFA Institute |
| **Classification** | Stable |

---

## CROSS REFERENCES

### Cross-Reference to Knowledge Graph

| Glossary ID | Concept Name | Knowledge Graph Node | CROSS_REFERENCE.md Section |
|-------------|--------------|---------------------|---------------------------|
| GLS-001 | Underlying Asset | Core Concepts: Options | Section 1.1 Options |
| GLS-051 | Call Option | Core Concepts: Options | Section 1.1 Options |
| GLS-052 | Put Option | Core Concepts: Options | Section 1.1 Options |
| GLS-053 | Put-Call Parity | Core Concepts: Pricing Models | Section 1.1 Options |
| GLS-054 | BSM Model | Core Concepts: Pricing Models | Section 1.1 Options |
| GLS-151 | Delta | Core Concepts: Greeks | Section 3.1 Delta |
| GLS-152 | Gamma | Core Concepts: Greeks | Section 3.2 Gamma |
| GLS-153 | Vega | Core Concepts: Greeks | Section 3.3 Vega |
| GLS-155 | Theta | Core Concepts: Greeks | Section 3.4 Theta |
| GLS-201 | Implied Volatility | Core Concepts: Implied Volatility | Section 1.3 Implied Volatility |
| GLS-202 | Realized Volatility | Core Concepts: Historical Volatility | Section 1.4 Historical Volatility |
| GLS-206 | Volatility Surface | Core Concepts: Implied Volatility | Section 4 Volatility Relationships |
| GLS-207 | Volatility Skew | Core Concepts: Implied Volatility | Section 4 Volatility Relationships |
| GLS-291 | Position Sizing | Core Concepts: Position Sizing | Section 6.1 Position Sizing |
| GLS-289 | Kelly Criterion | Core Concepts: Position Sizing | Section 6.2 Risk Management |
| GLS-561 | Trend Analysis | Core Concepts: Technical Analysis | Section 1.12 Technical Analysis |
| GLS-721 | Probability Mindset | Core Concepts: Probability | Section 1.8 Probability |

### Cross-Reference to Indian Market Documents

| Glossary ID | Concept Name | Indian Market Document |
|-------------|--------------|----------------------|
| GLS-038 | NIFTY 50 | NIFTY.md |
| GLS-039 | BANKNIFTY | BANKNIFTY.md |
| GLS-040 | India VIX | INDIA_VIX.md |
| GLS-042 | NSE | NSE.md |
| GLS-043 | NSE Clearing | NSE.md |
| GLS-044 | SEBI | NSE.md |
| GLS-019 | Contract Multiplier | CONTRACT_SPECIFICATIONS.md |
| GLS-020 | Lot Size | CONTRACT_SPECIFICATIONS.md |
| GLS-023 | Max Pain | MAX_PAIN.md |
| GLS-024 | Put-Call Ratio | PUT_CALL_RATIO.md |
| GLS-049 | Option Chain | OPTION_CHAIN.md |
| GLS-201 | Implied Volatility | IMPLIED_VOLATILITY.md |
| GLS-151 | Delta | OPTION_GREEKS.md |
| GLS-152 | Gamma | OPTION_GREEKS.md |
| GLS-153 | Vega | OPTION_GREEKS.md |
| GLS-155 | Theta | OPTION_GREEKS.md |
| GLS-521 | Initial Margin | MARGIN.md |
| GLS-523 | SPAN Margin | MARGIN.md |
| GLS-501 | Cash Settlement | SETTLEMENT.md |
| GLS-291 | Position Sizing | RISK_MANAGEMENT.md |
| GLS-281 | Market Risk | RISK_MANAGEMENT.md |

---

## STABLE CONCEPTS

The following concepts are classified as **Stable** — their definitions, formulas, theories, and relationships do not change with market rules or regulations:

| ID | Concept | Category |
|----|---------|----------|
| GLS-001 | Underlying Asset | Market Structure |
| GLS-002 | Spot Price | Market Structure |
| GLS-003 | Forward Price | Market Structure |
| GLS-005 | Strike Price | Market Structure |
| GLS-009 | Intrinsic Value | Options |
| GLS-011 | Time Value | Options |
| GLS-012 | Option Premium | Options |
| GLS-051 | Call Option | Options |
| GLS-052 | Put Option | Options |
| GLS-053 | Put-Call Parity | Options |
| GLS-054 | BSM Model | Options |
| GLS-058 | No-Arbitrage Principle | Options |
| GLS-151 | Delta | Greeks |
| GLS-152 | Gamma | Greeks |
| GLS-153 | Vega | Greeks |
| GLS-155 | Theta | Greeks |
| GLS-156 | Rho | Greeks |
| GLS-157 | Vanna | Greeks |
| GLS-158 | Charm | Greeks |
| GLS-201 | Implied Volatility | Volatility |
| GLS-202 | Realized Volatility | Volatility |
| GLS-203 | Volatility Clustering | Volatility |
| GLS-204 | Mean Reversion | Volatility |
| GLS-205 | Leverage Effect | Volatility |
| GLS-206 | Volatility Surface | Volatility |
| GLS-207 | Volatility Skew | Volatility |
| GLS-208 | Variance Premium | Volatility |
| GLS-209 | GARCH | Volatility |
| GLS-281 | Market Risk | Risk |
| GLS-288 | Risk of Ruin | Risk |
| GLS-289 | Kelly Criterion | Risk |
| GLS-291 | Position Sizing | Risk |
| GLS-561 | Trend Analysis | Technical Analysis |
| GLS-564 | Moving Average | Technical Analysis |
| GLS-566 | RSI | Technical Analysis |
| GLS-631 | Normal Distribution | Probability & Statistics |
| GLS-633 | Expected Value | Probability & Statistics |
| GLS-721 | Probability Mindset | Psychology |
| GLS-722 | Risk Acceptance | Psychology |
| GLS-723 | Discipline | Psychology |

---

## DYNAMIC CONCEPTS

The following concepts are classified as **Dynamic** — their values, rules, or parameters change based on exchange regulations, market conventions, or time:

| ID | Concept | Category | Dynamic Aspect |
|----|---------|----------|----------------|
| GLS-019 | Contract Multiplier | Market Structure | Exchange-specific, subject to revision |
| GLS-020 | Lot Size | Market Structure | SEBI-mandated revisions |
| GLS-032 | Weekly Option | Market Structure | Exchange-specific listing |
| GLS-033 | Quarterly Option | Market Structure | Exchange-specific rules |
| GLS-038 | NIFTY 50 | Market Structure | Constituents change |
| GLS-039 | BANKNIFTY | Market Structure | Constituents change |
| GLS-040 | India VIX | Market Structure | Value changes daily |
| GLS-041 | VIX | Market Structure | Value changes daily |
| GLS-042 | NSE | Market Structure | Rules subject to change |
| GLS-043 | NSE Clearing | Market Structure | Rules subject to change |
| GLS-044 | SEBI | Market Structure | Regulations subject to change |
| GLS-045 | CBOE | Market Structure | Rules subject to change |
| GLS-046 | OCC | Market Structure | Rules subject to change |
| GLS-047 | CME Group | Market Structure | Rules subject to change |
| GLS-048 | Contract Specifications | Market Structure | Subject to exchange revision |
| GLS-049 | Option Chain | Market Structure | Real-time data |
| GLS-050 | Trading Hours | Market Structure | Subject to exchange revision |
| GLS-056 | Risk-Free Rate | Options | Changes with economic conditions |
| GLS-057 | Dividend Yield | Options | Changes with dividend declarations |
| GLS-063 | Settlement Method | Options | Specific rules per exchange |
| GLS-501 | Cash Settlement | Settlement | Specific rules per exchange |
| GLS-502 | Physical Settlement | Settlement | Specific rules per exchange |
| GLS-503 | Automatic Exercise | Settlement | Rules vary by exchange |
| GLS-505 | Settlement Cycle | Settlement | Subject to regulatory change |
| GLS-521 | Initial Margin | Margin | Rates subject to change |
| GLS-522 | Maintenance Margin | Margin | Rates subject to change |
| GLS-523 | SPAN Margin | Margin | Parameters subject to change |
| GLS-751 | Regulatory Framework | Regulations | Subject to change |
| GLS-752 | Position Limits | Regulations | Subject to change |

---

## AI RETRIEVAL KEYWORDS

### Primary Retrieval Keywords

| Category | Keywords |
|----------|----------|
| Market Structure | underlying, spot, forward, futures, strike, ITM, ATM, OTM, moneyness, premium, expiry, exercise, assignment, open interest, volume, bid-ask, liquidity, market maker, index, NIFTY, BANKNIFTY, VIX, India VIX, NSE, SEBI, CBOE, OCC, CME, lot size, contract multiplier, option chain |
| Options | call, put, put-call parity, BSM, Black-Scholes, cost of carry, risk-free rate, dividend yield, no-arbitrage, option class, series, type, exercise style, settlement, buyer, writer, naked, covered, spread, vertical, calendar, diagonal, debit, credit, ratio, straddle, strangle, butterfly, iron condor, collar, box, conversion, reversal, risk reversal, covered call, protective put, synthetic, pin risk, early exercise, leverage, elasticity, implied distribution, payoff |
| Greeks | delta, gamma, vega, theta, rho, vanna, charm, speed, zomma, vomma, ultima, position delta, position gamma, position vega, position theta, delta-hedged P&L, Greek limits |
| Volatility | implied volatility, realized volatility, historical volatility, volatility clustering, mean reversion, leverage effect, volatility surface, skew, smile, term structure, variance premium, GARCH, EWMA, Parkinson, Garman-Klass, volatility regime, vol of vol, fat tails, jump risk, stochastic volatility, local volatility, variance swap, volatility arbitrage, gamma scalping, IV rank, IV percentile |
| Risk | market risk, assignment risk, liquidity risk, counterparty risk, naked option risk, gap risk, tail risk, risk of ruin, Kelly criterion, maximum drawdown, position sizing, meta risks, model risk, hedging error, scenario analysis, stress testing, VaR, expected shortfall |
| Settlement | cash settlement, physical settlement, automatic exercise, exercise by exception, settlement cycle |
| Margin | initial margin, maintenance margin, SPAN margin, premium margin, margin call |
| Order Types | market order, limit order, stop order, stop-limit, FOK, IOC, AON |
| Technical Analysis | trend analysis, support, resistance, Dow theory, moving average, chart patterns, RSI, MACD, stochastic, Bollinger Bands, volume analysis, candlestick |
| Probability | normal distribution, log-normal, expected value, probability, standard deviation, correlation |
| Psychology | probability mindset, risk acceptance, discipline, process vs. outcome, five fundamental truths, fear, greed, overconfidence |
| Regulations | regulatory framework, position limits, insider trading |
| Automation | algorithmic trading, automated risk controls, execution algorithm |

### RAG Optimization Notes

- **Embedding Strategy:** Use the full concept entry (all fields) as the embedding text for vector search
- **Keyword Indexing:** Index all Retrieval Synonyms fields for keyword-based retrieval
- **Hierarchical Retrieval:** First retrieve category, then specific concept within category
- **Cross-Reference Resolution:** When a concept references another GLS-ID, resolve the reference and include the referenced concept's definition in the response context
- **Priority Retrieval:** Concepts with Retrieval Priority 1 should be returned first when multiple concepts match a query

---

## KNOWLEDGE GRAPH RELATIONSHIPS

### Core Relationship Map

```
Underlying Asset (GLS-001) ──→ Spot Price (GLS-002)
                              ├──→ Forward Price (GLS-003)
                              └──→ Futures Price (GLS-004)

Option Premium (GLS-012) ──→ Intrinsic Value (GLS-009)
                           └──→ Time Value (GLS-011)

Call Option (GLS-051) ──→ Put-Call Parity (GLS-053) ──→ Put Option (GLS-052)
                       │
                       └──→ BSM Model (GLS-054) ──→ Greeks (GLS-151–168)
                                                    ├──→ Delta (GLS-151)
                                                    ├──→ Gamma (GLS-152)
                                                    ├──→ Vega (GLS-153)
                                                    ├──→ Theta (GLS-155)
                                                    └──→ Rho (GLS-156)

BSM Model (GLS-054) ──→ Implied Volatility (GLS-201) ──→ Volatility Surface (GLS-206)
                                                         ├──→ Volatility Skew (GLS-207)
                                                         └──→ Term Structure (GLS-210)

Implied Volatility (GLS-201) ──→ Realized Volatility (GLS-202) ──→ Variance Premium (GLS-208)
                              │
                              └──→ Volatility Risk Premium (GLS-095)

Delta (GLS-151) ──→ Gamma (GLS-152) ──→ Speed (GLS-159)
                 │                    └──→ Zomma (GLS-160)
                 │
                 └──→ Vanna (GLS-157) ──→ Charm (GLS-158)

Vega (GLS-153) ──→ Vomma (GLS-161) ──→ Ultima (GLS-162)
                │
                └──→ Vega-Gamma Relationship (GLS-154)

Position Sizing (GLS-291) ──→ Kelly Criterion (GLS-289)
                           └──→ Risk of Ruin (GLS-288)

Technical Analysis (GLS-561–570) ──→ Trend Analysis (GLS-561)
                                   ├──→ Support/Resistance (GLS-562)
                                   ├──→ Chart Patterns (GLS-565)
                                   └──→ Indicators (GLS-566–569)

Psychology (GLS-721–727) ──→ Probability Mindset (GLS-721)
                           ├──→ Risk Acceptance (GLS-722)
                           ├──→ Discipline (GLS-723)
                           └──→ Process vs. Outcome (GLS-724)
```

### Cross-Domain Relationships

| Source Domain | Target Domain | Relationship |
|---------------|---------------|--------------|
| Options → Greeks | Greeks are derived from option pricing models | Derivative |
| Options → Volatility | Volatility is the primary unobservable input to option prices | Input |
| Greeks → Risk | Greeks measure specific risk exposures | Measurement |
| Volatility → Risk | Volatility is a primary source of market risk | Source |
| Strategies → Greeks | Each strategy has a characteristic Greek profile | Profile |
| Strategies → Risk | Each strategy has specific risk characteristics | Profile |
| Technical Analysis → Strategies | TA signals inform strategy entry/exit timing | Timing |
| Psychology → Risk | Psychology affects risk-taking behavior | Influence |
| Psychology → Discipline | Discipline enables consistent strategy execution | Enabler |
| Probability → Position Sizing | Probability theory underlies optimal sizing | Foundation |
| Volatility → Technical Analysis | Volatility indicators (Bollinger Bands) are TA tools | Tool |
| Settlement → Risk | Settlement method affects counterparty and operational risk | Factor |
| Margin → Risk | Margin requirements affect capital allocation | Constraint |
| Regulations → All | Regulations constrain all trading activities | Constraint |

---

## METADATA

| Field | Value |
|-------|-------|
| **Document ID** | KB-MASTER-GLOSSARY-001 |
| **Document Type** | Master Glossary |
| **Version** | v1.0.0 |
| **Status** | Institutional Release |
| **Created** | 2026-07-19 |
| **Last Updated** | 2026-07-19 |
| **Maintainer** | AI Trading Copilot Knowledge Engineering |
| **Schema Version** | CONCEPT_SCHEMA.md v1.0 |
| **Knowledge Graph Version** | KNOWLEDGE_GRAPH.md v1.0 |
| **Cross Reference Version** | CROSS_REFERENCE.md v1.0 |
| **Retrieval Rules Version** | RETRIEVAL_RULES.md v1.0 |
| **Total Concepts** | 200+ (v1.0.0 — Foundation Framework) |
| **Classification IDs** | GLS-001 through GLS-790 (reserved) |
| **Primary Sources** | MAC, NAT, SOTP, SPO, SVT, MUR, MD |
| **Secondary Sources** | CBOE, OCC, CME, NSE India, NSE Clearing, SEBI, CFA Institute, Hull |
| **RAG Optimization** | Enabled |
| **Knowledge Graph Integration** | Full |
| **Target Expansion** | 700–1200 concepts in subsequent versions |

---

## VERSION HISTORY

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| v1.0.0 | 2026-07-19 | AI Trading Copilot Knowledge Engineering | Initial release. Foundation framework with 200+ concepts across all major categories. Establishes document structure, classification system, stable/dynamic distinction, cross-references, AI retrieval keywords, and knowledge graph relationships. |

### Planned Future Versions

| Version | Target Date | Planned Additions |
|---------|-------------|-------------------|
| v1.1.0 | 2026-08-19 | Expand to 400+ concepts. Add detailed strategy entries (GLS-341–500). Complete settlement, margin, order type categories. |
| v1.2.0 | 2026-09-19 | Expand to 600+ concepts. Add portfolio metrics, execution algorithms, advanced volatility concepts. |
| v2.0.0 | 2026-10-19 | Expand to 750+ concepts. Complete all categories. Add Indian market-specific entries. Full integration with all enriched books. |

---

## DISCLAIMER

This document is a knowledge engineering artifact created for the AI Trading Copilot system. It is intended for institutional and professional use only.

**No Investment Advice:** The concepts defined in this document are for educational and reference purposes only. They do not constitute investment advice, trading recommendations, or solicitation to trade.

**No Warranty:** While every effort has been made to ensure accuracy and consistency with the primary source materials, no warranty is made as to the completeness or accuracy of the information contained herein.

**Source Authority:** In all cases, the primary source books (McMillan, Natenberg, Sinclair, Murphy, Mark Douglas) and official exchange/regulatory publications (CBOE, OCC, CME, NSE, SEBI) take precedence over this glossary. This glossary is a derivative reference work.

**Dynamic Content:** Concepts classified as "Dynamic" may change over time due to regulatory or market structure changes. Users should verify current rules and parameters with the relevant exchange or regulator.

**AI Usage:** This document is optimized for retrieval-augmented generation (RAG) systems. AI agents using this document should respect the retrieval priority rules defined in RETRIEVAL_RULES.md and should not invent or extrapolate beyond the definitions provided.

**No Liability:** The creators and maintainers of this document accept no liability for any losses or damages arising from the use of this information.

---

*End of MASTER_GLOSSARY.md — v1.0.0*
