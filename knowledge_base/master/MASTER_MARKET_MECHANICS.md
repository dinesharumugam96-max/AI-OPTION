# MASTER MARKET MECHANICS — AI Trading Copilot

> **Document Type:** Master Market Mechanics — Single Source of Truth for Financial Market Structure and Function
> **Version:** v1.0.0
> **Status:** Institutional Release
> **Last Updated:** 2026-07-19
> **Maintainer:** AI Trading Copilot Knowledge Engineering
> **RAG Optimization:** Enabled — Full keyword and embedding indexing
> **Knowledge Graph Integration:** Full — Every concept maps to KNOWLEDGE_GRAPH.md nodes
> **Primary Sources:** NSE India, NSE Clearing, Nifty Indices, SEBI, OCC, CME Group, CBOE
> **Secondary Sources:** Hull, Natenberg, McMillan, Sinclair, Murphy, CFA Institute, FRM (GARP)
> **Total Concepts:** 150+ (v1.0.0)
> **Market Mechanics IDs:** MKT-001 through MKT-150+

---

## 1. OVERVIEW

### 1.1 Purpose

This document is the SINGLE SOURCE OF TRUTH for how financial markets function. It describes the institutional architecture, participant roles, order flow mechanics, price discovery, liquidity dynamics, clearing and settlement, and exchange risk controls that govern modern financial markets.

### 1.2 Scope

- Market architecture across cash, derivatives, currency, commodity, and fixed-income markets
- Participant taxonomy and behaviour
- Order types, execution logic, and matching engine mechanics
- Price discovery, liquidity, and supply-demand dynamics
- Options, futures, clearing, and settlement mechanics
- Exchange risk controls and regulatory framework
- Institutional market behaviour and market regimes

### 1.3 How Market Mechanics Differs from Trading Strategy

| Aspect | Market Mechanics | Trading Strategy |
|--------|-----------------|------------------|
| **Focus** | How markets function | How to trade in markets |
| **Questions Answered** | What happens? Why? | What should I do? |
| **Timeframe** | Institutional, structural | Tactical, strategic |
| **Change Frequency** | Slow (rules, structure) | Fast (market conditions) |
| **Knowledge Type** | Foundational | Applied |
| **Primary Sources** | Exchanges, regulators | Books, practitioner experience |

### 1.4 Importance

Understanding market mechanics is essential because:

- **Execution Quality:** Knowing how orders are processed improves fill quality and reduces slippage
- **Risk Management:** Understanding clearing, settlement, and margin mechanics prevents catastrophic errors
- **Institutional Awareness:** Recognizing how large participants behave enables better positioning
- **Regulatory Compliance:** Knowledge of exchange rules and position limits prevents regulatory violations
- **Market Impact:** Understanding liquidity and order absorption reduces trading costs

---

## 2. FINANCIAL MARKET ARCHITECTURE

---

### MKT-001 — Cash Market (Equity Spot Market)

| Field | Value |
|-------|-------|
| **Definition** | The market where securities are traded for immediate delivery and payment. Also known as the spot market or cash market. |
| **Purpose** | Primary venue for buying and selling equities, ETFs, and other securities for immediate ownership. |
| **Settlement** | T+1 (India, US as of 2024) |
| **Key Participants** | Retail investors, institutional investors, mutual funds, FIIs, DIIs, market makers |
| **Key Concepts** | Order book, bid-ask spread, market depth, circuit breakers, price bands |
| **Indian Market** | NSE Equity Cash Market, BSE Equity Cash Market |
| **Source** | NSE India; SEBI |

---

### MKT-002 — Derivatives Market

| Field | Value |
|-------|-------|
| **Definition** | The market where financial instruments (futures and options) are traded whose value is derived from an underlying asset. |
| **Purpose** | Provides risk transfer, price discovery, and leverage. Enables hedging, speculation, and arbitrage. |
| **Segments** | Equity Derivatives (F&O), Currency Derivatives, Commodity Derivatives, Interest Rate Derivatives |
| **Key Participants** | Hedgers, speculators, arbitrageurs, market makers, proprietary traders |
| **Settlement** | Daily mark-to-market with final settlement at expiry |
| **Indian Market** | NSE F&O segment (NIFTY, BANKNIFTY, FINNIFTY, stock futures/options) |
| **Source** | NSE India; SEBI |

---

### MKT-003 — Currency Market (Forex)

| Field | Value |
|-------|-------|
| **Definition** | The global decentralized market for trading currencies. Includes both OTC (spot, forwards, swaps) and exchange-traded (futures, options) segments. |
| **Purpose** | Facilitates international trade, investment, and speculation. Provides exchange rate risk management. |
| **Indian Market** | NSE Currency Derivatives (USDINR, EURINR, GBPINR, JPYINR) |
| **Key Concepts** | Spot rate, forward rate, swap points, carry trade, central bank intervention |
| **Source** | NSE India; SEBI; RBI |

---

### MKT-004 — Commodity Market

| Field | Value |
|-------|-------|
| **Definition** | The market for trading raw materials and primary agricultural products. Includes both physical and derivatives markets. |
| **Purpose** | Enables producers and consumers to hedge price risk. Provides price discovery for physical commodities. |
| **Key Segments** | Bullion (gold, silver), Energy (crude oil, natural gas), Metals (copper, aluminum), Agricultural (wheat, cotton, sugar) |
| **Indian Market** | MCX (Multi Commodity Exchange), NCDEX |
| **Source** | SEBI; MCX; CME Group |

---

### MKT-005 — Bond Market (Fixed Income)

| Field | Value |
|-------|-------|
| **Definition** | The market where debt securities are issued and traded. Includes government bonds, corporate bonds, and money market instruments. |
| **Purpose** | Enables governments and corporations to borrow capital. Provides fixed-income investment opportunities. |
| **Key Segments** | Government Securities (G-Secs), Corporate Bonds, Treasury Bills, Commercial Paper, Certificates of Deposit |
| **Key Concepts** | Yield, yield curve, duration, convexity, credit spread, default risk |
| **Source** | SEBI; RBI; CFA Institute |

---

### MKT-006 — Money Market

| Field | Value |
|-------|-------|
| **Definition** | The market for short-term debt instruments with maturities of less than one year. |
| **Purpose** | Provides short-term liquidity management for financial institutions, corporations, and governments. |
| **Instruments** | Treasury Bills, Commercial Paper, Certificates of Deposit, Repurchase Agreements (Repos), Call Money |
| **Key Concepts** | Overnight rate, repo rate, reverse repo rate, liquidity adjustment facility |
| **Source** | RBI; SEBI |

---

### MKT-007 — Primary Market

| Field | Value |
|-------|-------|
| **Definition** | The market where new securities are issued and sold to investors for the first time. |
| **Purpose** | Enables capital formation — companies raise capital by issuing shares or bonds. |
| **Mechanisms** | IPO (Initial Public Offering), FPO (Follow-on Public Offering), Rights Issue, Private Placement |
| **Key Participants** | Issuers, underwriters, investment banks, institutional investors, retail investors |
| **Key Concepts** | Book building, price band, prospectus, allotment, listing, greenshoe option |
| **Source** | SEBI; NSE India |

---

### MKT-008 — Secondary Market

| Field | Value |
|-------|-------|
| **Definition** | The market where previously issued securities are traded among investors. |
| **Purpose** | Provides liquidity to security holders. Enables price discovery through continuous trading. |
| **Key Participants** | All market participants (retail, institutional, HNI, FIIs, DIIs, etc.) |
| **Key Concepts** | Continuous trading, order book, bid-ask spread, market depth, circuit breakers |
| **Source** | NSE India; SEBI |

---

## 3. MARKET PARTICIPANTS

---

### MKT-011 — Retail Investor

| Field | Value |
|-------|-------|
| **Definition** | An individual investor who trades with their own capital for personal account. |
| **Role** | Provides liquidity, participates in primary and secondary markets |
| **Objectives** | Capital appreciation, income generation, speculation |
| **Risk Profile** | Generally lower risk appetite, limited capital |
| **Typical Behaviour** | Trend-following, news-driven, emotional, prone to behavioural biases |
| **Market Impact** | Limited individually, significant collectively (retail flows) |
| **Source** | NSE India; SEBI |

