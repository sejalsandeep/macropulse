# Model risk register
## R001: FX exposure may be misread
Issue: transcript prints INR, arithmetic indicates USD
Evidence: Annual report p.298 (consolidated): net USD exposure Rs 842,961 mn, about USD 8.9 bn at 94.65 (30 Mar 2026)
Hedges: treatment in the Rs 900 crore figure not confirmed
Status: currency confirmed; hedge treatment open
To verify: exchange rate on RBI website
Cross-check: INR 842,961 million / 94.65
= USD 8.906 billion.

Implied sensitivity: INR 890.6 crore
per INR 1 depreciation.

This broadly supports management's
INR 900 crore estimate.

Hedge treatment remains unresolved.
Direct RBI/FBIL rate verification pending.
### Fuel Procurement Mix Uncertainty

Risk: Exact domestic and international fuel
purchase shares have not been verified.

Impact: Estimated fuel sensitivities may
differ from actual company exposure.

Mitigation: Test multiple procurement
expense weights rather than relying on
a single assumption.

Confidence: Low

Status: Open
### Fuel Pass-through Uncertainty

Risk: Historical yield growth cannot be
attributed exclusively to fuel cost recovery.

Impact: Using historical yield growth to
forecast fuel recovery may overestimate
future profitability.

Mitigation: Test 0%, 50% and 100%
fuel cost recovery scenarios.

Demand response must be modelled separately.

Confidence: Low

Status: Open
### Passenger Demand Elasticity Risk

Risk: IndiGo-specific demand elasticity has not
been independently estimated.

Base assumption: -0.5

Impact: Incorrect elasticity assumptions can
materially change projected revenue and PBT.

Mitigation: Test multiple elasticity values
through the interactive dashboard.

Status: Open
Confidence: Low
### Integrated FX Exposure Risk

Historical FX sensitivity may not reflect
current net liabilities or hedging positions.

Combined operating and accounting impacts
assume no exposure overlap.

Confidence: Low
Status: Open
## Liquidity Model Risk

The model uses historical cash flow averages and
simplified incremental cash conversion assumptions.

Deferred supplier payments are not tracked across
future quarters.

Recurring stress assumptions may overstate or
understate actual liquidity deterioration.

Mitigation: disclose assumptions, test alternative
scenarios and validate against future results.