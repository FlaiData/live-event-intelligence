# Run the sample tour

All identities, coordinates, observations and cash flows in this directory are fictional. The example contains three scheduled stops, one candidate, four historical seasons of a touring production in two markets, an announced return, a cancellation and six paid-count snapshots.

From the repository root, generate [the decision brief](sample-analysis.md).

```sh
python3 scripts/analyze.py --input examples --as-of 2028-03-01
```

Before analysis, the plan lists three stops in date order. Management sees a potential fourth stop and asks whether another production will return. After analysis, the report distinguishes a published overlap from an unpublished return scenario, identifies a shorter sequence conditional on moving two dates and shows the downside cost of adding the fourth market. One successful historical holdout provides a check on timing. It tells us very little about forecast accuracy on another tour.

## Replace the fixtures

Copy the three CSV headers into a separate input directory. Use ISO dates, numeric values without separators, UTF-8 and one currency per run. CSV columns may appear in any order. Provide header-only sales or competition files when records are unavailable. No network access or account is needed. This tool accepts normalized rows; a researcher must verify the original sources.

| Table | Unit of analysis | Fields |
| --- | --- | --- |
| markets.csv | One current plan per city and performance | city, role (scheduled or candidate), show_date, latitude, longitude, capacity (sellable paid seats), demand_low/base/high (total final paid count scenarios before capacity limits), net_price (ticket yield after fees and tax), variable_cost per paid ticket, fixed_cost per performance, currency, observed, source |
| sales.csv | One verified paid count per show and observation date | city and show_date together identify the performance, observed, paid (cumulative net of refunds), source |
| competitors.csv | One production, city, event date and observation date | production, city, event_date, status, observed, source |

A source is a stable citation, published page or authorized report identifier. Keep the locator and access date together. Keep buyer-level data and credentials outside the input. Use source IDs beginning with `fixture-` only for synthetic data. The eight competition statuses are Confirmed, Announced, Coming Soon, Predicted, Potential, Cancelled, Postponed and Unknown. For a completed performance, use Confirmed only with retrospective evidence that it occurred. Calendar dates listed before a show do not establish attendance or completion.

The as-of cutoff discards later observations before comparison. Provide the plan revision that was current at that cutoff. The calendar retains the latest status per production, market and event date. Record old postponed dates separately from the new date. This version covers one comparable production run per market per year and uses an open tour with a fixed opening market. Date orders after the opening slot are hypothetical. A series spanning a year boundary, multiple tours in one year or a venue change needs analyst review. The 14-day overlap window and recurrence tolerance are illustrative screening choices.

For live forecasts, replace demand inputs with intervals supported by comparable shows at the same days-to-show, and document any expected refunds. A scenario below the current paid count implies net returns. Track separate rows outside this calculator for timed performances, price tiers, currency conversions and forecasts with refunds. Inputs are aggregate only. Source access and licensing remain with the operator.