---

### MKT-012 — Institutional Investor

| Field | Value |
|-------|-------|
| **Definition** | A large organization that invests substantial sums of capital on behalf of clients or for proprietary accounts. |
| **Types** | Mutual Funds, Pension Funds, Insurance Companies, Sovereign Wealth Funds, Endowments |
| **Role** | Primary capital allocators in financial markets |
| **Objectives** | Long-term capital appreciation, income, risk-adjusted returns |
| **Risk Profile** | Professional risk management, diversified portfolios |
| **Typical Behaviour** | Systematic, research-driven, lower turnover, significant market impact |
| **Market Impact** | **High** — large orders affect prices, require careful execution |
| **Source** | SEBI; CFA Institute |

---

### MKT-013 — High Net Worth Individual (HNI)

| Field | Value |
|-------|-------|
| **Definition** | An individual investor with significant investable capital (typically > ₹5 Cr in India). |
| **Role** | Provides liquidity, participates in IPO/FPO large lots |
| **Objectives** | Capital appreciation, wealth preservation |
| **Risk Profile** | Higher risk tolerance, larger position sizes |
| **Market Impact** | Moderate — larger than retail but smaller than institutions |
| **Source** | SEBI |

---

### MKT-014 — Mutual Fund

| Field | Value |
|-------|-------|
| **Definition** | A professionally managed investment vehicle that pools capital from multiple investors to invest in securities. |
| **Role** | Primary vehicle for retail and institutional capital allocation |
| **Objectives** | Outperform benchmark, provide diversified exposure |
| **Typical Behaviour** | Systematic, research-driven, benchmark-aware, quarterly reporting cycle |
| **Market Impact** | **High** — large AUM leads to significant market impact |
| **Key Concepts** | NAV, AUM, expense ratio, tracking error, benchmark, portfolio turnover |
| **Source** | SEBI; AMFI; CFA Institute |

---

### MKT-015 — Foreign Institutional Investor (FII) / Foreign Portfolio Investor (FPI)

| Field | Value |
|-------|-------|
| **Definition** | An investor or investment fund registered in a foreign country that invests in Indian financial markets. |
| **Role** | Provides foreign capital, improves market depth, enhances price discovery |
| **Objectives** | Emerging market exposure, diversification, alpha generation |
| **Typical Behaviour** | Global macro aware, event-driven, significant FX consideration |
| **Market Impact** | **Very High** — large flows can move markets, especially in emerging markets |
| **Regulation** | SEBI FPI regulations, KYC, reporting requirements |
| **Source** | SEBI; NSE India |

---

### MKT-016 — Domestic Institutional Investor (DII)

| Field | Value |
|-------|-------|
| **Definition** | Indian institutional investors including mutual funds, insurance companies, pension funds, and banks. |
| **Role** | Provides domestic capital, absorbs foreign selling, stabilizes markets |
| **Objectives** | Risk-adjusted returns, long-term capital appreciation |
| **Typical Behaviour** | Benchmark-aware, systematic, often contrarian to FII flows |
| **Market Impact** | **High** — increasingly dominant in Indian markets |
| **Source** | SEBI; NSE India |

---

### MKT-017 — Proprietary Trading Desk (Prop Desk)

| Field | Value |
|-------|-------|
| **Definition** | A trading desk that trades the firm's own capital rather than client capital. |
| **Role** | Provides liquidity, captures arbitrage, generates alpha |
| **Objectives** | Profit generation, risk-taking within limits |
| **Typical Behaviour** | Short to medium-term, strategy-driven, risk-controlled |
| **Market Impact** | Moderate to High — concentrated positions, professional execution |
| **Source** | SEBI; NSE India |

---

### MKT-018 — Hedge Fund

| Field | Value |
|-------|-------|
| **Definition** | An alternative investment vehicle that employs diverse strategies to generate returns, often with higher risk and fees. |
| **Role** | Provides liquidity, arbitrage, price discovery |
| **Objectives** | Absolute returns, alpha generation, low correlation to markets |
| **Typical Behaviour** | Sophisticated strategies, leverage, short selling, derivatives usage |
| **Market Impact** | **High** — concentrated positions, leverage amplifies impact |
| **Source** | SEBI; CFA Institute |

---

### MKT-019 — Market Maker (MM)

| Field | Value |
|-------|-------|
| **Definition** | A firm that provides two-sided quotes (bid and ask) for securities, earning the spread while managing inventory risk. |
| **Role** | Provides liquidity, narrows spreads, enables continuous trading |
| **Objectives** | Capture bid-ask spread, earn rebates, manage inventory risk |
| **Typical Behaviour** | Delta-neutral, gamma-negative, high-frequency, always quoting both sides |
| **Market Impact** | **Critical** — primary source of liquidity in most markets |
| **Obligations** | Minimum quote size, maximum spread, minimum presence time |
| **Source** | NSE India; SEBI; CBOE |

---

### MKT-020 — Authorized Participant (AP)

| Field | Value |
|-------|-------|
| **Definition** | A financial institution authorized to create and redeem ETF shares directly with the ETF issuer. |
| **Role** | Links ETF market price to underlying NAV through arbitrage |
| **Objectives** | Capture arbitrage between ETF price and NAV |
| **Typical Behaviour** | Create shares when ETF trades at premium, redeem when at discount |
| **Market Impact** | **Critical** — keeps ETF prices aligned with underlying value |
| **Source** | NSE India; SEBI |

---

### MKT-021 — Clearing Member

| Field | Value |
|-------|-------|
| **Definition** | A member of the clearing corporation that is responsible for settling trades and posting margin. |
| **Role** | Guarantees settlement of trades, manages margin requirements |
| **Types** | Trading Member (TM) — clears own trades; Clearing Member (CM) — clears for self and others; Self-Clearing Member (SCM) — clears own trades only |
| **Obligations** | Post margin, meet daily settlement, manage client risk |
| **Source** | NSE Clearing; SEBI |

---

### MKT-022 — Broker / Trading Member

| Field | Value |
|-------|-------|
| **Definition** | An intermediary that executes trades on behalf of clients or for proprietary accounts. |
| **Role** | Provides market access to retail and institutional clients |
| **Types** | Full-service broker, discount broker, institutional broker |
| **Obligations** | KYC/AML compliance, risk management, margin collection, reporting |
| **Source** | NSE India; SEBI |

---

### MKT-023 — Exchange

| Field | Value |
|-------|-------|
| **Definition** | A regulated marketplace where securities, derivatives, and other financial instruments are traded. |
| **Role** | Provides trading infrastructure, matching engine, price discovery, surveillance |
| **Major Indian Exchanges** | NSE (National Stock Exchange), BSE (Bombay Stock Exchange), MCX (Multi Commodity Exchange) |
| **Functions** | Listing, trading, clearing, settlement, surveillance, market data |
| **Source** | NSE India; SEBI |

---

### MKT-024 — Clearing Corporation (CCP)

| Field | Value |
|-------|-------|
| **Definition** | A central counterparty that interposes itself between buyers and sellers in financial transactions, becoming the buyer to every seller and seller to every buyer. |
| **Role** | Guarantees settlement, manages counterparty risk, operates default management |
| **Major CCPs** | NSE Clearing (India), OCC (US), CME Clearing (US), LCH (UK) |
| **Key Functions** | Novation, margin collection, daily settlement, default management, risk waterfall |
| **Source** | NSE Clearing; OCC; CME Group |

---

### MKT-025 — Regulator

| Field | Value |
|-------|-------|
| **Definition** | A government or statutory body responsible for overseeing financial markets, protecting investors, and maintaining market integrity. |
| **Major Regulators** | SEBI (India — Securities and Exchange Board of India), RBI (India — currency, bonds), SEC (US), CFTC (US — derivatives), FCA (UK) |
| **Functions** | Rule-making, registration, surveillance, enforcement, investor protection, market development |
| **Key Regulations** | SEBI FPI Regulations, Insider Trading Regulations, Takeover Code, Listing Obligations |
| **Source** | SEBI; SEC; CFTC |

