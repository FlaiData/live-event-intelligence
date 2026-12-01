"""Analyze one performance from a dated, aggregate event.json file."""
import argparse
import json
import sys
from datetime import date, datetime, time, timedelta, timezone
from decimal import Decimal, InvalidOperation, ROUND_CEILING, ROUND_HALF_UP
from pathlib import Path
from zoneinfo import ZoneInfo

from analyze import STATUSES, table


def require(condition, message):
    if not condition:
        raise ValueError(message)


def number(value, *, signed=False):
    n = Decimal(str(value))
    require(n.is_finite() and (signed or n >= 0), "expected a finite numeric amount")
    return n


def count(value):
    n = number(value)
    require(n == n.to_integral_value(), "ticket and activity counts must be whole numbers")
    return int(n)


def whole(value):
    return int(Decimal(value).to_integral_value(rounding=ROUND_HALF_UP))


def ratio(numerator, denominator, fmt=".2f"):
    return format(numerator / denominator, fmt) if denominator else "unknown"


def distinct(rows, key):
    names = [row[key] for row in rows]
    require(len(set(names)) == len(names), f"duplicate {key}; reconcile overlapping rows")


def evidence(rows, cutoff):
    kept = []
    for row in rows:
        require(isinstance(row, dict) and isinstance(row.get("source"), str) and row["source"].strip(),
                "each observation needs a source locator")
        observed = date.fromisoformat(row["observed"])
        if observed <= cutoff:
            kept.append({**row, "observed": observed})
    return kept


def finance(tiers, target, fixed, delta=Decimal(0)):
    """Protect paid tickets; apportion future sales by remaining seats, largest remainders first."""
    paid = sum(t["paid"] for t in tiers)
    free = sum(t["capacity"] - t["paid"] for t in tiers)
    additional = min(free, max(0, target - paid))
    allocation = [0] * len(tiers)
    if free:
        shares = [divmod(additional * (t["capacity"] - t["paid"]), free) for t in tiers]
        allocation = [base for base, _ in shares]
        for i in sorted(range(len(tiers)), key=lambda i: -shares[i][1])[:additional-sum(allocation)]:
            allocation[i] += 1
    revenue = sum(t["paid"]*t["price"] + add*(t["price"]+delta) for t, add in zip(tiers, allocation))
    cost = sum((t["paid"]+add)*t["variable"] for t, add in zip(tiers, allocation))
    return paid+additional, revenue, revenue-cost-fixed


def required_paid(tiers, fixed):
    paid = sum(t["paid"] for t in tiers)
    cap = sum(t["capacity"] for t in tiers)
    if finance(tiers,paid,fixed)[2] >= 0:
        return paid, "already covered"
    if finance(tiers,cap,fixed)[2] < 0:
        return None, "unreachable"
    # Largest-remainder allocation can change tier mix between adjacent totals.
    # Inspect each attainable whole-ticket total for the first crossing.
    remaining = cap-paid
    avg_margin = sum((t["capacity"]-t["paid"])*(t["price"]-t["variable"]) for t in tiers) / remaining
    # Every tier's integer allocation differs from its quota by <1 seat.
    # This bounds the earliest possible crossing even in a stadium-sized event.
    mix_error = sum(abs(t["price"]-t["variable"]-avg_margin) for t in tiers)
    gap = -finance(tiers,paid,fixed)[2]
    lower = int(((gap-mix_error)/avg_margin).to_integral_value(rounding=ROUND_CEILING))
    for target in range(paid+max(1,lower), cap+1):
        if finance(tiers,target,fixed)[2] >= 0:
            return target, "first modeled crossing"
    return None, "unreachable"


