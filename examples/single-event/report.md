# Single-event decision brief

| Performance | Show date | As of | Currency | Plan source |
| --- | --- | --- | --- | --- |
| Lumen Hall Showcase | 2028-06-23 | 2028-06-01 | USD | fixture-event |

Synthetic demonstration. All identities, counts, prices and scenarios are fictional.

## Date windows

Same-catchment screening within three days either side. Distinct IDs represent distinct events. A published date establishes calendar proximity. Audience overlap and feasibility require verification.

| Option | Venue hold | Move cost | Published | Inferred | Unresolved | Option source |
| --- | --- | --- | --- | --- | --- | --- |
| 2028-06-16 | Available | 1600 | none observed | none observed | none observed | fixture-hold-1 |
| 2028-06-23 | Held | 0 | Solstice Dance Evening (fixture-calendar-1) | none observed | none observed | fixture-hold-2 |
| 2028-07-07 | Unverified | 900 | none observed | Ridge Summer Series (fixture-calendar-2) | none observed | fixture-hold-3 |

## Competitive density by time window

Cumulative counts within each symmetric window use the nearest event endpoint, or zero for an intersecting interval. Each stable event ID counts once per window. Nested columns cannot be summed. Missing listings leave unknown coverage. Counts measure observed competition, independent of lost ticket demand.

| Option | Status | Same day | ±3d | ±7d | ±14d | ±30d | ±60d | ±90d |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2028-06-16 | Published | 0 | 0 | 1 | 1 | 1 | 1 | 1 |
| 2028-06-16 | Inferred | 0 | 0 | 0 | 0 | 1 | 1 | 1 |
| 2028-06-23 | Published | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2028-06-23 | Inferred | 0 | 0 | 0 | 1 | 1 | 1 | 1 |
| 2028-07-07 | Published | 0 | 0 | 0 | 0 | 1 | 1 | 1 |
| 2028-07-07 | Inferred | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

## Paid checkpoints

Exact 24h and 72h checkpoints require timestamped paid snapshots, including the UTC offset. Calendar milestones carry the latest prior dated observation with its age. A final count requires a dated settlement.

| Checkpoint | Date or instant | Observation | Age days | Net paid | Source |
| --- | --- | --- | --- | --- | --- |
| On-sale +24h | 2027-12-02T10:00:00-06:00 | exact | 0 | 6 | fixture-timed-24 |
| On-sale +72h | 2027-12-04T10:00:00-06:00 | exact | 0 | 9 | fixture-timed-72 |
| D+7 | 2027-12-08 | 2027-12-08 | 0 | 20 | fixture-early-3 |
| D+14 | 2027-12-15 | 2027-12-15 | 0 | 30 | fixture-early-4 |
| D+30 | 2027-12-31 | 2027-12-31 | 0 | 36 | fixture-early-5 |
| T−180 | 2027-12-26 | 2027-12-15 | 11 | 30 | fixture-early-4 |
| T−120 | 2028-02-24 | 2027-12-31 | 55 | 36 | fixture-early-5 |
| T−90 | 2028-03-25 | 2028-03-25 | 0 | 50 | fixture-checkpoint-1 |
| T−60 | 2028-04-24 | 2028-04-24 | 0 | 120 | fixture-checkpoint-2 |
| T−30 | 2028-05-24 | 2028-05-24 | 0 | 240 | fixture-checkpoint-3 |
| T−14 | 2028-06-09 | pending |  |  |  |
| T−7 | 2028-06-16 | pending |  |  |  |
| T−3 | 2028-06-20 | pending |  |  |  |
| T−1 | 2028-06-22 | pending |  |  |  |
| T−0 | 2028-06-23 | pending |  |  |  |
| Final settled | 2028-06-23 | pending |  |  |  |

## Sales velocity and acceleration

Pace is signed paid tickets per elapsed day. Acceleration measures the difference in interval rates divided by midpoint separation. Configuration changes and refunds can affect interpretation.

| From | Through | Net change | Paid/day | Paid/day² | Sources |
| --- | --- | --- | --- | --- | --- |
| 2027-12-02 | 2027-12-04 | 3 | 1.50 | unknown | fixture-early-1, fixture-early-2 |
| 2027-12-04 | 2027-12-08 | 11 | 2.75 | 0.417 | fixture-early-2, fixture-early-3 |
| 2027-12-08 | 2027-12-15 | 10 | 1.43 | -0.240 | fixture-early-3, fixture-early-4 |
| 2027-12-15 | 2027-12-31 | 6 | 0.38 | -0.092 | fixture-early-4, fixture-early-5 |
| 2027-12-31 | 2028-03-25 | 14 | 0.16 | -0.004 | fixture-early-5, fixture-checkpoint-1 |
| 2028-03-25 | 2028-04-24 | 70 | 2.33 | 0.038 | fixture-checkpoint-1, fixture-checkpoint-2 |
| 2028-04-24 | 2028-05-24 | 120 | 4.00 | 0.056 | fixture-checkpoint-2, fixture-checkpoint-3 |
| 2028-05-24 | 2028-06-01 | 60 | 7.50 | 0.184 | fixture-checkpoint-3, fixture-checkpoint-4 |

## Ticket tiers and inventory