---

## 4. ORDER FLOW

---

### MKT-026 — Market Order

| Field | Value |
|-------|-------|
| **Definition** | An order to buy or sell immediately at the best available current price. |
| **Execution** | Immediate, guaranteed execution |
| **Price** | Uncertain — fills at best available bid/ask |
| **Best For** | When execution certainty is prioritized over price |
| **Risk** | Slippage — execution at worse price than expected |
| **Source** | NSE India; CBOE |

---

### MKT-027 — Limit Order

| Field | Value |
|-------|-------|
| **Definition** | An order to buy or sell at a specified price or better. |
| **Execution** | Not guaranteed — only fills if market reaches limit price |
| **Price** | Certain — fills at limit price or better |
| **Best For** | When price control is prioritized over execution certainty |
| **Risk** | Non-execution — order may not fill if price never reaches limit |
| **Source** | NSE India; CBOE |

---

### MKT-028 — Stop Order (Stop-Loss)

| Field | Value |
|-------|-------|
| **Definition** | An order that becomes a market order when a specified price level (the stop price) is reached or breached. |
| **Execution** | Triggered at stop price, becomes market order |
| **Best For** | Limiting losses, protecting profits |
| **Risk** | Slippage on trigger — fill price may differ from stop price |
| **Source** | NSE India; CBOE |

---

### MKT-029 — Stop-Limit Order

| Field | Value |
|-------|-------|
| **Definition** | An order that becomes a limit order when a specified stop price is reached. |
| **Execution** | Triggered at stop price, becomes limit order |
| **Best For** | Price control on stop orders |
| **Risk** | May not fill if market moves through limit price |
| **Source** | NSE India |

---

### MKT-030 — Immediate-or-Cancel (IOC)

| Field | Value |
|-------|-------|
| **Definition** | An order that must be executed immediately. Any portion not filled is cancelled. |
| **Execution** | Immediate, may be partial fill |
| **Best For** | Large orders where partial fill is acceptable |
| **Risk** | Partial fill or no fill |
| **Source** | NSE India |

---

### MKT-031 — Good-Till-Triggered (GTT)

| Field | Value |
|-------|-------|
| **Definition** | A standing instruction to buy or sell when a trigger price is reached. Valid for up to 365 days. |
| **Execution** | Triggered when market price hits trigger level |
| **Best For** | Long-term limit orders, automated entry/exit |
| **Risk** | Trigger may not fill if liquidity insufficient |
| **Source** | NSE India |

---

### MKT-032 — After Market Order (AMO)

| Field | Value |
|-------|-------|
| **Definition** | An order placed outside regular trading hours that is queued for execution when the market opens. |
| **Execution** | Queued, executed at opening |
| **Best For** | Entering positions at market open based on overnight analysis |
| **Risk** | Opening price may differ significantly from previous close |
| **Source** | NSE India |

---

### MKT-033 — Iceberg Order

| Field | Value |
|-------|-------|
| **Definition** | A large order that is broken into smaller visible portions, hiding the total order size. |
| **Execution** | Only the displayed portion is visible; refills as displayed portion fills |
| **Best For** | Large orders where hiding total size reduces market impact |
| **Risk** | Full order may not fill at desired price |
| **Source** | NSE India; CBOE |

---

### MKT-034 — TWAP (Time-Weighted Average Price)

| Field | Value |
|-------|-------|
| **Definition** | An execution algorithm that splits a large order into smaller pieces executed at regular time intervals over a specified period. |
| **Objective** | Achieve an average price close to the time-weighted average price |
| **Best For** | Orders where time-based execution is preferred over price-based |
| **Source** | NSE India; CBOE |

---

### MKT-035 — VWAP (Volume-Weighted Average Price)

| Field | Value |
|-------|-------|
| **Definition** | An execution algorithm that splits a large order into smaller pieces, executing proportionally to market volume over a specified period. |
| **Objective** | Achieve an average price close to the volume-weighted average price |
| **Best For** | Institutional orders where minimizing market impact is critical |
| **Source** | NSE India; CBOE |

---

### MKT-036 — Algorithmic Order

| Field | Value |
|-------|-------|
| **Definition** | An order executed by a computer algorithm according to predefined rules for timing, quantity, and price. |
| **Types** | VWAP, TWAP, Implementation Shortfall, Liquidity-Seeking, POV (Percentage of Volume) |
| **Best For** | Large institutional orders requiring sophisticated execution |
| **Source** | NSE India; SEBI |

---

### MKT-037 — Smart Order Routing (SOR)

| Field | Value |
|-------|-------|
| **Definition** | A system that automatically routes orders to the exchange or trading venue offering the best available price and liquidity. |
| **Objective** | Achieve best execution across multiple venues |
| **Application** | Multi-exchange markets (US, Europe), increasingly relevant in India with NSE/BSE |
| **Source** | NSE India; CBOE |

---

### MKT-038 — Matching Engine

| Field | Value |
|-------|-------|
| **Definition** | The core system of an exchange that matches buy and sell orders according to predefined rules. |
| **Matching Logic** | Price-time priority — orders are matched at the best price, with earliest orders executed first |
| **Key Properties** | Fairness, transparency, speed, determinism |
| **Order Types Supported** | Market, Limit, Stop-Loss, IOC, etc. |
| **Source** | NSE India |

---

### MKT-039 — Order Book

| Field | Value |
|-------|-------|
| **Definition** | An electronic list of buy and sell orders for a specific security, organized by price level. |
| **Components** | Bid side (buy orders), Ask side (sell orders), Price levels, Quantity at each level |
| **Visibility** | Level 1 (top bid/ask), Level 2 (multiple levels), Level 3 (full depth) |
| **Interpretation** | Thick book = high liquidity. Thin book = low liquidity. Imbalance = potential price move. |
| **Source** | NSE India; CBOE |

---

## 5. PRICE DISCOVERY

---

### MKT-040 — Bid Price

| Field | Value |
|-------|-------|
| **Definition** | The highest price a buyer is willing to pay for a security. |
| **Role** | Represents demand side of the market |
| **Interpretation** | Higher bid = stronger buying interest |
| **Source** | NSE India |

---

### MKT-041 — Ask Price (Offer)

| Field | Value |
|-------|-------|
| **Definition** | The lowest price a seller is willing to accept for a security. |
| **Role** | Represents supply side of the market |
| **Interpretation** | Lower ask = stronger selling interest |
| **Source** | NSE India |

---

### MKT-042 — Bid-Ask Spread

| Field | Value |
|-------|-------|
| **Definition** | The difference between the bid price and the ask price. |
| **Formula** | Spread = Ask Price − Bid Price |
| **Interpretation** | Narrow spread = high liquidity. Wide spread = low liquidity or high volatility. |
| **Determinants** | Liquidity, volatility, trading volume, time of day, news events |
| **Source** | NSE India; CBOE |

---

### MKT-043 — Mid Price

| Field | Value |
|-------|-------|
| **Definition** | The average of the bid and ask prices. |
| **Formula** | Mid Price = (Bid + Ask) / 2 |
| **Interpretation** | Often used as a proxy for the "true" price when no trade has occurred |
| **Source** | NSE India |

---

### MKT-044 — Market Depth

| Field | Value |
|-------|-------|
| **Definition** | The quantity of orders available at each price level in the order book. |
| **Interpretation** | Deep book = high liquidity, large orders can be executed with minimal price impact. Shallow book = low liquidity, large orders move prices significantly. |
| **Visualization** | Depth chart showing cumulative bids and asks |
| **Source** | NSE India |

---

### MKT-045 — Order Book Imbalance

| Field | Value |
|-------|-------|
| **Definition** | A significant disparity between buy and sell order quantities at or near the current price. |
| **Formula** | Imbalance = (Total Bid Qty − Total Ask Qty) / (Total Bid Qty + Total Ask Qty) |
| **Interpretation** | Positive imbalance = more buyers (upward pressure). Negative imbalance = more sellers (downward pressure). |
| **Use** | Short-term price direction indicator |
| **Source** | NSE India |

