# Synthetic demonstration: touring decision brief

Observed through 2028-03-01. Currency: USD.

## Historical intelligence

Only retrospectively confirmed performances feed the annual series. Each production and market contributes its first qualifying visit in each calendar year.

| Production | City | Date | Status | Observed | Source |
| --- | --- | --- | --- | --- | --- |
| Paper Lantern | Harbor Vale | 2024-03-18 | Confirmed | 2024-03-19 | fixture-archive-01 |
| Paper Lantern | Juniper Bay | 2024-03-25 | Confirmed | 2024-03-26 | fixture-archive-05 |
| Paper Lantern | Harbor Vale | 2025-03-20 | Confirmed | 2025-03-21 | fixture-archive-02 |
| Paper Lantern | Juniper Bay | 2025-03-27 | Confirmed | 2025-03-28 | fixture-archive-06 |
| Paper Lantern | Harbor Vale | 2026-03-17 | Confirmed | 2026-03-18 | fixture-archive-03 |
| Paper Lantern | Juniper Bay | 2026-03-24 | Confirmed | 2026-03-25 | fixture-archive-07 |
| Paper Lantern | Harbor Vale | 2027-03-19 | Confirmed | 2027-03-20 | fixture-archive-04 |
| Paper Lantern | Juniper Bay | 2027-03-26 | Confirmed | 2027-03-27 | fixture-archive-08 |

### Reconstructed competitor routes

Within each calendar year, sort the first confirmed visit to each market for the same production. Summarize adjacent observations up to 45 days apart. A missing stop, year boundary, repeat engagement or split cast can change the inferred order. Same-day ties have no direction.

| Production | From | To | Seasons | Median days | Range days | Sources |
| --- | --- | --- | --- | --- | --- | --- |
| Paper Lantern | Harbor Vale | Juniper Bay | 2024, 2025, 2026, 2027 | 7 | 7 to 7 | fixture-archive-01, fixture-archive-05, fixture-archive-02, fixture-archive-06, fixture-archive-03, fixture-archive-07, fixture-archive-04, fixture-archive-08 |

## Current intelligence: paid ticket pace

Latest two net paid snapshots for the same show. Negative pace can reflect refunds or corrections. Inventory availability does not establish paid sales.

| City | Period | Net paid | Sell-through | Tickets/day | Sources |
| --- | --- | --- | --- | --- | --- |
| Elm Crossing | 2028-02-20 / 2028-03-01 | 88 | 14.7% | -0.20 | fixture-sales-05, fixture-sales-06 |
| Harbor Vale | 2028-02-20 / 2028-03-01 | 180 | 36.0% | +7.00 | fixture-sales-01, fixture-sales-02 |
| Juniper Bay | 2028-02-20 / 2028-03-01 | 310 | 77.5% | +11.00 | fixture-sales-03, fixture-sales-04 |

### Paid demand if recent pace continues

Apply the latest observed slope through show day and cap at zero and sellable capacity. This timing scenario extrapolates signed net changes, so refunds can reduce the projected total. Source IDs and observation periods are in the pace table. Confidence is low when the sale phase changes.

| City | Anchor | Show date | Projected final paid | Required tickets/day to break even |
| --- | --- | --- | --- | --- |
| Elm Crossing | 2028-03-01 | 2028-03-26 | 83 | 7.64 |
| Harbor Vale | 2028-03-01 | 2028-03-20 | 313 | 4.53 |
| Juniper Bay | 2028-03-01 | 2028-03-23 | 400 | 0.00 |

## Future intelligence: competition calendar

| Production | City | Date | Status | Observed | Source |
| --- | --- | --- | --- | --- | --- |
| Paper Lantern | Juniper Bay | 2028-03-25 | Announced | 2028-02-19 | fixture-calendar-01 |
| Citrine Revue | Elm Crossing | 2028-03-27 | Cancelled | 2028-02-01 | fixture-calendar-02 |

### Competitor recurrence forecast

Median elapsed days between visits; window is the largest historical interval deviation, with a seven-day floor. Rolling holdouts use earlier years only. Historical event rows above identify the sources. Sparse series support low confidence; coverage gaps and production changes can invalidate a return.

| Production | City | Window | Visits | Holdout hits/trials | Scenario |
| --- | --- | --- | --- | --- | --- |
| Paper Lantern | Harbor Vale | 2028-03-13 to 2028-03-27 | 4 | 1/1 | Predicted |
| Paper Lantern | Juniper Bay | 2028-03-20 to 2028-04-03 | 4 | 1/1 | Resolved by calendar |

### Route timing cross-check

Shift a published neighboring date by the median historical lag when at least three observed seasons support the leg. Report it only inside the independently forecast return window. The implied date is an unconfirmed timing scenario derived from the same tour history, with low confidence. A changed route direction would invalidate it.

| Production | City | Return window | Published neighbor | Neighbor date | Implied date | Neighbor source | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Paper Lantern | Harbor Vale | 2028-03-13 to 2028-03-27 | Juniper Bay | 2028-03-25 | 2028-03-18 | fixture-calendar-01 | Predicted |

### Competition risk matrix

Same-city comparable events within 14 days either side. Density describes the supplied sample. Missing listings leave coverage unknown.

