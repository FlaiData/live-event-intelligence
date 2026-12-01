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

## Distribution channels

| Channel | Procedure and fit |
| --- | --- |
| Skills.sh | Genuine installs through the Skills CLI feed aggregate discovery telemetry. The directory documents automatic discovery. Listing and rankings must be checked independently. [Directory FAQ](https://www.skills.sh/docs/faq) |
| SkillsMP | Indexes public GitHub skills and links to source. An accessible project with clear domain terms is discoverable in principle. [Directory methodology](https://skillsmp.com/) |
| Composio Awesome Claude Skills | The Business & Marketing category accepts tested, documented workflows. Check open PRs for duplicates, include a functional skill folder, add an alphabetical README entry and describe the use case and verification. [Contribution instructions](https://github.com/ComposioHQ/awesome-claude-skills/blob/master/CONTRIBUTING.md) |
| VoltAgent Awesome Agent Skills | A link-only directory that requires real community use and excludes newly created projects. Revisit after adoption. [Submission rules](https://github.com/VoltAgent/awesome-agent-skills/blob/main/CONTRIBUTING.md) |
| Awesome Claude Skills by travisvn | The maintainer requires adoption evidence and prohibits AI-assisted submissions. [Contribution policy](https://github.com/travisvn/awesome-claude-skills/blob/main/CONTRIBUTING.md) |
| OpenAI | The legacy skill catalog directs authors to the current plugin packaging route. A native marketplace package would need separate validation and review. [Catalog notice](https://github.com/openai/skills) |
| Agent Skills specification | Maintainers explicitly exclude individual skill submissions from the standards repository. [Contribution policy](https://github.com/agentskills/agentskills/blob/main/CONTRIBUTING.md) |
| MCP Registry | Publishes MCP servers with the corresponding metadata and transport. This project ships a file-based Agent Skill. [Registry quickstart](https://modelcontextprotocol.io/registry/quickstart) |
| INTIX supplier listing | A relevant industry channel for box-office and analytics vendors. Its supplier listing establishes neither open posting rights nor eligibility for this project. [Supplier directory](https://intix.org/page/supplier-listing) |

### Community submission copy

PR title: `Add Touring Manager AI skill`

Touring teams comparing two dates need to know which competing shows have a published date and which are plausible returns inferred from prior seasons. This skill reconstructs the historical itinerary, checks source coverage and compares the options against ticket pace, sellable capacity and route constraints. The synthetic examples let a reviewer reproduce the calculations without private sales records or paid API access.

Proposed directory entry:

```markdown
- [Touring Manager AI](./touring-manager-skill/) - Compares tour dates, competitor recurrence, ticket demand and route economics for live entertainment teams.
```

When filing, attach the exact tested version, platform evidence and immutable upstream release. Report submitted, accepted and indexed as separate outcomes.

## Release distribution record

The published repository was fetched by Skills CLI 1.9.1. Listing the repository returned one installable skill. A direct check of the corresponding Skills.sh web listing displayed a missing-skill message, so directory indexing remains unverified.

The [NodeGenie directory submission](https://github.com/nodegenie/awesome-agent-skills/issues/25) uses its public repository-submission template. Acceptance is pending maintainer review.

Composio restricts pull-request creation to collaborators. The [prepared contribution](https://github.com/ComposioHQ/awesome-claude-skills/compare/master...FlaiData:awesome-claude-skills:grib/touring-manager-skill) remains available for inspection. No pull request was created there.