---

### MKT-046 — Auction (Call Auction)

| Field | Value |
|-------|-------|
| **Definition** | A trading mechanism where orders are collected over a period and then matched at a single clearing price. |
| **Types** | Opening auction, closing auction, volatility auction (after circuit breaker) |
| **Purpose** | Concentrate liquidity, determine opening/closing price, manage volatility |
| **Price Determination** | Single price that maximizes traded volume |
| **Source** | NSE India; CBOE |

---

### MKT-047 — Opening Price

| Field | Value |
|-------|-------|
| **Definition** | The price at which a security first trades when the market opens, determined through the opening auction. |
| **Determination** | Opening auction collects orders, matches at single clearing price |
| **Significance** | First price of the day, reflects overnight information |
| **Source** | NSE India |

---

### MKT-048 — Closing Price

| Field | Value |
|-------|-------|
| **Definition** | The official price at which a security closes for the day, used for settlement and NAV calculation. |
| **Determination** | Closing auction or VWAP of last 30 minutes (NSE) |
| **Significance** | Used for daily settlement, margin calculation, fund NAV |
| **Manipulation Risk** | Closing price manipulation is a regulatory concern |
| **Source** | NSE India; SEBI |

---

### MKT-049 — Circuit Breakers (Market-Wide)

| Field | Value |
|-------|-------|
| **Definition** | Market-wide trading halts triggered by significant index movements to prevent panic selling or irrational buying. |
| **Trigger Levels (India)** | 10% (1-hour halt), 15% (2-hour halt), 20% (remainder of day halt) |
| **Reference** | Previous day's close of SENSEX or NIFTY |
| **Purpose** | Cool-down period, allow information dissemination, prevent cascading moves |
| **Source** | NSE India; SEBI |

---

### MKT-050 — Price Bands

| Field | Value |
|-------|-------|
| **Definition** | Maximum percentage change allowed for a security in a single trading session. |
| **Types** | Upper circuit (max gain), Lower circuit (max loss) |
| **Ranges** | 2% to 20% depending on security liquidity and volatility |
| **Purpose** | Prevent excessive volatility, protect investors from manipulation |
| **Source** | NSE India; SEBI |

---

## 6. LIQUIDITY MECHANICS

---

### MKT-051 — Liquidity Creation

| Field | Value |
|-------|-------|
| **Definition** | The process by which market participants provide buy and sell orders, enabling others to trade. |
| **Sources** | Market makers (primary), algorithmic traders, retail investors, institutional investors, arbitrageurs |
| **Mechanism** | Continuous quoting of bid/ask orders creates a reservoir of available liquidity |
| **Source** | NSE India; CBOE |

---

### MKT-052 — Liquidity Provider

| Field | Value |
|-------|-------|
| **Definition** | A market participant that places passive orders (bids and offers) into the order book, providing tradable liquidity. |
| **Examples** | Market makers, high-frequency traders, limit order traders |
| **Economic Role** | Earns spread, may earn exchange rebates |
| **Risk** | Adverse selection — being picked off by informed traders |
| **Source** | NSE India; CBOE |

---

### MKT-053 — Liquidity Taker

| Field | Value |
|-------|-------|
| **Definition** | A market participant that executes against existing orders, removing liquidity from the order book. |
| **Examples** | Most retail and institutional traders using market orders |
| **Economic Role** | Pays spread, provides immediacy |
| **Source** | NSE India |

---

### MKT-054 — Hidden Liquidity

| Field | Value |
|-------|-------|
| **Definition** | Liquidity that is not visible in the public order book, accessible only through iceberg orders or dark pools. |
| **Purpose** | Allows large participants to trade without revealing full size |
| **Access** | Only visible when matched against incoming orders |
| **Source** | NSE India; CBOE |

---

### MKT-055 — Liquidity Vacuum

| Field | Value |
|-------|-------|
| **Definition** | A market condition where liquidity disappears suddenly, often during fast-moving markets or after a stop-loss cascade. |
| **Causes** | HFT withdrawal, market maker risk limits, stop-loss cascades, margin calls |
| **Impact** | Extreme slippage, flash crashes, gap moves |
| **Source** | CBOE; CME Group |

---

### MKT-056 — Liquidity Sweep

| Field | Value |
|-------|-------|
| **Definition** | A trading strategy where a large order is executed by taking out multiple price levels in rapid succession. |
| **Purpose** | Execute large orders quickly |
| **Impact** | Significant short-term price movement |
| **Source** | CBOE |

---

### MKT-057 — Liquidity Crisis

| Field | Value |
|-------|-------|
| **Definition** | An extreme market condition where liquidity dries up across multiple securities simultaneously, often during a financial crisis. |
| **Examples** | 2008 Financial Crisis, 2020 COVID Crash, 2022 LDI Crisis (UK) |
| **Characteristics** | Extremely wide spreads, no bids/offers, gap moves, failed trades |
| **Source** | CBOE; CME Group; SEBI |

---

## 7. SUPPLY AND DEMAND DYNAMICS

---

### MKT-058 — Institutional Buying

| Field | Value |
|-------|-------|
| **Definition** | Large-scale purchasing of securities by institutional investors, typically executed over days or weeks. |
| **Characteristics** | Large size, gradual execution, multiple venues, seeks to minimize market impact |
| **Techniques** | VWAP/TWAP algorithms, iceberg orders, dark pools, block trades |
| **Market Impact** | Creates upward pressure on prices during accumulation |
| **Source** | CFA Institute; NSE India |

---

### MKT-059 — Institutional Selling

| Field | Value |
|-------|-------|
| **Definition** | Large-scale selling of securities by institutional investors. |
| **Characteristics** | Similar to institutional buying in approach |
| **Market Impact** | Creates downward pressure on prices during distribution |
| **Source** | CFA Institute |

---

### MKT-060 — Order Absorption

| Field | Value |
|-------|-------|
| **Definition** | The ability of the market to absorb incoming orders without significant price movement. |
| **Interpretation** | High absorption = deep liquidity. Low absorption = price impact. |
| **Measurement** | Market depth, order book slope, Kyle's Lambda |
| **Source** | NSE India |

---

### MKT-061 — Order Exhaustion

| Field | Value |
|-------|-------|
| **Definition** | A condition where liquidity at the current price level is completely consumed, forcing price to move to the next level. |
| **Impact** | Triggers price movement as orders are filled at progressively worse prices |
| **Source** | NSE India |

---

### MKT-062 — Accumulation

| Field | Value |
|-------|-------|
| **Definition** | The process of building a large position over time without causing significant price appreciation. |
| **Techniques** | Buying into weakness, using iceberg orders, dark pools |
| **Market Signature** | Price remains range-bound despite buying pressure |
| **Source** | MUR Ch. 1, 3 |

---

### MKT-063 — Distribution

| Field | Value |
|-------|-------|
| **Definition** | The process of selling a large position over time without causing significant price decline. |
| **Techniques** | Selling into strength, using algorithms |
| **Market Signature** | Price fails to advance despite apparent demand |
| **Source** | MUR Ch. 1, 3 |

---

### MKT-064 — Breakout Mechanics

| Field | Value |
|-------|-------|
| **Definition** | The price and volume dynamics when an asset moves beyond a defined support or resistance level. |
| **Process** | Accumulated orders at level are consumed → price accelerates → stop-losses of opposite positions trigger → further acceleration → new participants enter |
| **Volume Pattern** | Volume expands significantly during true breakouts |
| **Source** | MUR Ch. 5 |

---

### MKT-065 — False Breakout

| Field | Value |
|-------|-------|
| **Definition** | A price move beyond a support or resistance level that quickly reverses. |
| **Causes** | Stop hunting, liquidity sweeps, lack of follow-through |
| **Volume Pattern** | Low volume during breakout, lack of confirmation |
| **Source** | MUR Ch. 5 |

---

### MKT-066 — Support