| City | Proposed date | Published | Predicted | Exposure | Evidence |
| --- | --- | --- | --- | --- | --- |
| Harbor Vale | 2028-03-20 | 0 | 1 | Possible overlap | fixture-archive-01, fixture-archive-02, fixture-archive-03, fixture-archive-04 |
| Juniper Bay | 2028-03-23 | 1 | 0 | Published overlap | fixture-calendar-01 |
| Elm Crossing | 2028-03-26 | 0 | 0 | Coverage unknown | No observed matches |
| Copper Reach | 2028-03-29 | 0 | 0 | Coverage unknown | No observed matches |

### Market opportunity ranking

Ranked by capacity-capped base contribution in a common currency. Evaluate overlap separately. This ranking omits portfolio cannibalization and travel costs.

| Rank | City | Role | Base contribution | Competition | Input |
| --- | --- | --- | --- | --- | --- |
| 1 | Juniper Bay | scheduled | 4,400.00 | Published overlap | fixture-plan-02 |
| 2 | Harbor Vale | scheduled | 4,300.00 | Possible overlap | fixture-plan-01 |
| 3 | Copper Reach | candidate | 3,980.00 | Coverage unknown | fixture-plan-04 |
| 4 | Elm Crossing | scheduled | -1,080.00 | Coverage unknown | fixture-plan-03 |

Candidate proximity: Copper Reach is 51 km from its nearest scheduled stop. Check postcode overlap before treating nearby demand as incremental.

### Tour route optimization

Fixed opening market; remaining date slots flexible.

| Current order km | Shortest open path km | Proposed order |
| --- | --- | --- |
| 373.9 | 217.6 | Harbor Vale → Elm Crossing → Juniper Bay |

Distances are great-circle lower bounds. Obtain road times, load-in windows, rest requirements and date holds before rerouting. Financial inputs assume the original dates.

### Revenue and venue capacity scenarios

Demand bounds are operator assumptions. Net ticket revenue equals capped attendance times net ticket price. Show contribution deducts variable and fixed costs. Excludes tour-level overhead.

| City | Case | Paid tickets | Net ticket revenue | Show contribution | Break-even tickets | Input |
| --- | --- | --- | --- | --- | --- | --- |
| Harbor Vale | low | 260 | 10,400.00 | -180.00 | 266 | fixture-plan-01 |
| Harbor Vale | base | 400 | 16,000.00 | 4,300.00 | 266 | fixture-plan-01 |
| Harbor Vale | high | 500 | 20,000.00 | 7,500.00 | 266 | fixture-plan-01 |
| Juniper Bay | low | 300 | 13,500.00 | 800.00 | 278 | fixture-plan-02 |
| Juniper Bay | base | 400 | 18,000.00 | 4,400.00 | 278 | fixture-plan-02 |
| Juniper Bay | high | 400 | 18,000.00 | 4,400.00 | 278 | fixture-plan-02 |
| Elm Crossing | low | 140 | 5,040.00 | -3,880.00 | 279 | fixture-plan-03 |
| Elm Crossing | base | 240 | 8,640.00 | -1,080.00 | 279 | fixture-plan-03 |
| Elm Crossing | high | 420 | 15,120.00 | 3,960.00 | 279 | fixture-plan-03 |
| Copper Reach | low | 180 | 7,560.00 | -520.00 | 195 | fixture-plan-04 |
| Copper Reach | base | 305 | 12,810.00 | 3,980.00 | 195 | fixture-plan-04 |
| Copper Reach | high | 350 | 14,700.00 | 5,600.00 | 195 | fixture-plan-04 |

## Executive decision table

Conditional booking options for commercial review. Each option requires a feasible venue hold and refreshed net paid counts. Each CHANGE VENUE and INCREASE CAPACITY requires a written substitute quote that raises downside contribution after change costs. For KEEP, revisit when the base case falls below break-even. For candidate holds, require a nonnegative downside and an available date. The booking lead verifies these conditions before committing or releasing a hold.

| City | Decision | Reason | Sources | Confidence and limits |
| --- | --- | --- | --- | --- |
| Harbor Vale | KEEP | Base case covers show costs; monitor pace and competition | fixture-plan-01, fixture-archive-01, fixture-archive-02, fixture-archive-03, fixture-archive-04 | Low: demand and cost assumptions; venue hold unverified |
| Juniper Bay | HOLD FOR MORE DATA | Test audience overlap before changing a held date | fixture-plan-02, fixture-calendar-01 | Low: demand and cost assumptions; venue hold unverified |
| Elm Crossing | CHANGE VENUE | Base case loses money; request a lower-cost venue quote | fixture-plan-03 | Low: demand and cost assumptions; venue hold unverified |
| Copper Reach | HOLD FOR MORE DATA | Downside case loses money | fixture-plan-04 | Low: demand and cost assumptions; venue hold unverified |

Plan assumptions and coordinates were observed on the dates below. Reopen the referenced artifact for verification. Resolve source conflicts and refresh the report before releasing holds.

| City | Source | Observed |
| --- | --- | --- |
| Harbor Vale | fixture-plan-01 | 2028-03-01 |
| Juniper Bay | fixture-plan-02 | 2028-03-01 |
| Elm Crossing | fixture-plan-03 | 2028-03-01 |
| Copper Reach | fixture-plan-04 | 2028-03-01 |
