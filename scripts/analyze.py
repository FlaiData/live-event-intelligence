"""Turn three documented CSV tables into an as-of touring decision brief."""
import argparse
import csv
import itertools
import math
import statistics
import sys
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path

STATUSES = {"Confirmed", "Announced", "Coming Soon", "Predicted", "Potential",
            "Cancelled", "Postponed", "Unknown"}
MARKETS = "city role show_date latitude longitude capacity demand_low demand_base demand_high net_price variable_cost fixed_cost currency observed source"
SALES = "city show_date observed paid source"
EVENTS = "production city event_date status observed source"


def read_rows(folder, filename, columns, cutoff):
    with (folder / filename).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames is None or set(reader.fieldnames) != set(columns.split()) or len(reader.fieldnames) != len(columns.split()):
            raise ValueError(f"{filename}: expected columns {columns}")
        records = []
        for line, row in enumerate(reader, 2):
            if None in row or any(not value or not value.strip() for value in row.values()):
                raise ValueError(f"{filename}:{line}: missing field or extra cells")
            record = {k: v.strip() for k, v in row.items()}
            record["observed"] = date.fromisoformat(record["observed"])
            if record["observed"] <= cutoff:
                records.append(record)
        return records


def load(folder, cutoff):
    markets = {}
    for m in read_rows(folder, "markets.csv", MARKETS, cutoff):
        city = m["city"]
        if city in markets or m["role"] not in {"scheduled", "candidate"}:
            raise ValueError("use one scheduled or candidate row per city")
        m["show_date"] = date.fromisoformat(m["show_date"])
        if m["show_date"] < cutoff:
            raise ValueError("proposed shows must be on or after the cutoff")
        for key in ("capacity", "demand_low", "demand_base", "demand_high"):
            m[key] = int(m[key])
        for key in ("latitude", "longitude", "net_price", "variable_cost", "fixed_cost"):
            m[key] = float(m[key])
            if not math.isfinite(m[key]):
                raise ValueError(f"{city}: non-finite {key}")
        if not (-90 <= m["latitude"] <= 90 and -180 <= m["longitude"] <= 180):
            raise ValueError(f"{city}: invalid coordinates")
        if not (m["capacity"] > 0 and 0 <= m["demand_low"] <= m["demand_base"] <= m["demand_high"]):
            raise ValueError(f"{city}: check demand bounds and sellable capacity")
        if min(m[k] for k in ("net_price", "variable_cost", "fixed_cost")) < 0:
            raise ValueError(f"{city}: prices and costs must be nonnegative")
        markets[city] = m
    if not markets or len({m["currency"] for m in markets.values()}) != 1:
        raise ValueError("provide at least one market and one common currency")
    sales = defaultdict(dict)
    for row in read_rows(folder, "sales.csv", SALES, cutoff):
        city, observed = row["city"], row["observed"]
        if city not in markets or date.fromisoformat(row["show_date"]) != markets[city]["show_date"]:
            raise ValueError(f"{city}: sales need a matching performance")
        paid = int(row["paid"])
        if not 0 <= paid <= markets[city]["capacity"] or observed in sales[city]:
            raise ValueError(f"{city}: invalid paid count or duplicate snapshot")
        sales[city][observed] = (paid, row["source"])
    events = {}
    revisions = {}
    for row in read_rows(folder, "competitors.csv", EVENTS, cutoff):
        row["event_date"] = date.fromisoformat(row["event_date"])
        if row["status"] not in STATUSES:
            raise ValueError("unknown competition status")
        key = (row["production"], row["city"], row["event_date"])
        prior = events.get(key)
        revision = (*key, row["observed"])
        if revision in revisions and revisions[revision] != row["status"]:
            raise ValueError(f"conflicting same-day evidence for {key}")
        revisions[revision] = row["status"]
        if prior is None or prior["observed"] < row["observed"]:
            events[key] = row
    return markets, sales, list(events.values())