Paid figures come from the reconciled ledger. Tier price is net ticket yield per paid seat, with one representative yield per tier across settled and remaining inventory.

| Tier | Sellable | Paid | Paid share | Net price | Variable cost | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Stalls | 400 | 205 | 51.2% | 56 | 9 | fixture-tier-1 |
| Circle | 200 | 95 | 47.5% | 38 | 6 | fixture-tier-2 |

Weighted realized net price: 50.30. Net revenue per available seat to date: 25.15. Break-even from the current ledger: 461 total paid (first modeled crossing).
Additional paid/day needed from the latest snapshot: 7.32.

Latest-pace continuation: 465 final paid if the last signed rate persists through show day. A selling-phase change can reverse this estimate.

## Audience geography

Shares use all paid tickets including unclassified tickets. Aggregated ticket geography says little about unique people, motivations or incremental reach.

| Area | Tickets | Share of all paid | Source |
| --- | --- | --- | --- |
| Core catchment | 180 | 60.0% | fixture-purchaser-areas |
| Adjacent catchment | 85 | 28.3% | fixture-purchaser-areas |
| Outside catchment | 20 | 6.7% | fixture-purchaser-areas |
| Unclassified | 15 | 5.0% | fixture-checkpoint-4 |

## Aggregate audience overlap

Use deduplicated buyers from the same eligibility window with a verified intersection. Jaccard share divides shared buyers by the distinct union. Missing intersection data leave overlap unknown.

| Cohort A | Cohort B | Buyers A | Buyers B | Shared | Union | Jaccard | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Core opt-in cohort | Partner member cohort | 140 | 82 | 22 | 200 | 11.0% | fixture-consented-overlap |

## Channel efficiency

Compare matched windows and attribution settings. One purchase can appear in multiple channels. Positive measured lift is needed for incremental cost per ticket. Negative lift remains visible.

| Channel | Period | Spend | CPM | CPC | Attributed tickets | Attributed CPA | Lift tickets | Incremental CPA | Lift basis | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Paid search | 2028-05-18 / 2028-05-31 | 420 | 17.50 | 0.70 | 35 | 12.00 | 20 | 21.00 | Matched geographic holdout, estimate | fixture-channel-search |
| Paid social | 2028-05-18 / 2028-05-31 | 600 | 10.00 | 0.67 | 50 | 12.00 | unknown | unknown | unmeasured | fixture-channel-social |

## Financial scenarios

Fill unsold tiers in proportion to their remaining capacity, rounding whole tickets by largest remainder. Use operator demand assumptions, deduct per-ticket costs and performance fixed costs. Package-level costs are outside this estimate.

| Case | Uncapped demand | Paid | Net ticket revenue | Variable costs | Fixed costs | Contribution | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Conservative | 380 | 380 | 19066.00 | 3051.00 | 19400.00 | -3385.00 | fixture-event |
| Base | 510 | 510 | 25536.00 | 4086.00 | 19400.00 | 2050.00 | fixture-event |
| Optimistic | 690 | 600 | 30000.00 | 4800.00 | 19400.00 | 5800.00 | fixture-event |

## Pricing alternatives

Only future demand and future sale prices change. The multiplier is a supplied scenario assumption. Existing paid tickets retain their original tier yield.

| Alternative | Price change | Remaining demand factor | Final paid | Revenue | Contribution | Delta vs base | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Keep remaining prices | 0 | 1 | 510 | 25536.00 | 2050.00 | +0.00 | fixture-price-assumptions |
| Raise remaining prices | 5 | 0.88 | 485 | 25205.00 | 1920.00 | -130.00 | fixture-price-assumptions |
| Reduce remaining prices | -4 | 1.14 | 539 | 26006.00 | 2292.00 | +242.00 | fixture-price-assumptions |

## Second performance

Hold first-show demand at its base case, remove diverted unsold tickets, and recompute tier mix. Compare combined contribution with the first show alone. Verify the second venue hold, crew cost and incremental demand before booking.

| Case | Second paid | Diverted | Second standalone | Lost first contribution | Portfolio delta | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Conservative | 145 | 70 | 110.00 | 2930.00 | -2820.00 | fixture-second-assumption |
| Base | 230 | 75 | 3340.00 | 3135.00 | +205.00 | fixture-second-assumption |
| Optimistic | 300 | 70 | 6000.00 | 2930.00 | +3070.00 | fixture-second-assumption |

## Booking decisions

Money is reported in USD. Changes require a verified hold. Review thresholds depend on the supplied assumptions.

| Recommendation | Supporting evidence and observation | Expected impact | Financial impact | Risk | Confidence | Data limitations | Alternatives | Owner and review |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| HOLD | fixture-event (2028-06-01) | Retain configuration while checking 461 total paid threshold. | -3,385.00 conservative contribution | Remaining demand could fall short | Low | Venue hold and costs require verification | CHANGE VENUE if a cheaper feasible room improves downside | Booking lead by 2028-06-09 or earlier hold expiry |
| HOLD | fixture-second-assumption (2028-06-01) | Evaluate a second show after diversion and hold verification. | -2,820.00 to 3,070.00 incremental | First-show substitution could erase upside | Low | Diversion and incremental costs assumed | Keep one show if verified incremental contribution is negative | Booking lead by 2028-06-09 or earlier hold expiry |
