# Choosing evidence for a tour decision

Start offline with the user's performance and sales files. For an announced date, look for a page that identifies the production, venue, city, local performance time and current status. For a historical performance, seek later evidence that the show took place. Record coverage and failed searches. A listing can disappear after a show, when inventory moves, or when a platform changes its pages.

## Access and integration status

| Source | Access in this release | Evidence and limits |
| --- | --- | --- |
| CSV | Tested local integration | The offline calculator accepts the [example schemas](../examples/). Map source columns explicitly, preserve the observation date and reconcile aggregated paid-ticket counts. |
| Historical web archives | Tested optional integration | [Wayback Availability](https://archive.org/help/wayback_api.php) returns the closest available capture. The script below reports the capture timestamp and signed distance in days. Open the capture to verify its content. |
| Excel | Manual import via CSV | Export one value-only UTF-8 CSV per matching sheet. Check dates, decimal separators, cached formulas, IDs with leading zeros and currency. Reconcile row counts and paid-ticket totals before analysis. |
| Internal ticket sales APIs | User-configured | Use the organizer's authorized read-only export or connector. Exclude order-level identifiers. Deliver aggregate snapshots per performance, inclusive of the documented refund treatment. |
| Ticketmaster | User-configured | [Discovery API](https://developer.ticketmaster.com/products-and-docs/apis/discovery/v2/) searches events, attractions and venues with an API key. Check the date range, source, geography and paging limits. It supplies listings rather than settled sales. |
| Tickets.dev | User-configured | [Event search](https://tickets.dev/docs) matches titles, dates, venues and marketplace identifiers. Discovery requires a key. A separate capture service returns listing observations and can cost credits. The public sandbox credential returned a correctly shaped search response in a service probe. Production capture and a bundled adapter are untested. |
| Eventbrite | User-configured or manual | Its [API reference](https://www.eventbrite.com/platform/new/api) documents authorized organization events and orders. Use only the organization's permitted aggregates. Public event pages provide complementary discovery. |
| AXS | Manual | Check [concert listings](https://www.axs.com/category/music) and each show page. Record market, performance time, sale status and any resale labels separately. |
| Tixr | Manual | Use [public event and promoter listings](https://www.tixr.com/). Resolve multi-day passes and sessions to distinct performance IDs where possible. |
| Etix | Manual | The [ticketing calendar and sales-page guide](https://support.etix.com/purchasing-tickets/timed-entry-online-purchase-process-draft) explains date, time and ticket-type selection. Record the exact performance and configuration. |
| TicketWeb | Manual | Public listings originate with [event providers using TicketWeb](https://info.ticketweb.com/purchase-policy/). Separate door and show times. Verify current disposition with the organizer. |
| Venue calendars | Manual | Use the official calendar and the performance detail page. Check local time, auditorium, run length and status. A venue-wide calendar can combine multiple rooms. |
| Official artist websites | Manual | Use the dated tour announcement and the latest itinerary. Identify the production and distinguish tour dates from festival appearances. |
| Official promoter websites | Manual | Check the promoter's announcement and updates, including cancellations and date changes. A press reprint of the same announcement is one evidence family. |
| Public event databases | Optional via existing access or manual | [Songkick](https://www.songkick.com/developer/) describes past and upcoming live music and licensed API access. [Setlist.fm](https://api.setlist.fm/docs/1.0/ui/index.html) provides user-contributed show records and restricts free API use to noncommercial projects. Confirm commercial rights before using either API. |
| Web search | Optional host capability | Search public artist, event and venue names with city and year, including local-language spellings. Read the primary page or archived copy. A snippet is a lead. |
| Exa | Optional host capability | A configured [search integration](https://exa.ai/docs/reference/search) can discover URLs and retrieve text. Send public terms only. Keep the original page URL, its publisher and the retrieval date. |
| Google Trends | Manual | [Relative search interest](https://support.google.com/trends/answer/4365533?hl=en) uses a normalized scale and sampled searches. Keep geography, period, category, term or topic and comparison set together. |
| Meta Ads Library | Manual | Search the [public library](https://www.facebook.com/ads/library/) by advertiser and geography. Record visible creative, dates and ad identity. Availability varies by region and ad category. |
| Google Ads Transparency Center | Manual | Check [advertiser creatives, regions, formats and dates](https://blog.google/technology/ads/announcing-the-launch-of-the-new-ads-transparency-center/). Report observed overlap. Budget, conversion and causal impact require first-party evidence. |

Planned extensions include a direct workbook reader and credentialed event discovery adapters. Provider documentation establishes available upstream features. Only released and exercised code qualifies as a tested integration here.

## Find an archived calendar

From the skill directory, pass a publicly shareable URL and an ISO date. The lookup shares the supplied URL with Internet Archive. Use the canonical public page without a query string, signed link or credentials.

```sh
python3 scripts/wayback.py https://example.org/calendar 2025-01-01
```

A negative day count means the capture predates the target. A positive count means it came later, which can leak hindsight into a backtest. A large gap weakens date-specific claims. Archive failures and empty results preserve unknown coverage. Read the replay and cite the timestamped URL only for the text it actually contains.

## Bringing a new source into the workflow

1. Identify what the upstream observation measures: performance listing, available listing inventory, confirmed paid sales, audience interest, or ad creative.
2. Record its source ID and locator, publication and observation dates, period, currency, time zone, ownership, access method, search filters and pagination. Preserve corrections and cancellations.
3. Match on production, venue, locality and local date/time. Use the provider performance ID when available. Treat reschedules, multiple shows per day, multi-day passes and resale listings explicitly.
4. Keep a deduplicated performance table and a separate history of observations. Joining three sellers to one show creates three source observations and one performance.
5. Map approved aggregates to the calculator's CSV schemas. Reject ambiguous units and duplicate identities. Mark unsupported facts unknown. A seat leaving the map may reflect a hold, a checkout, a reconfiguration or a sale.
