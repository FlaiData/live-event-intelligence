# Live Event Intelligence

Decide where to hold an event, when to put tickets on sale and whether another performance will pay for itself. This open-source Agent Skill by FlaiData helps organizers turn public research and aggregate sales records into a decision with evidence, financial impact and a condition for changing course.

![Live Event Intelligence, event markets and audience analysis](docs/assets/banner.svg)

[![Offline checks](https://github.com/FlaiData/live-event-intelligence/actions/workflows/test.yml/badge.svg)](https://github.com/FlaiData/live-event-intelligence/actions/workflows/test.yml) [![MIT license](https://img.shields.io/badge/license-MIT-176967)](LICENSE)

**Research markets. Predict demand. Plan smarter events.** Use one skill in Claude Code or OpenAI Codex, from a first local show to an international tour. No paid data subscriptions are required. [Documentation](https://flaidata.github.io/live-event-intelligence/) · [Single-event report](examples/single-event/report.md) · [Tour report](examples/sample-analysis.md)

## Start with a decision

Ask your agent: *“Determine whether I should add a second performance. Use my sellable capacity, net paid sales and second-show quote. Show how many buyers could switch dates before the extra show loses money.”*

In the synthetic single-event example the extra performance contributes **$3,340** on its own in the base case. Diverting buyers from the first show costs **$3,135**, leaving **$205** across both shows. The downside loses **$2,820**. A promoter can use those figures to decide whether to hold the date while verifying genuinely additional demand. [Inputs, assumptions and reproducible report](examples/single-event/)

## Installation

Choose one command from the root of your project. Both install a pinned release candidate. For personal installation, substitute `~/.claude/skills/live-event-intelligence` or `~/.agents/skills/live-event-intelligence` for the destination.

**Claude Code**

```sh
git clone --depth 1 --branch v2.0.0-rc.1 https://github.com/FlaiData/live-event-intelligence.git .claude/skills/live-event-intelligence
```

**OpenAI Codex**

```sh
git clone --depth 1 --branch v2.0.0-rc.1 https://github.com/FlaiData/live-event-intelligence.git .agents/skills/live-event-intelligence
```

Start a fresh session. Ask a question in ordinary language or invoke `/live-event-intelligence` in Claude Code or `$live-event-intelligence` in Codex. The release includes a ZIP with one identically named skill folder. Other Agent Skills hosts and Claude web upload require their own runtime verification. [Claude Code guide](https://code.claude.com/docs/en/skills) · [Codex guide](https://developers.openai.com/codex/skills/) · [Agent Skills format](https://agentskills.io/specification)

From the installed skill folder, reproduce both reports with Python 3.9 or later:

```sh
python3 scripts/event.py --input examples/single-event --as-of 2028-06-01
python3 scripts/analyze.py --input examples --as-of 2028-03-01
```

## Who uses it

### For Event Organizers

Compare cities, dates and rooms for a first show, cultural event, community program or professional conference. Ask *“Find the best city and date for my next concert.”* Receive feasible options, a downside case and the evidence needed to commit.

### For Concert Promoters

Research direct competition, indirect substitutes and comparable announced prices. Ask *“Research all competing events within 50 miles of my venue and document coverage gaps.”* Use historical returns to flag unannounced competition separately.

### For Marketing Teams

Diagnose slow sales across the funnel. Compare attributed purchases with measured incremental tickets, then estimate the value of the next spend increment. Ask *“Recommend how to distribute my advertising budget across ten events.”*

### For Touring Managers

Reconstruct historical routes, forecast competitor returns and compare routing costs. Ask *“Build a profitable 30-city international tour and identify the border, load-in and rest constraints.”* Large tours use an analyst-led feasibility workflow. Exact geographic enumeration is limited to eight scheduled stops.

### For Venues

Compare configurations, technical fit, accessibility, catchment, date holds and competing uses. Ask *“Compare five venues for a 1,500-capacity live event.”* A shortfall in downside contribution can justify seeking a lower-cost room.

### For Ticketing Professionals

Compare reconciled sales checkpoints, signed velocity, tiers, revenue and break-even pace. Ask *“Forecast final ticket sales using my historical sales data.”* Public seat maps support inventory observations. A paid estimate requires independent sales evidence.

### For Independent Artists

Identify underserved cities, estimate audience overlap and choose where to run a demand test. Ask *“Identify the best cities for my next tour.”* Verified purchasing evidence and local venue fit determine the shortlist.

Festival teams, sports organizers, theatre producers, booking agents, conference planners and exhibition teams can select a purchase unit appropriate to their event. Examples include a household, an individual performance ticket, a multi-day pass, a delegated conference registration and exhibition floor space. [Nineteen event profiles](references/event-types.md) · [Ten role-specific briefs and seventeen prompts](references/use-cases.md)

## How the skill chooses its modules

The agent reads a compact entry point and opens the references needed for the question. For a festival date it can combine calendar research and recurrence. For an existing sales ledger it can begin with ticketing and open finance only when the decision depends on contribution.

| Research a market | Plan a feasible event | Sell and evaluate |
| --- | --- | --- |
| [Market intelligence](references/market-opportunity.md) | [Date intelligence](references/dates.md) | [Ticketing intelligence](references/ticketing.md) |
| [Competitive intelligence](references/competition.md) | [Venue intelligence](references/venue.md) | [Event marketing](references/marketing.md) |
| [Predictive intelligence](references/recurrence.md) | [Touring intelligence](references/tour-decisions.md) | [Pricing intelligence](references/pricing.md) |
| [Audience intelligence](references/audience.md) | [Financial intelligence](references/finance.md) | [Decision intelligence](references/report.md) |

The workflow covers discovery, planning, pre-launch, on-sale, active sales, the final push, post-event reconciliation and next-season planning. Every recommendation carries evidence, expected and financial impact, risk, confidence, limitations and alternatives. [Lifecycle guide](references/lifecycle.md) · [Architecture diagram](docs/assets/architecture.svg)

## Data, validation and limits

The bundled calculators accept documented aggregate JSON and CSV. An optional Wayback lookup locates public calendar captures. Search, platform analytics, CRM and ticketing-provider access depend on the agent's tools and the operator's permissions. Keep contact lists, private terms and credentials outside public queries. The research method retains the cutoff, source locator and status for each observation. Distinguish an announced clash, an inferred return and a measured loss of demand. [Source and integration matrix](references/sources.md) · [Security](SECURITY.md)

The synthetic data tests calculations, routing and evidence discipline. Realized return on marketing spend, audience displacement and forecast accuracy in a new market require independent validation. [V2 evaluation](references/v2-validation.md) · [Earlier touring benchmark](references/benchmark.md)

## Upgrading from Touring Manager AI Skill

The existing GitHub repository was renamed. Its history, MIT license, original touring scripts, synthetic CSV contract and first release remain available. A checkout pinned to v1 continues to run the touring skill under its original name. To adopt v2, install in the new directory above; retire the old installed copy when you are ready to avoid overlapping triggers. GitHub redirects old repository and Git URLs. Update bookmarks to the new Pages site. [Original release](https://github.com/FlaiData/live-event-intelligence/releases/tag/v1.0.0-rc.1) · [Changelog](CHANGELOG.md)

Next work includes multi-performance ledgers, stronger validation on independent event families, road-time routing and permissioned provider adapters. [Contribution guide](CONTRIBUTING.md) · [Discovery research](references/distribution.md) · [MIT license](LICENSE)