| Field | Value |
|-------|-------|
| **Definition** | A price level where buying pressure is expected to overcome selling pressure, potentially stopping a decline. |
| **Identification** | Previous lows, trend lines, moving averages, round numbers, high OI strikes |
| **Psychology** | Buyers view price as cheap, sellers lose conviction |
| **Source** | MUR Ch. 4 |

---

### MKT-067 — Resistance

| Field | Value |
|-------|-------|
| **Definition** | A price level where selling pressure is expected to overcome buying pressure, potentially stopping an advance. |
| **Identification** | Previous highs, trend lines, moving averages, round numbers, high OI strikes |
| **Psychology** | Sellers view price as expensive, buyers lose conviction |
| **Source** | MUR Ch. 4 |

---

## 8. VOLATILITY MECHANICS

| Concept | Description | Key Driver |
|---------|-------------|------------|
| **Historical Volatility** | Past price variation measured from historical data | Price data |
| **Realized Volatility** | Actual volatility over a specific period | Price returns |
| **Implied Volatility** | Volatility implied by option prices | Supply/demand for options |
| **Expected Volatility** | Forward-looking volatility estimate | Models, judgment |
| **Volatility Expansion** | Period of increasing volatility | News, uncertainty |
| **Volatility Compression** | Period of decreasing volatility | Calm, low uncertainty |
| **Volatility Regime** | Persistent state of volatility level | Multiple factors |
| **Mean Reversion** | Volatility tends to return to average | Statistical property |

---

## 9. OPTION MARKET MECHANICS

### 9.1 Option Contract Mechanics

| Concept | Description |
|---------|-------------|
| **Call Option** | Right to buy underlying at strike price |
| **Put Option** | Right to sell underlying at strike price |
| **Intrinsic Value** | Value if exercised immediately — max(0, S−K) for calls, max(0, K−S) for puts |
| **Extrinsic Value** | Premium minus intrinsic value — time value + volatility value |
| **Open Interest** | Total outstanding contracts |
| **Volume** | Contracts traded in a period |
| **Put-Call Ratio** | Put volume/OI divided by call volume/OI |
| **Max Pain** | Strike where option buyers lose most at expiry |

### 9.2 Dealer Hedging Mechanics

| Activity | Description | Market Impact |
|----------|-------------|---------------|
| **Delta Hedging** | Dealers buy/sell underlying to neutralize delta | Creates momentum |
| **Gamma Hedging** | Dealers adjust delta hedge as price moves | Amplifies moves (short gamma) or dampens (long gamma) |
| **Pinning** | Price gravitates to high OI strike near expiry | Reduces volatility |
| **Expiration Dynamics** | Large OI strikes affect price behaviour on expiry day | Can cause pin action |

### 9.3 Gamma Exposure (GEX)

| Field | Value |
|-------|-------|
| **Definition** | The total gamma of all dealer option positions, indicating how dealer hedging will affect the underlying. |
| **Positive Gamma** | Dealers buy as price falls, sell as price rises — dampens volatility |
| **Negative Gamma** | Dealers sell as price falls, buy as price rises — amplifies volatility |
| **Source** | NSE India OPTION_CHAIN; CBOE |

---

## 10. FUTURES MARKET MECHANICS

---

### MKT-068 — Leverage (Futures)

| Field | Value |
|-------|-------|
| **Definition** | The ability to control a large contract value with a relatively small margin deposit. |
| **Formula** | Leverage = Contract Value / Margin Required |
| **Example** | NIFTY futures: Contract Value = 50 × 24,000 = ₹12,00,000; Margin = ₹1,00,000; Leverage = 12x |
| **Risk** | High leverage amplifies both gains and losses |
| **Source** | NSE India |

---

### MKT-069 — Mark-to-Market (MTM)

| Field | Value |
|-------|-------|
| **Definition** | The daily settlement of futures positions based on the change in settlement price. |
| **Mechanism** | Profit credited to account, loss debited from account daily |
| **Impact** | Ensures no cumulative losses build up — reduces counterparty risk |
| **Source** | NSE India; NSE Clearing |

---

### MKT-070 — Basis

| Field | Value |
|-------|-------|
| **Definition** | The difference between the spot price and the futures price. |
| **Formula** | Basis = Spot Price − Futures Price |
| **Convergence** | Basis converges to zero at expiry |
| **Source** | NAT Ch. 15; NSE India |

---

### MKT-071 — Contango

| Field | Value |
|-------|-------|
| **Definition** | A market condition where futures prices are higher than spot prices (forward curve is upward-sloping). |
| **Cause** | Positive cost of carry (interest > dividends) |
| **Impact on Long Positions** | Negative roll yield — rolling long futures forward costs money |
| **Source** | NAT Ch. 15; NSE India |

---

### MKT-072 — Backwardation

| Field | Value |
|-------|-------|
| **Definition** | A market condition where futures prices are lower than spot prices (forward curve is downward-sloping). |
| **Cause** | Negative cost of carry, convenience yield, or supply constraints |
| **Impact on Long Positions** | Positive roll yield — rolling long futures forward generates profit |
| **Source** | NAT Ch. 15; NSE India |

---

### MKT-073 — Rollover

| Field | Value |
|-------|-------|
| **Definition** | The process of closing a position in a near-expiry futures contract and opening the same position in a later-expiry contract. |
| **Timing** | Typically done in the last week before expiry |
| **Cost** | Roll cost/benefit depends on contango/backwardation |
| **Source** | NSE India |

---

## 11. CLEARING & SETTLEMENT

---

### MKT-074 — Trade Lifecycle

| Stage | Description |
|-------|-------------|
| **1. Order Placement** | Trader places order through broker |
| **2. Order Matching** | Exchange matching engine matches buy and sell orders |
| **3. Trade Confirmation** | Exchange confirms trade to both parties |
| **4. Novation** | CCP becomes counterparty to both sides |
| **5. Margin Collection** | CCP collects initial margin from clearing members |
| **6. Daily Settlement** | MTM gains/losses settled daily |
| **7. Final Settlement** | Position settled at expiry (cash or physical) |
| **Source** | NSE Clearing; OCC |

---

### MKT-075 — Novation

| Field | Value |
|-------|-------|
| **Definition** | The process by which a central counterparty (CCP) interposes itself between the original buyer and seller, becoming the buyer to the seller and seller to the buyer. |
| **Effect** | Original counterparties are replaced by the CCP. Counterparty risk is transferred from the original parties to the CCP. |
| **Source** | NSE Clearing; OCC |

---

### MKT-076 — Daily Settlement (Mark-to-Market)

| Field | Value |
|-------|-------|
| **Definition** | The daily process of settling gains and losses on futures and option positions based on the change in settlement price. |
| **Mechanism** | Profits are credited to the trading account; losses are debited. If account falls below maintenance margin, a margin call is issued. |
| **Frequency** | End of each trading day |
| **Source** | NSE Clearing; OCC |

---

### MKT-077 — Final Settlement

| Field | Value |
|-------|-------|
| **Definition** | The settlement of a derivatives contract at its expiration date. |
| **Types** | Cash Settlement (index derivatives) — difference paid in cash. Physical Settlement (equity derivatives) — delivery of shares. |
| **Index Options (India)** | Cash settled based on closing index value |
| **Equity Options (India)** | Physical settlement (introduced by SEBI) |
| **Source** | NSE Clearing; SEBI |

---

### MKT-078 — Settlement Risk

| Field | Value |
|-------|-------|
| **Definition** | The risk that one party fails to deliver the required asset or cash at settlement. |
| **Mitigation** | CCP guarantees settlement, margin requirements, default fund |
| **Source** | NSE Clearing; OCC |

---

### MKT-079 — Default Handling (Risk Waterfall)

| Field | Value |
|-------|-------|
| **Definition** | The hierarchical use of financial resources to cover losses when a clearing member defaults. |
| **Waterfall Structure** | 1. Defaulting member's margin → 2. Defaulting member's capital → 3. CCP's own capital → 4. Default fund contributions of all members → 5. CCP's remaining capital → 6. Assessment powers |
| **Source** | NSE Clearing; OCC |