def seasonal_window(visits):
    """Extrapolate one typical cycle, with a descriptive timing tolerance."""
    gaps = [(b - a).days for a, b in zip(visits, visits[1:])]
    cycle = round(statistics.median(gaps))
    if not 300 <= cycle <= 800 or max(abs(g - cycle) for g in gaps) > 60:
        return None
    center = visits[-1] + timedelta(days=cycle)
    tolerance = timedelta(days=max(7, max(abs(g - cycle) for g in gaps)))
    return center - tolerance, center + tolerance


def recurrence(events, cutoff):
    seasons = defaultdict(dict)
    for row in events:
        event = row["event_date"]
        # A dated, retrospective confirmation represents a completed visit.
        if row["status"] == "Confirmed" and event <= row["observed"] <= cutoff:
            group = seasons[row["production"], row["city"]]
            visit = (event, row["observed"])
            group[event.year] = min(group.get(event.year, visit), visit)
    results = []
    for (production, city), years in sorted(seasons.items()):
        visits = sorted(years.values())
        dates = [event for event, _ in visits]
        if len(dates) < 3:
            continue
        window = seasonal_window(dates)
        if window is None or window[1] < cutoff:
            continue
        hits = trials = 0
        for index in range(3, len(dates)):
            # Use only prior confirmations already available before the holdout.
            training = [d for d, observed in visits[:index] if observed < dates[index]]
            if len(training) < 3:
                continue
            holdout = seasonal_window(training)
            if holdout:
                trials += 1
                hits += holdout[0] <= dates[index] <= holdout[1]
        resolved = any(row["city"] == city and row["production"] == production
                       and row["status"] in {"Confirmed", "Announced", "Cancelled", "Postponed"}
                       and window[0] <= row["event_date"] <= window[1] for row in events)
        results.append((production, city, *window, len(dates), hits, trials, resolved))
    return results


def historical_legs(events):
    """Describe adjacent observed markets in single-production calendar seasons."""
    seasons = defaultdict(dict)
    for row in events:
        day = row["event_date"]
        if row["status"] != "Confirmed" or day > row["observed"]:
            continue
        season = seasons[row["production"], day.year]
        prior = season.get(row["city"])
        if prior is None or day < prior["event_date"]:
            season[row["city"]] = row

    legs = defaultdict(list)
    for (production, year), cities in seasons.items():
        by_day = defaultdict(list)
        for row in cities.values():
            by_day[row["event_date"]].append(row)
        dates = sorted(by_day)
        for first, second in zip(dates, dates[1:]):
            # Order is ambiguous when a date contains multiple markets.
            if len(by_day[first]) != 1 or len(by_day[second]) != 1:
                continue
            elapsed = (second - first).days
            if elapsed <= 45:
                origin, dest = by_day[first][0], by_day[second][0]
                key = (production, origin["city"], dest["city"])
                legs[key].append((year, elapsed, origin["source"], dest["source"]))
    return legs


def distance(a, b):
    lat_a, lat_b = map(math.radians, (a["latitude"], b["latitude"]))
    delta_lon = math.radians(b["longitude"] - a["longitude"])
    hav = math.sin((lat_b-lat_a)/2)**2 + math.cos(lat_a)*math.cos(lat_b)*math.sin(delta_lon/2)**2
    return 12742 * math.asin(math.sqrt(min(1, hav)))


def route_analysis(markets):
    stops = sorted((m for m in markets.values() if m["role"] == "scheduled"),
                   key=lambda m: (m["show_date"], m["city"]))
    if len(stops) < 2:
        return [], None, None, "requires two scheduled markets"
    if len(stops) > 8:
        return [], None, None, "exact solver limited to eight stops"
    if len({s["show_date"] for s in stops}) != len(stops):
        return [], None, None, "resolve simultaneous dates before reordering"

    def length(route):
        return sum(distance(a, b) for a, b in zip(route, route[1:]))

    best = min(([stops[0], *tail] for tail in itertools.permutations(stops[1:])), key=length)
    return [m["city"] for m in best], length(stops), length(best), "fixed opening market; remaining date slots flexible"


