# Phase 7 Model Validation Plan

## Admission posture

The Model Manifest Registry admits one reference manifest:
`P7-MODEL-REFERENCE-001` version 1.0.0. It permits Black-Scholes-Merton
European option price/Greeks, bounded implied-volatility inversion, and
close-to-close annualised realised volatility. `production_approval` is false.

## Executed reference checks

| Area | Independent reference or invariant | Expected behavior |
|---|---|---|
| Call Greeks | Frozen numerical price, delta, gamma, theta, vega and rho | Match within declared tolerances |
| Put Greeks | Independent values plus sign/unit assertions | Correct sign and scale |
| Position scaling | Unit values times quantity and contract multiplier | Exact disclosed scaling |
| Implied volatility | No-arbitrage bounds, convergence and pricing residual | Converge in bounds or abstain |
| Realised volatility | Frozen close-to-close fixture, 252-day annualisation | `0.3262314251417765` |
| Expiry edge | Non-positive time to expiry | Abstain; do not emit misleading Greeks |
| Replay-time convention | Model inputs derive from simulated time | No wall-clock contamination |

The frozen values are independent constants; the validation does not generate
expected results by calling the implementation under test. Diagnostics include
method identity, convergence, residuals, time convention, scale and failures.

## Failure and abstention policy

Unknown model IDs/versions, inadmissible option styles, invalid inputs,
no-arbitrage bound violations, solver non-convergence, missing term/skew inputs,
or expiry-edge ambiguity must produce a typed failure or abstention. A fallback
method is not invented.

## Production entry evidence still required

- Independent quantitative-model review and signed approval.
- Wider grids across moneyness, tenor, rates, carry, volatility and edge cases.
- Explicit term/skew surface governance and calibrated market-source evidence.
- Validated exchange calendars, corporate actions and day-count conventions.
- Performance, numerical-stability and change-control evidence.

The Phase 7 result validates a deterministic reference implementation for
simulation; it is not a production-model certification.
