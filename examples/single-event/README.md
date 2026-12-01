# One performance, three booking decisions

Use an isolated aggregate file to compare a held date, a change to remaining ticket prices and a possible second performance. The [JSON input](event.json) and [generated report](report.md) are synthetic.

```sh
python3 scripts/event.py --input examples/single-event --as-of 2028-06-01
```

The calculator reads a UTF-8 file named `event.json` from the chosen directory and writes Markdown to standard output. Each row has a source locator and an ISO observation date. Set the as-of date to filter observations available by then. Keep one event, one reporting currency and one local calendar. Use an aggregate authorized ledger. The calculator requires no network access.

| Input key | What to provide |
| --- | --- |
| event | Event name, date, currency, performance fixed cost and ordered Conservative, Base and Optimistic total final paid-demand assumptions. Optionally set onsale_at to an ISO timestamp with a UTC offset and timezone to the local IANA time zone. Include committed marketing spend in fixed cost if the model should deduct it. |
| tiers | One row per price tier, with sellable capacity, net paid count, representative net price after fees and taxes, and variable cost per ticket. One price applies across existing and projected tickets at that tier. |
| sales | Cumulative net paid snapshots. Latest snapshot and tier counts must agree in both date and total. Negative interval changes are valid. Each scenario retains tickets already sold. |
| timed_sales | Optional exact cumulative paid counts at timestamped instants. Include a timezone offset in at. Date-only snapshots cannot establish exact first 24 or 72 hours. |
| dates | Optional proposed local dates, hold status, and incremental move cost. Use Held, Available, Unverified or Unavailable. A quoted move cost is displayed independently of the show economics. |
| calendar | Optional same-catchment event revisions with stable ID, name, earliest/latest date, evidence status, observation date and source. An ID can represent a published event or an explicitly forecast event window. Retain the same ID for revisions. |
| audience | Optional mutually exclusive aggregate geographic categories counted in paid tickets as of the latest sales snapshot. Unclassified tickets stay in the denominator. |
| overlap | Optional aggregate distinct buyer counts for two deduplicated cohorts with matching eligibility. Use a verified shared buyer count or null. |
| channels | Optional channel name, measurement start/end, spend, impressions, clicks and attributed tickets. Supply a measured incremental ticket estimate and method only when available. Keep unknown values null. |
| pricing | Optional signed price change per future ticket and assumed multiplier on remaining base demand. To model elasticity, derive multipliers externally and document the evidence in the source locator. |
| second | Optional demand, sellable capacity, diverted unsold tickets from the main event, net price, variable cost and incremental fixed costs for each second-performance scenario. The first performance stays at its base demand before diversion. |
| settlements | Optional dated final settlement revisions with reconciled paid attendance, net revenue, total variable cost and total fixed cost. A settlement dated before the performance is invalid. |

For a comparable-sales study, preselect similar events by genre, capacity, sale phase and currency, normalize paid counts by sellable capacity, and compare figures at equivalent days-to-show. The calculator's checkpoints describe one event. They do not estimate multipliers from unrelated sales curves. For multiple shows or multiple currencies, analyze each coherent ledger separately before aggregating.

In the demonstration, both acquisition channels report a 12 USD attributed cost per ticket. Only the search campaign has a holdout estimate, at 21 USD per incremental ticket. A standalone second-show base contribution of 3,340 USD shrinks to 205 USD after accounting for displaced first-show buyers. These results depend on the stated assumptions.


## Evaluate the settled performance

```sh
python3 scripts/event.py --input examples/single-event --as-of 2028-06-25
```

At this cutoff the fixture includes a settlement observed June 24. It records 472 paid and 254 USD contribution, 1,796 USD below the original base case. At the June 1 cutoff it remains unavailable. For usable variance analysis, keep the original plan and tier model frozen, then supply the settlement separately. The difference of 172 tickets since the June 1 ledger is a period change. Investigate unexplained differences against a sales snapshot from the same closing date.

Date screening counts same-day and ±3, ±7, ±14, ±30, ±60 and ±90-day exposures separately by evidence status. Verify local holidays, venue access, transport, school calendars and other feasibility inputs through the date module. The nested counts reflect only the supplied event sample.