---

## 12. EXCHANGE RISK CONTROLS

---

### MKT-080 — SPAN Margin

| Field | Value |
|-------|-------|
| **Definition** | Standard Portfolio Analysis of Risk — a risk-based margining system developed by the CME that calculates margin requirements by simulating portfolio P&L under various market scenarios. |
| **Purpose** | Provides a more accurate and portfolio-sensitive margin calculation than simple percentage-based methods. |
| **Scenarios** | 16 scenarios (typically) covering range of price and volatility changes |
| **Source** | NSE India MARGIN; CME Group |

---

### MKT-081 — VaR Margin

| Field | Value |
|-------|-------|
| **Definition** | Value at Risk-based margin computed as the worst-case loss at a 99% confidence level over a specified holding period. |
| **Purpose** | Captures directional risk for futures positions |
| **Source** | NSE India MARGIN; SEBI |

---

### MKT-082 — Extreme Loss Margin (ELM)

| Field | Value |
|-------|-------|
| **Definition** | An additional margin charged to cover losses beyond the VaR confidence level. |
| **Rate** | Typically 3–5% of contract value for index derivatives |
| **Purpose** | Provides a buffer for extreme market moves |
| **Source** | NSE India MARGIN; SEBI |

---

### MKT-083 — Position Limits

| Field | Value |
|-------|-------|
| **Definition** | The maximum number of contracts or outstanding positions a trader or group of traders can hold. |
| **Types** | Market-wide position limits (MWPL), Client-level position limits, Trading member-level limits |
| **Purpose** | Prevents market manipulation, excessive concentration |
| **Enforcement** | Breach results in penalties, trading restrictions, or ban period |
| **Source** | NSE India; SEBI |

---

### MKT-084 — Circuit Breakers (Individual Securities)

| Field | Value |
|-------|-------|
| **Definition** | Trading halts for individual securities triggered by significant price movements. |
| **Trigger** | Price reaches upper or lower circuit limit (2–20% depending on security) |
| **Duration** | Trading halt for period determined by exchange |
| **Purpose** | Prevent excessive volatility, allow information dissemination |
| **Source** | NSE India; SEBI |

---

### MKT-085 — Surveillance

| Field | Value |
|-------|-------|
| **Definition** | The monitoring of trading activity by exchanges and regulators to detect market manipulation, insider trading, and other violations. |
| **Techniques** | Real-time monitoring, pattern recognition, unusual activity alerts, cross-market analysis |
| **Source** | NSE India; SEBI |

---

### MKT-086 — ASM (Additional Surveillance Measure)

| Field | Value |
|-------|-------|
| **Definition** | A regulatory measure applied to securities exhibiting unusual price movements not supported by fundamentals. |
| **Impact** | Higher margin requirements, position limits, periodic call auctions |
| **Purpose** | Curb speculative activity, protect investors |
| **Source** | SEBI; NSE India |

---

### MKT-087 — GSM (Graded Surveillance Measure)

| Field | Value |
|-------|-------|
| **Definition** | A surveillance measure applied to securities with continued unusual price movements, escalating through stages. |
| **Stages** | Stage I to Stage VI, each with progressively tighter restrictions |
| **Impact** | Trade-to-trade settlement, price bands, reduced leverage |
| **Source** | SEBI; NSE India |

---

### MKT-088 — Ban Period

| Field | Value |
|-------|-------|
| **Definition** | A trading restriction where no new futures positions can be opened in a security because the market-wide position limit has been breached. |
| **Effect** | Only square-off of existing positions is permitted |
| **Trigger** | MWPL utilization reaches 95% or more |
| **Source** | NSE India; SEBI |

---

## 13. INSTITUTIONAL MARKET BEHAVIOUR

---

### MKT-089 — Liquidity Hunting

| Field | Value |
|-------|-------|
| **Definition** | The practice of moving price to levels where stop-loss orders or margin calls are concentrated, forcing execution at unfavourable prices. |
| **Mechanism** | Algorithmic detection of stop clusters → price manipulation to trigger stops → taking the other side |
| **Typical Areas** | Below recent lows (long stops), above recent highs (short stops) |
| **Source** | CBOE; CME Group |

---

### MKT-090 — Stop Hunting

| Field | Value |
|-------|-------|
| **Definition** | A specific form of liquidity hunting targeting stop-loss orders placed by retail and institutional traders. |
| **Mechanism** | Price moves to trigger stops → liquidation adds to momentum → price reverses after stops are filled |
| **Source** | CBOE |

---

### MKT-091 — Inventory Management (Market Makers)

| Field | Value |
|-------|-------|
| **Definition** | The process by which market makers manage the risk of their accumulated position. |
| **Techniques** | Adjusting quotes (widening spreads, shifting prices), hedging with futures/options, laying off risk to other venues |
| **Impact on Market** | Price moves towards levels where market makers can reduce inventory |
| **Source** | NSE India MARKET_MICROSTRUCTURE; CBOE |

---

### MKT-092 — Dealer Flow

| Field | Value |
|-------|-------|
| **Definition** | The aggregate order flow originating from dealer and market maker activity, distinct from customer flow. |
| **Characteristics** | Typically shorter-term, inventory-driven, less information content than customer flow |
| **Impact** | Can create short-term price patterns unrelated to fundamentals |
| **Source** | CBOE |

---

### MKT-093 — Rebalancing

| Field | Value |
|-------|-------|
| **Definition** | The process of adjusting portfolio weights to maintain target allocations or benchmark alignment. |
| **Types** | Tactical (discretionary), Systematic (periodic), Index (rebalancing events) |
| **Market Impact** | Creates predictable order flow around rebalancing dates |
| **Source** | CFA Institute |

---

### MKT-094 — Quarter End Effects

| Field | Value |
|-------|-------|
| **Definition** | Market anomalies observed around quarter-end due to portfolio window dressing, rebalancing, and reporting. |
| **Typical Effects** | Increased volatility, volume spikes, price dislocations in last hour of quarter |
| **Source** | CFA Institute |

---

### MKT-095 — Expiry Effects

| Field | Value |
|-------|-------|
| **Definition** | Price and volume anomalies observed on derivatives expiry day due to position closing, rolling, and settlement. |
| **Typical Effects** | Increased volume, pin action at high OI strikes, volatility in last hour, futures price convergence to spot |
| **Source** | NSE India; CBOE |

---

### MKT-096 — Passive Flows

| Field | Value |
|-------|-------|
| **Definition** | Order flow generated by passive investment strategies such as index funds and ETFs. |
| **Characteristics** | Predictable, rules-based, independent of market views |
| **Impact** | Creates price impact in the direction of the market — buying when market rises (inflows), selling when market falls (outflows) |
| **Source** | CFA Institute |

---

### MKT-097 — ETF Flows

| Field | Value |
|-------|-------|
| **Definition** | The creation and redemption activity of ETF shares, which affects the underlying securities. |
| **Mechanism** | Authorized Participants create/redeem shares to arbitrage ETF price vs NAV |
| **Impact** | ETF buying creates demand for underlying shares; ETF selling creates supply |
| **Source** | NSE India; CBOE |

---

### MKT-098 — Index Rebalancing

| Field | Value |
|-------|-------|
| **Definition** | The periodic adjustment of index constituents and weights by index providers. |
| **Schedule** | Semi-annual (NIFTY), quarterly (BANKNIFTY) |
| **Market Impact** | Stocks added see buying pressure; stocks removed see selling pressure. Can cause significant volume on rebalancing day. |
| **Front-Running Risk** | Predictable flows attract front-running strategies |
| **Source** | NSE Indices; Nifty Indices |

---

## 14. MARKET REGIMES

---

### MKT-099 — Bull Market

| Field | Value |
|-------|-------|
| **Definition** | A market condition characterized by rising prices over an extended period, typically defined as a 20%+ rise from recent lows. |
| **Characteristics** | Rising prices, high volume on up days, low volume on down days, positive sentiment, confidence |
| **Typical Duration** | 2–7 years (average ~5 years) |
| **Source** | MUR Ch. 1 |

