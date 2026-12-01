# Ten event briefs

| User and prompt | Inputs | Modules | Expected output |
| --- | --- | --- | --- |
| Independent organizer: Find the best city and date for my first concert. | Format, candidate cities, room quotes, dates, currency, public comparables | Market, Date, Venue, Financial | Feasible shortlist, demand range, break-even and missing holds |
| Concert promoter: Compare five cities for this artist. | Prior aggregate paid, local interest, costs and current calendars | Market, Audience, Competitive | Ranked options, diversion risks and downside conditions |
| Comedy promoter: Analyze historical comedy shows and predict future competition. | Language, format, archive links, candidate onsales and show dates | Competitive, Predictive, Date | Separate archived appearances, announced dates and unannounced return windows |
| Touring manager: Plan a 50-city tour around these fixed holds. | Stops, rest and border rules, operating times, written holds, past sales | Touring, Venue, Market, Financial | Feasibility screen, geographic clusters, alternative corridor order and cost sensitivity. The exact offline solver covers up to eight scheduled cities; larger routes require a stated heuristic and leg-by-leg checks. |
| Festival organizer: Which weekend gives this festival room to grow? | Site limits, multi-day passes, school dates, tourism, weather history and competitor calendars | Date, Competitive, Predictive, Audience | Alternative weekends and sensitivity to weather, overlap and lodging |
| Venue manager: Which event categories and presenters fit open dates in my hall? | Technical spec, configurations, prior bookings, local promoter calendars | Venue, Market, Competitive | Feasible categories and publicly evidenced presenter shortlist |
| Marketing manager: Analyze why my event is selling slowly. | Paid snapshots, spend, conversion funnel, channel delays and creatives | Ticketing, Audience, Marketing | Tracking checks, testable explanations, capped reallocation and stop rule |
| Ticketing manager: Forecast final ticket sales and decide on a second performance. | Reconciled snapshots, capacity, comparable curves, second-show quote | Ticketing, Pricing, Financial, Decision | Demand bounds and diversion-adjusted incremental contribution |
| Artist manager: Find underserved markets for live entertainment. | Aggregate buyer regions, verified conversion proxies, venue and travel options | Audience, Market, Venue | Test cities, missing evidence and next validation step |
| Entertainment analyst: Predict which competitors may return next year. | Dated archives, tour identities, coverage by season and new announcements | Competitive, Predictive | Backtested windows, source ledger and failure conditions |

## More prompts

- Research all competing events within 50 miles of my venue and explain the geographic and source coverage.
- Compare five venues for a 1,500-capacity live event.
- Recommend a marketing strategy for my upcoming concert.
- Compare ticket prices across competing events on an all-in basis.
- Calculate the break-even point for my event.
- Identify the best cities for my artist’s next tour.
- Analyze audience overlap between neighboring cities.
- Build a profitable 30-city international tour and identify the holds and travel times that require verification.
- Recommend how to distribute my advertising budget across ten events.
- Compare historical, current and future event demand in a selected market.