def analyze(payload, cutoff):
    current = evidence([payload["event"]], cutoff)
    require(current, "no event brief as of cutoff")
    event = current[0]
    show = date.fromisoformat(event["date"])
    # A later as-of is valid for reconciliation and post-event reviews.
    settlements = sorted(evidence(payload.get("settlements",[]),cutoff),key=lambda row:row["observed"])
    distinct(settlements,"observed")
    for row in settlements:
        require(row["observed"] >= show, "settlements must be observed on or after show day")
        row["paid"] = count(row["paid"])
        for field in ("net_revenue","variable_cost","fixed_cost"):
            row[field] = number(row[field])
    final = settlements[-1] if settlements else None
    fixed = number(event["fixed_cost"])
    demand = [count(x) for x in event["demand"]]
    require(len(demand) == 3 and demand == sorted(demand), "provide ordered low/base/high demand")
    tiers = evidence(payload["tiers"],cutoff)
    require(tiers, "supply reconciled pricing tiers")
    distinct(tiers,"name")
    for t in tiers:
        t["capacity"], t["paid"] = count(t["capacity"]), count(t["paid"])
        t["price"], t["variable"] = number(t["price"]), number(t["variable"])
        require(0 <= t["paid"] <= t["capacity"] and t["price"] >= t["variable"], "invalid tier counts or negative unit margin")
    cap, paid = sum(t["capacity"] for t in tiers), sum(t["paid"] for t in tiers)
    require(cap > 0 and demand[0] >= paid, "supply positive sellable capacity and final demand at least as high as locked paid")
    sales = sorted(evidence(payload["sales"],cutoff), key=lambda r:r["observed"])
    require(sales, "provide at least one paid snapshot")
    distinct(sales,"observed")
    for row in sales:
        row["paid"] = count(row["paid"])
    last = sales[-1]
    require(last["paid"] == paid and all(t["observed"] == last["observed"] for t in tiers),
            "tier paid counts and dates must reconcile to latest paid snapshot")
    lines = []
    def section(title, note, columns, rows):
        lines.extend(["",f"## {title}","",note,"",*table(columns,rows)])

    lines.extend(["# Single-event decision brief","",*table(["Performance","Show date","As of","Currency","Plan source"],[
        [event["name"],show,cutoff,event["currency"],event["source"]]])])
    if str(event["source"]).startswith("fixture-"):
        lines.extend(["","Synthetic demonstration. All identities, counts, prices and scenarios are fictional."])
    date_rows = evidence(payload.get("dates",[]),cutoff)
    distinct(date_rows,"date")
    calendar = {}
    revisions = {}
    for r in evidence(payload.get("calendar",[]),cutoff):
        require(r["status"] in STATUSES, "unsupported competition status")
        r["start"], r["end"] = date.fromisoformat(r["start"]), date.fromisoformat(r["end"])
        require(r["end"] >= r["start"], "reversed event window")
        key = (r["id"],r["observed"])
        revision = (r["start"],r["end"],r["status"])
        require(key not in revisions or revisions[key] == revision, "conflicting same-day calendar revisions")
        revisions[key] = revision
        if r["id"] not in calendar or calendar[r["id"]]["observed"] < r["observed"]:
            calendar[r["id"]] = r
    dates = []
    density = []
    for r in date_rows:
        d = date.fromisoformat(r["date"])
        if d < cutoff:
            continue
        require(r["hold"] in {"Held","Available","Unverified","Unavailable"}, "unknown venue hold state")
        conflicts = [v for v in calendar.values() if v["start"] <= d+timedelta(days=3) and v["end"] >= d-timedelta(days=3)]
        def labels(statuses):
            return ", ".join(f"{v['name']} ({v['source']})" for v in conflicts if v["status"] in statuses) or "none observed"
        for label,statuses in (("Published",{"Confirmed","Announced"}),("Inferred",{"Potential","Predicted"})):
            gaps = [max((v["start"]-d).days,(d-v["end"]).days,0) for v in calendar.values() if v["status"] in statuses]
            density.append([d,label,*[sum(gap <= width for gap in gaps) for width in (0,3,7,14,30,60,90)]])
        dates.append([d,r["hold"],number(r["move_cost"]),labels({"Announced","Confirmed"}),labels({"Predicted","Potential"}),
                      labels({"Coming Soon","Unknown","Postponed"}),r["source"]])
    section("Date windows","Same-catchment screening within three days either side. Distinct IDs represent distinct events. A published date establishes calendar proximity. Audience overlap and feasibility require verification.",["Option","Venue hold","Move cost","Published","Inferred","Unresolved","Option source"],dates)
    section("Competitive density by time window","Cumulative counts within each symmetric window use the nearest event endpoint, or zero for an intersecting interval. Each stable event ID counts once per window. Nested columns cannot be summed. Missing listings leave unknown coverage. Counts measure observed competition, independent of lost ticket demand.",["Option","Status","Same day","±3d","±7d","±14d","±30d","±60d","±90d"],density)
    checkpoint_rows = []
    def checkpoint(label,target):
        available = [row for row in sales if row["observed"] <= target]
        if target > cutoff:
            checkpoint_rows.append([label,target,"pending","","",""])
        elif available:
            r = available[-1]
            checkpoint_rows.append([label,target,r["observed"],(target-r["observed"]).days,r["paid"],r["source"]])
        else:
            checkpoint_rows.append([label,target,"unknown","","",""])

    if "onsale_at" in event:
        zone = ZoneInfo(event["timezone"])
        start = datetime.fromisoformat(event["onsale_at"])
        require(start.utcoffset() is not None, "on-sale timestamps require a UTC offset")
        start_day = start.astimezone(zone).date()
        require(start_day <= show, "on-sale must precede performance")
        end_of_cutoff = datetime.combine(cutoff,time.max,tzinfo=zone).astimezone(timezone.utc)
        timed = {}
        for record in evidence(payload.get("timed_sales",[]),cutoff):
            stamp = datetime.fromisoformat(record["at"])
            require(stamp.utcoffset() is not None, "timed snapshot requires UTC offset")
            require(stamp.astimezone(zone).date() <= record["observed"], "timed snapshot cannot be observed before its count")
            key = stamp.astimezone(timezone.utc)
            require(key not in timed, "duplicate timed snapshot")
            timed[key] = (count(record["paid"]),record["source"])
        for hours in (24,72):
            target = start.astimezone(timezone.utc)+timedelta(hours=hours)
            exact = timed.get(target)
            state = "pending" if target > end_of_cutoff else "unknown: exact instant unavailable"
            label = f"On-sale +{hours}h"
            checkpoint_rows.append([label,target.astimezone(zone).isoformat(), "exact" if exact else state,
                                    0 if exact else "",exact[0] if exact else "",exact[1] if exact else ""])
        for days in (7,14,30):
            checkpoint(f"D+{days}",start_day+timedelta(days=days))
    else:
        checkpoint_rows.extend([[label,"unknown","on-sale instant unavailable","","",""] for label in
                                ("On-sale +24h","On-sale +72h","D+7","D+14","D+30")])
    for day in (180,120,90,60,30,14,7,3,1,0):
        checkpoint(f"T−{day}",show-timedelta(days=day))
    checkpoint_rows.append(["Final settled",show,final["observed"] if final else "pending" if cutoff<show else "unverified",
                            "",final["paid"] if final else "",final["source"] if final else ""])
    section("Paid checkpoints","Exact 24h and 72h checkpoints require timestamped paid snapshots, including the UTC offset. Calendar milestones carry the latest prior dated observation with its age. A final count requires a dated settlement.",["Checkpoint","Date or instant","Observation","Age days","Net paid","Source"],checkpoint_rows)
    rates = []
    for a,b in zip(sales, sales[1:]):
        days = (b["observed"]-a["observed"]).days
        rate = Decimal(b["paid"]-a["paid"]) / days
        acceleration = None
        if rates:
            # Adjacent interval midpoints are separated by half their combined lengths.
            acceleration = 2*(rate-rates[-1][0])/(days+rates[-1][1])
        rates.append((rate,days))
        b["interval"] = [a["observed"],b["observed"],b["paid"]-a["paid"],f"{rate:.2f}",
                         f"{acceleration:.3f}" if acceleration is not None else "unknown",a["source"]+", "+b["source"]]
    section("Sales velocity and acceleration","Pace is signed paid tickets per elapsed day. Acceleration measures the difference in interval rates divided by midpoint separation. Configuration changes and refunds can affect interpretation.",["From","Through","Net change","Paid/day","Paid/day²","Sources"],[s["interval"] for s in sales[1:]])
    tier_rows = [[t["name"],t["capacity"],t["paid"],ratio(t["paid"],t["capacity"],".1%"),t["price"],t["variable"],t["source"]] for t in tiers]
    section("Ticket tiers and inventory","Paid figures come from the reconciled ledger. Tier price is net ticket yield per paid seat, with one representative yield per tier across settled and remaining inventory.",["Tier","Sellable","Paid","Paid share","Net price","Variable cost","Source"],tier_rows)
    be, status = required_paid(tiers,fixed)
    remaining_days = max(0,(show-last["observed"]).days)
    current_revenue = finance(tiers,paid,fixed)[1]
    lines.extend(["",f"Weighted realized net price: {ratio(current_revenue,paid)}. Net revenue per available seat to date: {ratio(current_revenue,cap)}. Break-even from the current ledger: {be if be is not None else 'unknown'} total paid ({status}).",
                  f"Additional paid/day needed from the latest snapshot: {ratio(max(0,be-paid),remaining_days) if be is not None else 'unreachable'}."])
    if rates and cutoff < show:
        projected = min(cap,max(0,paid+whole(rates[-1][0]*remaining_days)))
        lines.extend(["",f"Latest-pace continuation: {projected} final paid if the last signed rate persists through show day. A selling-phase change can reverse this estimate."])
    areas = evidence(payload.get("audience",[]),cutoff)
    distinct(areas,"area")
    require(all(r["observed"] == last["observed"] for r in areas), "audience counts must align with paid ledger date")
    assigned = sum(count(r["tickets"]) for r in areas)
    require(assigned <= paid, "audience categories must be mutually exclusive subsets of net paid tickets")
    audience_rows = [[r["area"],r["tickets"],ratio(count(r["tickets"]),paid,".1%"),r["source"]] for r in areas]
    audience_rows.append(["Unclassified",paid-assigned,ratio(paid-assigned,paid,".1%"),last["source"]])
    section("Audience geography","Shares use all paid tickets including unclassified tickets. Aggregated ticket geography says little about unique people, motivations or incremental reach.",["Area","Tickets","Share of all paid","Source"],audience_rows)
    overlaps = []
    for r in evidence(payload.get("overlap",[]),cutoff):
        a,b = count(r["buyers_a"]),count(r["buyers_b"])
        shared = r.get("shared_buyers")
        if shared is None:
            overlaps.append([r["a"],r["b"],a,b,"unknown","unknown","unknown",r["source"]])
            continue
        shared = count(shared)
        require(shared <= min(a,b), "shared buyers exceed the smaller cohort")
        union = a+b-shared
        overlaps.append([r["a"],r["b"],a,b,shared,union,ratio(shared,union,".1%"),r["source"]])
    section("Aggregate audience overlap","Use deduplicated buyers from the same eligibility window with a verified intersection. Jaccard share divides shared buyers by the distinct union. Missing intersection data leave overlap unknown.",["Cohort A","Cohort B","Buyers A","Buyers B","Shared","Union","Jaccard","Source"],overlaps)
    channels = []
    for r in evidence(payload.get("channels",[]),cutoff):
        start,end = date.fromisoformat(r["start"]),date.fromisoformat(r["end"])
        require(start <= end <= r["observed"], "invalid channel measurement window")
        spend,imps,clicks,attr = number(r["spend"]),count(r["impressions"]),count(r["clicks"]),count(r["attributed_tickets"])
        lift = r.get("incremental_tickets")
        if lift is not None:
            lift = number(lift,signed=True)
            require(r.get("lift_basis"), "incremental ticket estimate requires its method")
        inc_cpa = ratio(spend,lift) if lift is not None and lift > 0 else "unknown"
        channels.append([r["name"],f"{start} / {end}",spend,ratio(1000*spend,imps),ratio(spend,clicks),attr,ratio(spend,attr),
                         lift if lift is not None else "unknown",inc_cpa,r.get("lift_basis") or "unmeasured",r["source"]])
    section("Channel efficiency","Compare matched windows and attribution settings. One purchase can appear in multiple channels. Positive measured lift is needed for incremental cost per ticket. Negative lift remains visible.",["Channel","Period","Spend","CPM","CPC","Attributed tickets","Attributed CPA","Lift tickets","Incremental CPA","Lift basis","Source"],channels)
    outcomes = [finance(tiers,total,fixed) for total in demand]
    section("Financial scenarios","Fill unsold tiers in proportion to their remaining capacity, rounding whole tickets by largest remainder. Use operator demand assumptions, deduct per-ticket costs and performance fixed costs. Package-level costs are outside this estimate.",
            ["Case","Uncapped demand","Paid","Net ticket revenue","Variable costs","Fixed costs","Contribution","Source"],[[label,total,n,f"{rev:.2f}",f"{rev-profit-fixed:.2f}",f"{fixed:.2f}",f"{profit:.2f}",event["source"]] for label,total,(n,rev,profit) in zip(("Conservative","Base","Optimistic"),demand,outcomes)])
    price_rows = []
    for r in evidence(payload.get("pricing",[]),cutoff):
        change, multiplier = number(r["price_delta"],signed=True),number(r["demand_multiplier"])
        require(all(t["price"]+change >= 0 for t in tiers), "negative price after adjustment")
        target = paid+whole((demand[1]-paid)*multiplier)
        n,rev,profit = finance(tiers,target,fixed,change)
        price_rows.append([r["name"],change,multiplier,n,f"{rev:.2f}",f"{profit:.2f}",f"{profit-outcomes[1][2]:+.2f}",r["source"]])
    section("Pricing alternatives","Only future demand and future sale prices change. The multiplier is a supplied scenario assumption. Existing paid tickets retain their original tier yield.",["Alternative","Price change","Remaining demand factor","Final paid","Revenue","Contribution","Delta vs base","Source"],price_rows)
    second_rows = []
    for r in evidence(payload.get("second",[]),cutoff):
        second_paid = min(count(r["demand"]),count(r["capacity"]))
        displaced = count(r["diverted"])
        base_paid, _, base_profit = outcomes[1]
        require(displaced <= min(second_paid,base_paid-paid), "diversion must fit both the second audience and unbooked first-show demand")
        first_after = finance(tiers,base_paid-displaced,fixed)[2]
        margin = number(r["net_price"]) - number(r["variable"])
        extra_fixed = number(r["fixed_cost"])
        standalone = second_paid*margin-extra_fixed
        delta = standalone+first_after-base_profit
        second_rows.append([r["name"],second_paid,displaced,f"{standalone:.2f}",f"{base_profit-first_after:.2f}",f"{delta:+.2f}",r["source"]])
    section("Second performance","Hold first-show demand at its base case, remove diverted unsold tickets, and recompute tier mix. Compare combined contribution with the first show alone. Verify the second venue hold, crew cost and incremental demand before booking.",["Case","Second paid","Diverted","Second standalone","Lost first contribution","Portfolio delta","Source"],second_rows)
    if final:
        actual = final["net_revenue"]-final["fixed_cost"]-final["variable_cost"]
        section("Post-event settlement","Actuals come from the latest dated settlement. Compare with the frozen base plan and last paid snapshot. Any ledger difference requires reconciliation before using the show as a comparable.",["Actual paid","Change since latest snapshot","Net revenue","Variable costs","Fixed costs","Contribution","Contribution vs plan","Observed","Source"],[[final["paid"],final["paid"]-paid,final["net_revenue"],final["variable_cost"],final["fixed_cost"],f"{actual:.2f}",f"{actual-outcomes[1][2]:+.2f}",final["observed"],final["source"]]])
    decisions = []
    next_check = next((show-timedelta(days=d) for d in (180,120,90,60,30,14,7,3,1,0) if show-timedelta(days=d)>cutoff),cutoff)
    review = f"Booking lead by {next_check} or earlier hold expiry"
    if cutoff >= show:
        if final:
            decisions.append(["REQUEST MORE DATA",f"{final['source']} ({final['observed']})","Review repeat viability against actual attendance.",f"{actual:,.2f} actual contribution","Recurring costs and demand can change","Moderate for settlement arithmetic","Repeat-event demand and new venue quote unavailable","GO after comparable demand and a new quote","Event lead before next commitment"])
        else:
            decisions.append(["REQUEST MORE DATA",f"{last['source']} ({last['observed']})","Obtain final reconciled paid attendance.","Unknown until settlement","Forecast error may affect repeat booking","Low","Settlement unavailable","HOLD repeat commitment","Settlement owner at closeout"])
    elif be is None:
        decisions.append(["CHANGE VENUE",f"{event['source']} ({event['observed']})","Seek a feasible lower-cost configuration.",f"{outcomes[2][2]:,.2f} sold-demand upside case","Current capacity cannot cover costs","Low","Alternative quote and technical fit unknown","NO-GO if the best feasible configuration loses money",review])
    elif outcomes[0][2] < 0:
        decisions.append(["HOLD",f"{event['source']} ({event['observed']})",f"Retain configuration while checking {be} total paid threshold.",f"{outcomes[0][2]:,.2f} conservative contribution","Remaining demand could fall short","Low","Venue hold and costs require verification","CHANGE VENUE if a cheaper feasible room improves downside",review])
    else:
        decisions.append(["KEEP DATE",f"{event['source']} ({event['observed']})","Maintain current date pending hold verification.",f"{outcomes[0][2]:,.2f} conservative contribution","Geographic and venue overlap unresolved","Low","Unverified attendance scenarios","HOLD if revised demand misses break-even",review])
    if second_rows and cutoff < show:
        deltas = [Decimal(row[5]) for row in second_rows]
        decision = "HOLD" if min(deltas) <= 0 else "ADD SECOND SHOW"
        locator = ", ".join(dict.fromkeys(f"{r['source']} ({r['observed']})" for r in evidence(payload.get("second",[]),cutoff)))
        decisions.append([decision,locator,"Evaluate a second show after diversion and hold verification.",f"{min(deltas):,.2f} to {max(deltas):,.2f} incremental","First-show substitution could erase upside","Low","Diversion and incremental costs assumed","Keep one show if verified incremental contribution is negative",review])
    section("Booking decisions",f"Money is reported in {event['currency']}. Changes require a verified hold. Review thresholds depend on the supplied assumptions.",["Recommendation","Supporting evidence and observation","Expected impact","Financial impact","Risk","Confidence","Data limitations","Alternatives","Owner and review"],decisions)
    return "\n".join(lines)+"\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input",type=Path,required=True,help="directory containing event.json")
    parser.add_argument("--as-of",type=date.fromisoformat,required=True)
    args = parser.parse_args()
    try:
        with (args.input/"event.json").open(encoding="utf-8") as stream:
            print(analyze(json.load(stream,parse_float=Decimal),args.as_of),end="")
    except (ValueError,TypeError,KeyError,InvalidOperation,OSError,OverflowError) as exc:
        parser.exit(2,f"Input error: {exc}\n")


if __name__ == "__main__":
    main()