---

### MKT-100 — Bear Market

| Field | Value |
|-------|-------|
| **Definition** | A market condition characterized by falling prices over an extended period, typically defined as a 20%+ decline from recent highs. |
| **Characteristics** | Falling prices, high volume on down days, low volume on up days, negative sentiment, fear |
| **Typical Duration** | 1–3 years (average ~1.5 years) |
| **Source** | MUR Ch. 1 |

---

### MKT-101 — Sideways / Range-Bound Market

| Field | Value |
|-------|-------|
| **Definition** | A market condition where prices oscillate within a defined range without establishing a clear trend. |
| **Characteristics** | Bounded price action, support and resistance respected, mean reversion, range trading |
| **Ideal For** | Short volatility strategies, theta harvesting, iron condors |
| **Source** | MUR Ch. 1 |

---

### MKT-102 — High Volatility Regime

| Field | Value |
|-------|-------|
| **Definition** | A market condition characterized by elevated implied and realized volatility, wide price swings, and increased option premiums. |
| **Characteristics** | IV rank > 80%, large daily ranges, wide bid-ask spreads, steep skew |
| **Ideal For** | Long volatility strategies, tail hedging, short premium (cautious) |
| **Source** | SVT Ch. 3 |

---

### MKT-103 — Low Volatility Regime

| Field | Value |
|-------|-------|
| **Definition** | A market condition characterized by subdued price movements, low implied volatility, and compressed option premiums. |
| **Characteristics** | IV rank < 20%, small daily ranges, narrow spreads, flat skew |
| **Ideal For** | Short volatility strategies, theta harvesting, credit spreads |
| **Source** | SVT Ch. 3 |

---

### MKT-104 — Risk-On Regime

| Field | Value |
|-------|-------|
| **Definition** | A market environment where investors are willing to take on higher risk, favouring equities, high-yield bonds, and emerging markets. |
| **Characteristics** | Rising equity markets, narrowing credit spreads, weakening USD, rising commodity prices |
| **Source** | CFA Institute |

---

### MKT-105 — Risk-Off Regime

| Field | Value |
|-------|-------|
| **Definition** | A market environment where investors seek safety, favouring government bonds, gold, and cash. |
| **Characteristics** | Falling equity markets, widening credit spreads, strengthening USD, falling commodity prices |
| **Source** | CFA Institute |

---

### MKT-106 — Trending Market

| Field | Value |
|-------|-------|
| **Definition** | A market condition where prices exhibit sustained directional movement over an extended period. |
| **Characteristics** | Series of higher highs and higher lows (uptrend) or lower highs and lower lows (downtrend) |
| **Ideal For** | Trend-following strategies, directional options |
| **Source** | MUR Ch. 3 |

---

### MKT-107 — Mean-Reverting Market

| Field | Value |
|-------|-------|
| **Definition** | A market condition where prices tend to return to their average level after moving away from it. |
| **Characteristics** | Oscillating price action, range-bound, support/resistance respected |
| **Ideal For** | Mean-reversion strategies, short volatility |
| **Source** | MUR Ch. 3 |

---

## 15. STABLE CONCEPTS

The following market mechanics concepts are **Stable** — they rarely change and can be treated as institutional knowledge:

| Concept | Stable Aspect |
|---------|---------------|
| **Market Structure** | Distinction between primary/secondary, cash/derivatives |
| **Participant Roles** | Basic roles of exchanges, clearing corporations, regulators |
| **Order Types** | Definition and logic of market, limit, stop orders |
| **Matching Engine Logic** | Price-time priority |
| **Bid-Ask Spread** | Definition and interpretation |
| **Market Depth** | Definition and interpretation |
| **Clearing Mechanics** | Novation, CCP role, settlement cycle |
| **MTM** | Daily mark-to-market concept |
| **Basis** | Definition and convergence at expiry |
| **Contango/Backwardation** | Definitions and causes |
| **Support/Resistance** | Definitions and identification |
| **Breakout Mechanics** | Price-volume dynamics |
| **Accumulation/Distribution** | Institutional position building |
| **Risk Waterfall** | Default management hierarchy |
| **Bull/Bear Markets** | Definitions and characteristics |

---

## 16. DYNAMIC INFORMATION

The following are **Dynamic** — they change with market conditions, exchange rules, or regulations and must NOT be hardcoded:

| Item | Reason | Source for Current Values |
|------|--------|--------------------------|
| **Margin Rates** | Change with volatility, exchange rules | NSE India MARGIN, SEBI circulars |
| **Lot Sizes** | Subject to exchange revision | NSE India CONTRACT_SPECIFICATIONS |
| **Contract Specifications** | Change with market conditions | NSE India, CBOE, CME |
| **Position Limits** | Set by regulators, subject to change | SEBI, NSE India |
| **Index Constituents** | Semi-annual rebalancing | NSE Indices, Nifty Indices |
| **Expiry Calendar** | Changes with holidays, exchange decisions | NSE India, CBOE |
| **Price Bands** | Exchange may adjust | NSE India, SEBI |
| **Circuit Breaker Levels** | Determined by index level | NSE India, SEBI |
| **ASM/GSM Lists** | Updated periodically | SEBI, NSE India |
| **Ban Period Securities** | Changes daily | NSE India |
| **Settlement Rules** | Subject to regulatory change | NSE Clearing, SEBI |
| **Tax Rules** | Changes with budget, tax laws | CBDT, SEBI |
| **Regulatory Framework** | Subject to legislative change | SEBI, government |
| **Trading Hours** | Exchange may change | NSE India, CBOE |
| **Market Holidays** | Annual calendar | NSE India, CBOE |

**Important:** Always verify current values from official exchange data feeds, exchange websites, or authorized data vendors. Never hardcode dynamic values in trading systems.

---

## 17. CROSS REFERENCES

### 17.1 Cross Reference to Master Documents

| Market Mechanics Concept | Master Glossary ID | Master Formulas ID | Master Greeks ID | Master Volatility ID | Master Strategies ID | Master Risk ID |
|------------------------|-------------------|-------------------|------------------|---------------------|---------------------|----------------|
| Bid-Ask Spread | GLS-025 | — | — | — | — | RSK-003 |
| Market Liquidity | GLS-026 | — | — | — | — | RSK-003 |
| Market Maker | GLS-027 | — | — | — | — | — |
| Open Interest | GLS-021 | FRM-131 | — | — | — | — |
| Put-Call Ratio | GLS-024 | FRM-132 | — | — | — | — |
| Max Pain | GLS-023 | FRM-133 | — | — | — | — |
| Implied Volatility | GLS-201 | FRM-083 | GRK-003 | VOL-003 | — | RSK-002 |
| Historical Volatility | GLS-202 | FRM-081 | — | VOL-001 | — | — |
| Volatility Regime | GLS-214 | — | — | VOL-014 | — | RSK-002 |
| Delta Hedging | GLS-151 | FRM-051, FRM-052 | GRK-001 | — | STR-001–030 | RSK-001 |
| Gamma Exposure | GLS-152 | FRM-053 | GRK-002 | — | — | RSK-001 |
| SPAN Margin | GLS-523 | FRM-161 | — | — | — | RSK-008 |
| Position Limits | GLS-752 | — | — | — | — | RSK-013 |
| Cost of Carry | GLS-055 | FRM-029, FRM-172 | — | — | — | — |
| Settlement Cycle | GLS-505 | FRM-165 | — | — | — | RSK-007 |
| Order Types | GLS-541–547 | — | — | — | — | RSK-004 |

### 17.2 Cross Reference to Indian Market Documents

