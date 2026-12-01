# How to find and share the skill

## Search vocabulary

The project uses terms that appear in public touring and ticketing workflows. These are qualitative search-intent hypotheses. No keyword volume, rank or indexing measurements are available.

| User's search intent | Vocabulary in the field | What the skill provides |
| --- | --- | --- |
| Where should our act play next? | Top markets, ticket clicks and RSVPs appear in [artist audience insights](https://www.artists.bandsintown.com/support/insights/). | City ranking, evidence for a new market and a separate assessment of competing shows. |
| Are tickets moving quickly enough? | The [ticket sales curve](https://www.eventbrite.com/blog/best-ways-to-sell-out-event/) describes when customers buy. | Paid-ticket velocity, remaining capacity and break-even scenarios. |
| Where did a competing tour go? | Industry products use the terms concert market rankings, boxoffice and route book. [Pollstar](https://pollstar.com/) | Historical itinerary reconstruction, competitor recurrence windows and an annotated tour route. |
| Should we add a performance? | Market, tour and onsale performance are common reporting dimensions. [Ticketmaster Demand](https://business.ticketmaster.com/tm1-demand/) | Capacity and second-show decisions with assumptions, incremental economics and limits. |

For GitHub, keep the repository title precise and use short topical tags. The skill's frontmatter describes trigger requests for concert, comedy, theatre and ballet tours. The README and example report expose the same workflows to human readers. [GitHub repository topics](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/classifying-your-repository-with-topics)

## Name and competitive landscape

The display name is **Live Event Intelligence**. Use **Live Event Intelligence by FlaiData** when an organization qualifier helps disambiguate it. The install identifier is `FlaiData/live-event-intelligence`. An exact-name GitHub search before the migration returned two existing repositories with the same case-insensitive name, both describing real-time sports applications. The phrase also appears in commercial event analytics. This is a descriptive name chosen for scope. The search establishes neither exclusive rights nor trademark clearance. [Sports AI application](https://github.com/Dagger0000/live-event-intelligence) · [Sports commentary application](https://github.com/yashdew3/Live-Event-Intelligence) · [CerebrOS live event intelligence](https://cerebrosai.com/)

| Project or search intent | Observed overlap | What to look for in this skill |
| --- | --- | --- |
| Event planning AI and open-source conference management | Eventyay covers registration, ticketing, check-in and schedules. Pretix operates a ticket shop for multiple event types. [Eventyay](https://github.com/fossasia/eventyay) · [Pretix](https://github.com/pretix/pretix) | Pre-booking decisions about market, collision risk, demand and contribution using evidence supplied by the organizer. |
| AI event organizer skills | Ticket Fairy publishes operational agent workflows. The developer-event collection by samber includes budgets, risk and planning timelines. [Ticket Fairy skills](https://github.com/theticketfairy/event-planning-skills) · [Developer event organizer skills](https://github.com/samber/dev-event-organizer-skills) | Cross-category decisions using observed paid counts, dated competitor status and forecast scenarios. Budgeting and planning also exist elsewhere. |
| Event demand intelligence and market forecasting | PredictHQ describes location-level event impact and demand forecasting. An open-source project describes live-event growth and routing. [PredictHQ event data](https://www.predicthq.com/products/events) · [Live event demand intelligence](https://github.com/ekotha/live-event-demand-intelligence) | A host-discoverable skill that can combine a local paid-ticket model with historical recurrence, future competition and a documented decision. |
| Live event intelligence and audience analytics | CerebrOS uses the exact phrase for event customer records. [CerebrOS](https://cerebrosai.com/) | Analyze privacy-preserving CRM overlap and reach alongside market viability, venue fit and ticket economics. |

The differentiator assessed here is the combination of declared cutoffs, separation of published shows from inferred returns, explicit treatment of unavailable inventory, and a reproducible offline decision report. Independent existence of several features in other projects rules out a claim of category leadership. The comparison covers publicly described workflows and selected repositories only.

### Search intents to test

Public supplier and skill documentation yielded these terms and the reader needs behind them. No impression or query-volume data were collected.

| Query family | Destination and purpose |
| --- | --- |
| Event market research, event demand forecasting, forecast ticket sales | Market selection, ticket pace, demand assumptions and confidence intervals where justified. [PredictHQ demand forecasting](https://www.predicthq.com/products/events) |
| Event planning timeline, conference event budget, venue selection | Date and hold comparison, venue requirements and contribution scenarios. [Public organizer workflows](https://github.com/samber/dev-event-organizer-skills) |
| Event audience analysis, ticket clicks, top markets | CRM deduplication, geographic penetration and audience access checks. [Artist audience insights](https://www.artists.bandsintown.com/support/insights/) |
| Ticket sales curve, box office reports, onsale performance | Inventory versus paid sales and performance-level pace comparisons. [Eventbrite sales curves](https://www.eventbrite.com/blog/best-ways-to-sell-out-event/) · [Ticketmaster demand reports](https://business.ticketmaster.com/tm1-demand/) |
| AI Agent Skill for concert marketing, live event date selection, competitor recurrence | Natural-language prompts in skill discovery, example reports and experiment records. These are product-specific candidate queries. |

## Distribution channels

| Channel | Procedure and fit |
| --- | --- |
| Skills.sh | Genuine installs through the Skills CLI feed aggregate discovery telemetry. The directory documents automatic discovery. Listing and rankings must be checked independently. [Directory FAQ](https://www.skills.sh/docs/faq) |
| SkillsMP | Indexes public GitHub skills and links to source. An accessible project with clear domain terms is discoverable in principle. [Directory methodology](https://skillsmp.com/) |
| Composio Awesome Claude Skills | Its Business & Marketing category describes a skill-folder contribution process. GitHub currently restricts PR creation to collaborators. The original public comparison is available to the maintainers; no PR was created. [Contribution instructions](https://github.com/ComposioHQ/awesome-claude-skills/blob/master/CONTRIBUTING.md) |
| VoltAgent Awesome Agent Skills | A link-only directory that requires real community use and excludes newly created projects. Revisit after adoption. [Submission rules](https://github.com/VoltAgent/awesome-agent-skills/blob/main/CONTRIBUTING.md) |
| Awesome Claude Skills by travisvn | The maintainer requires adoption evidence and prohibits AI-assisted submissions. [Contribution policy](https://github.com/travisvn/awesome-claude-skills/blob/main/CONTRIBUTING.md) |
| OpenAI | The legacy skill catalog directs authors to the current plugin packaging route. A native marketplace package would need separate validation and review. [Catalog notice](https://github.com/openai/skills) |
| Agent Skills specification | Maintainers explicitly exclude individual skill submissions from the standards repository. [Contribution policy](https://github.com/agentskills/agentskills/blob/main/CONTRIBUTING.md) |
| MCP Registry | Publishes MCP servers with the corresponding metadata and transport. This project ships a file-based Agent Skill. [Registry quickstart](https://modelcontextprotocol.io/registry/quickstart) |
| INTIX supplier listing | A relevant industry channel for box-office and analytics vendors. Its supplier listing establishes neither open posting rights nor eligibility for this project. [Supplier directory](https://intix.org/page/supplier-listing) |

### Submission record

The original [directory request](https://github.com/nodegenie/awesome-agent-skills/issues/25) was updated in place to the new repository name. An unauthenticated read confirmed the new URL and open status. The [prepared Composio comparison](https://github.com/ComposioHQ/awesome-claude-skills/compare/master...FlaiData:awesome-claude-skills:grib/touring-manager-skill) preserves the original touring package and points to the renamed upstream. A submitted issue establishes receipt. Directory acceptance, search ranking and web indexing require separate verification. See the [directory intake format](https://github.com/nodegenie/awesome-agent-skills/blob/main/.github/ISSUE_TEMPLATE/add-skill-repo.yml).
