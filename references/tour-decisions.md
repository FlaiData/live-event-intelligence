# Compare touring options

## From candidate markets to a feasible route

Define the objective (contribution, audience growth or travel burden), origin, end point and fixed dates. Screen candidates for stage dimensions, rigging, production fit, capacity, venue holds, crew calls, rest, border crossings and transit buffers. Compare an incumbent route with at least one feasible substitution. Cluster by travel time when available. Straight-line distance is a lower bound. For fixed show dates, rearrange only movable holds and recheck availability. Add hotel nights and idle-day costs. Optimize within the stated constraints and describe any heuristic or restricted search.

For market discovery, bound the search by catchment and distance from the route. Compare unique reachable audience, comparable paid attendance, venue availability, competing supply and incremental travel cost. Use the same geography, time horizon and denominator. Rank only markets with comparable measurements. Declare weights before ranking, reverse adverse signals and vary the weights. Check whether the top market changes. Distinguish a low-supply city from a city with incomplete source coverage. For overlapping catchments, subtract diverted demand before adding two forecasts together.

## Paid tickets, inventory and revenue

Keep separate fields for paid net of refunds, comps, kills, holds, released inventory, manifest version and sellable capacity. Unavailable seats can reflect holds, sales or configuration changes. Report movement between comparable inventory snapshots as availability change. Only a reconciled operator ledger supports a paid sales figure. Count paid tickets per performance, not orders. Divide by sellable capacity for sell-through. Calculate velocity as change in cumulative net paid divided by elapsed days. Preserve negative changes. For a sales-curve comparison align by days until show, sale phase and venue configuration.

Compare observed pace with required pace to break even. Forecast low, base and high cases from documented assumptions, cap paid attendance at sellable capacity, and state whether refunds and fees are included. Use realized net price weighted by paid volume. List currency, tax basis, per-ticket costs and fixed costs. Contribution equals net ticket revenue less variable and incremental fixed costs. Break-even tickets equal fixed costs divided by unit contribution, rounded up. Flag a nonpositive unit contribution or an unreachable break-even. For multiple shows model displaced first-show sales, incremental crew and rental costs, and the effect of a second settlement.

## Marketing and capacity

Use spend per incremental paid ticket when holdout data permit. Keep platform attribution and reconciled sales separate. Compare like-for-like market windows and selling phases. Public ad libraries can show timing, geography where supplied and creative overlap. They cannot establish another promoter's booked sales or acquisition cost. Allocate flexible spend in increments across comparable markets, capped by unsold seats and marginal contribution. State the stop condition, conversion lag and uncertainty. Use overlapping catchments, audience language and event timing to flag cannibalization.

| Decision | Evidence that can justify it |
| --- | --- |
| KEEP | Feasible hold, positive contribution across defensible cases |
| MOVE EARLIER / MOVE LATER | A verified alternative date improves contribution after travel and overlap |
| CHANGE VENUE / CHANGE PRODUCTION | Documented technical, capacity or audience mismatch and a feasible substitute |
| REDUCE CAPACITY / INCREASE CAPACITY | Different configuration improves contribution after change costs |
| ADD SECOND SHOW / REMOVE SECOND SHOW | Incremental contribution including displaced demand and cancellation terms |
| REPLACE CITY / REMOVE CITY | Feasible substitution or omission improves the full route |
| ADD NEW CITY | Sufficient independent demand and a feasible hold at acceptable downside |
| HOLD FOR MORE DATA | A missing fact can reverse the decision; specify owner, deadline and threshold |

Label hypothetical alternatives as conditional. Record action, economic or scheduling effect, source IDs, limitations, confidence, reversal threshold and review date for each city.

## National and international itineraries beyond eight stops

Freeze anchor dates, feasibility constraints, setup/strike time, crew rest, border days, dark days, origin and end. Partition the larger candidate set into connected geographic corridors using actual road/rail/air transit windows. Compare corridor sequences, insert flexible cities where the incremental time and contribution are defensible, then try adjacent and two-leg swaps while respecting every fixed hold. Verify each proposed leg and sum daily travel, hotels, currency exposures and idle costs. Show the incumbent, feasible alternative and unresolved holds; this heuristic supplies no certificate of global optimality. The bundled exact solver applies to a small open path with a fixed opener.