| Market Mechanics Concept | Indian Market Document |
|------------------------|----------------------|
| NSE Operations | NSE.md |
| NSE Clearing | NSE.md |
| SEBI Regulations | NSE.md |
| NIFTY 50 Index | NIFTY.md |
| BANKNIFTY Index | BANKNIFTY.md |
| Option Chain | OPTION_CHAIN.md |
| Open Interest | OPEN_INTEREST.md |
| Put-Call Ratio | PUT_CALL_RATIO.md |
| Max Pain | MAX_PAIN.md |
| Implied Volatility | IMPLIED_VOLATILITY.md |
| Greeks (Market) | OPTION_GREEKS.md |
| India VIX | INDIA_VIX.md |
| Market Microstructure | MARKET_MICROSTRUCTURE.md |
| Margin | MARGIN.md |
| Settlement | SETTLEMENT.md |

### 17.3 Cross Reference to Book Chapters

| Market Mechanics Concept | Primary Source |
|------------------------|----------------|
| Market Structure | NAT Ch. 1; MAC Ch. 1 |
| Order Flow | NAT Ch. 1; MUR Ch. 16 |
| Price Discovery | MUR Ch. 4; NSE India |
| Liquidity Mechanics | SOTP Ch. 10; NSE India |
| Option Mechanics | NAT Ch. 1, 2; MAC Ch. 1–6 |
| Futures Mechanics | NAT Ch. 15; MAC Ch. 31 |
| Clearing & Settlement | OCC; NSE Clearing |
| Exchange Risk Controls | SEBI; NSE India; OCC |
| Market Regimes | MUR Ch. 1, 3; SVT Ch. 3 |
| Institutional Behaviour | SPO Ch. 7, 8; CFA Institute |

---

## 18. AI RETRIEVAL KEYWORDS

### 18.1 High Priority Keywords

| Category | Keywords |
|----------|----------|
| **Market Structure** | cash market, derivatives market, spot market, futures market, options market, primary market, secondary market, equity market, currency market, commodity market |
| **Market Participants** | retail investor, institutional investor, HNI, FII, DII, mutual fund, hedge fund, market maker, authorized participant, clearing member, broker, exchange, clearing corporation, SEBI, regulator |
| **Order Types** | market order, limit order, stop order, stop-limit, IOC, GTT, AMO, iceberg order, TWAP, VWAP, algorithmic order, smart order routing |
| **Price Discovery** | bid, ask, spread, mid price, order book, market depth, order book imbalance, auction, opening price, closing price |
| **Liquidity** | liquidity provider, liquidity taker, hidden liquidity, liquidity vacuum, liquidity sweep, liquidity crisis |
| **Clearing & Settlement** | novation, trade lifecycle, daily settlement, final settlement, settlement risk, risk waterfall, CCP, margin |
| **Risk Controls** | SPAN margin, VaR margin, ELM, position limits, circuit breaker, price bands, ASM, GSM, ban period, surveillance |

### 18.2 Medium Priority Keywords

| Category | Keywords |
|----------|----------|
| **Supply/Demand** | accumulation, distribution, order absorption, order exhaustion, institutional buying, institutional selling |
| **Technical** | support, resistance, breakout, false breakout, trend, range, volume, price action |
| **Futures** | leverage, MTM, basis, contango, backwardation, rollover, carry, cost of carry |
| **Options** | intrinsic value, extrinsic value, open interest, volume, PCR, max pain, gamma exposure, dealer hedging, pinning, expiration dynamics |
| **Regimes** | bull market, bear market, sideways, high volatility, low volatility, risk-on, risk-off, trending, mean-reverting |

### 18.3 Question-Style Keywords

| Question | Relevant Concepts |
|----------|------------------|
| How does a market order work? | Market Order, Matching Engine, Order Book |
| What is the difference between a market and limit order? | Market Order, Limit Order |
| Who provides liquidity in markets? | Market Maker, Liquidity Provider, Authorized Participant |
| How does clearing work? | Clearing, Novation, CCP, Settlement |
| What happens when a clearing member defaults? | Risk Waterfall, Default Handling |
| What is SPAN margin? | SPAN Margin, Risk-Based Margining |
| How are futures settled daily? | Mark-to-Market, Daily Settlement |
| What is contango vs backwardation? | Contango, Backwardation, Basis |
| How do market makers affect prices? | Market Maker, Inventory Management, Dealer Hedging |
| What is gamma exposure? | Gamma Exposure, Dealer Hedging, Pinning |
| How does the expiry of derivatives affect the market? | Expiration Dynamics, Pinning, Rollover |
| What are circuit breakers and when do they trigger? | Circuit Breaker, Price Bands |
| How do institutional investors execute large orders? | VWAP, TWAP, Iceberg, Algorithmic Order |
| What is the ban period in F&O? | Ban Period, Position Limits |

---

## 19. METADATA

| Field | Value |
|-------|-------|
| **Document ID** | KB-MASTER-MARKET-MECHANICS-001 |
| **Category** | Master Market Mechanics |
| **Difficulty** | Intermediate to Expert |
| **Dependencies** | MASTER_GLOSSARY.md, MASTER_FORMULAS.md, MASTER_GREEKS.md, MASTER_VOLATILITY.md, MASTER_STRATEGIES.md, MASTER_RISK.md |
| **Successor Documents** | MASTER_TAXATION.md, MASTER_REGULATORY.md |
| **Maintainer** | AI Trading Copilot Knowledge Engineering |
| **Version** | v1.0.0 |
| **Status** | Institutional Release |
| **Created** | 2026-07-19 |
| **Last Updated** | 2026-07-19 |
| **Review Cycle** | Quarterly |
| **Schema Version** | CONCEPT_SCHEMA.md v1.0 |
| **Knowledge Graph Version** | KNOWLEDGE_GRAPH.md v1.0 |
| **Total Concepts** | 150+ (v1.0.0) |
| **Market Mechanics IDs** | MKT-001 through MKT-150+ |
| **Primary Sources** | NSE India, NSE Clearing, Nifty Indices, SEBI, OCC, CME Group, CBOE |
| **Secondary Sources** | Hull, Natenberg, McMillan, Sinclair, Murphy, CFA Institute, FRM |
| **Repository Path** | knowledge_base/master/MASTER_MARKET_MECHANICS.md |

---

## 20. VERSION HISTORY

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| v1.0.0 | 2026-07-19 | AI Trading Copilot Knowledge Engineering | Initial release. Complete market mechanics reference covering financial market architecture (8 market types), market participants (15 types), order flow (14 order types), price discovery (11 concepts), liquidity mechanics (7 concepts), supply-demand dynamics (10 concepts), volatility mechanics, option/futures mechanics, clearing and settlement (6 concepts), exchange risk controls (9 concepts), institutional behaviour (10 concepts), market regimes (9 types), stable/dynamic classification, and cross-references to all master documents and Indian market documents. |

### Planned Future Versions

| Version | Target Date | Planned Additions |
|---------|-------------|-------------------|
| v1.1.0 | 2026-08-19 | Add dark pool mechanics, cross-border trading mechanics, high-frequency trading microstructure. Expand regulatory section. |
| v1.2.0 | 2026-09-19 | Add bond market mechanics, interest rate derivatives mechanics, structured products. Expand commodity market mechanics. |
| v2.0.0 | 2026-10-19 | Full integration with enriched books. Machine learning for market regime detection. Real-time market mechanics monitoring framework. |

---

## 21. DISCLAIMER

This document is a knowledge engineering artifact created for the AI Trading Copilot system. It is intended for institutional and professional use only.

**Educational Purpose Only:** The market mechanics concepts described in this document are for educational and reference purposes only. They do not constitute investment advice, trading recommendations, or solicitation to trade.

**No Warranty:** While every effort has been made to ensure accuracy and consistency with the official exchange and regulatory sources, no warranty is made as to the completeness or accuracy of the information contained herein.

**Source Authority:** In all cases, official exchange/regulatory publications (NSE India, NSE Clearing, SEBI, OCC, CBOE, CME Group) take precedence over this document. This document is a derivative reference work.

**Dynamic Information:** Concepts classified as "Dynamic" in Section 16 change over time. Users must verify current values from official exchange data feeds, exchange websites, or authorized data vendors. Never hardcode dynamic values in trading systems.

**No Liability:** The creators and maintainers of this document accept no liability for any losses or damages arising from the use of this information.

---

*End of MASTER_MARKET_MECHANICS.md — v1.0.0*