def economics(m):
    margin = m["net_price"] - m["variable_cost"]
    breakeven = math.ceil(m["fixed_cost"] / margin) if margin > 0 else None
    scenarios = []
    for case in ("low", "base", "high"):
        attendance = min(m["capacity"], m[f"demand_{case}"])
        revenue = attendance * m["net_price"]
        scenarios.append((attendance, revenue, attendance * margin - m["fixed_cost"]))
    return breakeven, scenarios


def escape(value):
    return str(value).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("|", "&#124;").replace("\n", " ").replace("\r", " ")


def table(headers, rows):
    return ["| " + " | ".join(map(escape, row)) + " |" for row in [headers, ["---"] * len(headers), *rows]]


def brief(folder, cutoff):
    markets, sales, events = load(folder, cutoff)
    predictions = recurrence(events, cutoff)
    route, before, after, route_note = route_analysis(markets)
    currency = next(iter(markets.values()))["currency"]
    ids = [m["source"] for m in markets.values()] + [r["source"] for r in events]
    ids.extend(source for series in sales.values() for _, source in series.values())
    title = "Synthetic demonstration: touring decision brief" if all(s.startswith("fixture-") for s in ids) else "Touring decision brief"
    out = [f"# {title}", "", f"Observed through {cutoff}. Currency: {currency}.",
           "", "## Historical intelligence", "",
           "Only retrospectively confirmed performances feed the annual series. Each production and market contributes its first qualifying visit in each calendar year.", ""]
    history = [r for r in events if r["event_date"] < cutoff]
    out.extend(table(["Production", "City", "Date", "Status", "Observed", "Source"],
                     ([r[k] for k in ("production","city","event_date","status","observed","source")]
                      for r in sorted(history, key=lambda r: (r["event_date"], r["city"], r["production"])))))
    out.extend(["", "### Reconstructed competitor routes", "",
                "Within each calendar year, sort the first confirmed visit to each market for the same production. Summarize adjacent observations up to 45 days apart. A missing stop, year boundary, repeat engagement or split cast can change the inferred order. Same-day ties have no direction.", ""])
    leg_rows = []
    anchor_rows = []
    for (production, origin, dest), samples in sorted(historical_legs(events).items()):
        lags = [sample[1] for sample in samples]
        median_lag = round(statistics.median(lags))
        seasons = ", ".join(str(sample[0]) for sample in sorted(samples))
        sources = ", ".join(str(source) for sample in sorted(samples) for source in sample[2:])
        leg_rows.append([production,origin,dest,seasons,median_lag,f"{min(lags)} to {max(lags)}",sources])
        if len(samples) < 3:
            continue
        for item in predictions:
            name, city, low, high, _, _, _, resolved = item
            if name != production or resolved or city not in {origin,dest}:
                continue
            neighbor = dest if city == origin else origin
            offset = -median_lag if city == origin else median_lag
            for event in events:
                if (event["production"] != name or event["city"] != neighbor
                        or event["status"] not in {"Confirmed","Announced"} or event["event_date"] < cutoff):
                    continue
                shifted = event["event_date"] + timedelta(days=offset)
                if low <= shifted <= high and shifted >= cutoff:
                    anchor_rows.append([name, city, f"{low} to {high}", neighbor, event["event_date"],
                                        shifted, event["source"], "Predicted"])
    out.extend(table(["Production","From","To","Seasons","Median days","Range days","Sources"], leg_rows))
    out.extend(["", "## Current intelligence: paid ticket pace", "",
                "Latest two net paid snapshots for the same show. Negative pace can reflect refunds or corrections. Inventory availability does not establish paid sales.", ""])
    pace_rows = []
    demand_rows = []
    for city, snapshots in sorted(sales.items()):
        days = sorted(snapshots)
        last = days[-1]
        count = snapshots[last][0]
        previous = days[-2] if len(days) >= 2 else None
        pace = (count - snapshots[previous][0]) / (last - previous).days if previous else None
        m = markets[city]
        if pace is not None:
            ahead = (m["show_date"] - last).days
            expected = max(0, min(m["capacity"], round(count + pace * ahead)))
            be, _ = economics(m)
            required = "unreachable"
            if be is not None and be <= m["capacity"]:
                required = f"{max(0,be-count)/ahead:.2f}" if ahead else ("met" if count >= be else "missed")
            demand_rows.append([city,last,m["show_date"],expected,required])
        pace_rows.append([city, f"{previous or 'single snapshot'} / {last}", count,
                          f"{count/markets[city]['capacity']:.1%}", f"{pace:+.2f}" if pace is not None else "unknown",
                          ", ".join(snapshots[d][1] for d in days[-2:])])
    out.extend(table(["City","Period","Net paid","Sell-through","Tickets/day","Sources"], pace_rows))
    out.extend(["", "### Paid demand if recent pace continues", "",
                "Apply the latest observed slope through show day and cap at zero and sellable capacity. This timing scenario extrapolates signed net changes, so refunds can reduce the projected total. Source IDs and observation periods are in the pace table. Confidence is low when the sale phase changes.", ""])
    out.extend(table(["City","Anchor","Show date","Projected final paid","Required tickets/day to break even"],demand_rows))
    out.extend(["", "## Future intelligence: competition calendar", ""])
    future = [r for r in events if r["event_date"] >= cutoff]
    out.extend(table(["Production","City","Date","Status","Observed","Source"],
                     ([r[k] for k in ("production","city","event_date","status","observed","source")]
                      for r in sorted(future, key=lambda r:(r["event_date"],r["city"],r["production"])))))
    out.extend(["", "### Competitor recurrence forecast", "",
                "Median elapsed days between visits; window is the largest historical interval deviation, with a seven-day floor. Rolling holdouts use earlier years only. Historical event rows above identify the sources. Sparse series support low confidence; coverage gaps and production changes can invalidate a return.", ""])
    out.extend(table(["Production","City","Window","Visits","Holdout hits/trials","Scenario"],
                     ([p,c,f"{lo} to {hi}",n,f"{h}/{t}","Resolved by calendar" if resolved else "Predicted"]
                      for p,c,lo,hi,n,h,t,resolved in predictions)))
    if anchor_rows:
        out.extend(["", "### Route timing cross-check", "",
                    "Shift a published neighboring date by the median historical lag when at least three observed seasons support the leg. Report it only inside the independently forecast return window. The implied date is an unconfirmed timing scenario derived from the same tour history, with low confidence. A changed route direction would invalidate it.", ""])
        out.extend(table(["Production","City","Return window","Published neighbor","Neighbor date",
                          "Implied date","Neighbor source","Status"], anchor_rows))
    scores, risks, financials, decisions = [], [], [], []
    for city, m in markets.items():
        be, scenarios = economics(m)
        show = m["show_date"]
        actual = [r for r in future if r["city"] == city and r["status"] in {"Confirmed","Announced"}
                  and abs((r["event_date"] - show).days) <= 14]
        supplied = [r for r in future if r["city"] == city and r["status"] == "Predicted"
                    and abs((r["event_date"] - show).days) <= 14
                    and not any(a["production"] == r["production"] for a in actual)]
        possible = [p for p in predictions if p[1] == city and not p[-1]
                    and not any(r["production"] == p[0] and p[2] <= r["event_date"] <= p[3] for r in supplied)
                    and p[2] <= show + timedelta(days=14) and p[3] >= show - timedelta(days=14)]
        actual_ids = [r["source"] for r in actual]
        pred_ids = [r["source"] for r in history if any(r["production"] == p[0] and r["city"] == city for p in possible)
                    and r["status"] == "Confirmed" and r["event_date"] <= r["observed"]]
        pred_ids.extend(r["source"] for r in supplied)
        level = "Published overlap" if actual else "Possible overlap" if possible or supplied else "Coverage unknown"
        risks.append([city, show,len(actual),len(possible) + len(supplied),level,", ".join(actual_ids + pred_ids) or "No observed matches"])
        be_label = "unreachable" if be is None else f"{be} (over capacity)" if be > m["capacity"] else be
        for case, (attendance, revenue, result) in zip(("low","base","high"), scenarios):
            financials.append([city,case,attendance,f"{revenue:,.2f}",f"{result:,.2f}",be_label,m["source"]])
        base_profit = scenarios[1][2]
        scores.append((base_profit,city,m["role"],level,m["source"]))
        if m["role"] == "candidate":
            action = "ADD NEW CITY" if scenarios[0][2] >= 0 else "HOLD FOR MORE DATA"
            rationale = "Downside contribution covers fixed costs" if scenarios[0][2] >= 0 else "Downside case loses money"
        elif base_profit < 0:
            action, rationale = "CHANGE VENUE", "Base case loses money; request a lower-cost venue quote"
        elif actual:
            action, rationale = "HOLD FOR MORE DATA", "Test audience overlap before changing a held date"
        elif m["demand_low"] > m["capacity"]:
            action, rationale = "INCREASE CAPACITY", "Even downside demand exceeds current sellable inventory"
        else:
            action, rationale = "KEEP", "Base case covers show costs; monitor pace and competition"
        evidence = ", ".join([m["source"], *actual_ids, *pred_ids])
        decisions.append([city,action,rationale,evidence,"Low: demand and cost assumptions; venue hold unverified"])
    out.extend(["", "### Competition risk matrix", "", "Same-city comparable events within 14 days either side. Density describes the supplied sample. Missing listings leave coverage unknown.", ""])
    out.extend(table(["City","Proposed date","Published","Predicted","Exposure","Evidence"], risks))
    out.extend(["", "### Market opportunity ranking", "", "Ranked by capacity-capped base contribution in a common currency. Evaluate overlap separately. This ranking omits portfolio cannibalization and travel costs.", ""])
    out.extend(table(["Rank","City","Role","Base contribution","Competition","Input"], ([i,c,r,f"{profit:,.2f}",level,source] for i,(profit,c,r,level,source) in enumerate(sorted(scores,key=lambda r:(-r[0],r[1])),1))))
    scheduled = [m for m in markets.values() if m["role"] == "scheduled"]
    if scheduled:
        for m in markets.values():
            if m["role"] == "candidate":
                nearest = min(scheduled, key=lambda s:distance(s,m))
                out.append(f"\nCandidate proximity: {escape(m['city'])} is {distance(nearest,m):.0f} km from its nearest scheduled stop. Check postcode overlap before treating nearby demand as incremental.")
    out.extend(["", "### Tour route optimization", "", route_note.capitalize() + "."])
    if route:
        out.extend(["", *table(["Current order km","Shortest open path km","Proposed order"], [[f"{before:.1f}",f"{after:.1f}", " → ".join(route)]])])
    out.extend(["", "Distances are great-circle lower bounds. Obtain road times, load-in windows, rest requirements and date holds before rerouting. Financial inputs assume the original dates.",
                "", "### Revenue and venue capacity scenarios", "",
                "Demand bounds are operator assumptions. Net ticket revenue equals capped attendance times net ticket price. Show contribution deducts variable and fixed costs. Excludes tour-level overhead.", ""])
    out.extend(table(["City","Case","Paid tickets","Net ticket revenue","Show contribution","Break-even tickets","Input"], financials))
    out.extend(["", "## Executive decision table", "",
                "Conditional booking options for commercial review. Each option requires a feasible venue hold and refreshed net paid counts. Each CHANGE VENUE and INCREASE CAPACITY requires a written substitute quote that raises downside contribution after change costs. For KEEP, revisit when the base case falls below break-even. For candidate holds, require a nonnegative downside and an available date. The booking lead verifies these conditions before committing or releasing a hold.", ""])
    out.extend(table(["City","Decision","Reason","Sources","Confidence and limits"], decisions))
    out.extend(["", "Plan assumptions and coordinates were observed on the dates below. Reopen the referenced artifact for verification. Resolve source conflicts and refresh the report before releasing holds.", ""])
    out.extend(table(["City","Source","Observed"], ([m["city"],m["source"],m["observed"]] for m in markets.values())))
    return "\n".join(out) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True, help="folder with the three CSV tables")
    parser.add_argument("--as-of", type=date.fromisoformat, required=True)
    args = parser.parse_args()
    try:
        print(brief(args.input, args.as_of), end="")
    except (ValueError, OSError, csv.Error, OverflowError) as exc:
        parser.exit(2, f"Input error: {exc}\n")


if __name__ == "__main__":
    main()
