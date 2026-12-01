![Touring Manager AI Skill tour planning and ticketing banner](docs/assets/banner.svg)

# Touring Manager AI Skill

[![Offline checks](https://github.com/FlaiData/touring-manager-skill/actions/workflows/test.yml/badge.svg)](https://github.com/FlaiData/touring-manager-skill/actions/workflows/test.yml) [![MIT license](https://img.shields.io/badge/license-MIT-176967)](LICENSE)

An open-source Agent Skill for concert tour planning, competitor research and ticket sales forecasting. Touring managers, booking agents and promoters can compare dates, markets, venues and capacity for music, comedy, ballet and theatre. Give your agent a proposed itinerary, a sales export or a market question. It returns a sourced booking recommendation and the evidence that could change it.

## Quick start

Install once, then ask: **“Research the last four seasons of competing ballet tours. Which markets might they revisit next spring? Show published dates and predictions separately.”**

For an immediate offline example, run this from the installed skill directory with Python 3.9 or later. It prints a Markdown report and requires no account or API key.

```sh
python3 scripts/analyze.py --input examples --as-of 2028-03-01
```

[Read the example report](examples/sample-analysis.md) · [See the ten-task benchmark](references/benchmark.md) · [Prepare your own CSVs](examples/README.md)

## Installation

Choose one destination. Run the corresponding command from your project root for project scope, or from any directory for personal scope. Each clone pins the release candidate in a new directory. Restart the agent after installation.

| Host | Project | Personal |
| --- | --- | --- |
| Claude Code | `.claude/skills/touring-manager-skill` | `~/.claude/skills/touring-manager-skill` |
| OpenAI Codex | `.agents/skills/touring-manager-skill` | `~/.agents/skills/touring-manager-skill` |

**Claude Code, project**
```sh
git clone --depth 1 --branch v1.0.0-rc.1 https://github.com/FlaiData/touring-manager-skill.git .claude/skills/touring-manager-skill
```

**Codex, project**
```sh
git clone --depth 1 --branch v1.0.0-rc.1 https://github.com/FlaiData/touring-manager-skill.git .agents/skills/touring-manager-skill
```

For personal installation substitute the personal destination from the table. In Claude Code use `/touring-manager-skill` or describe the task. In Codex use `$touring-manager-skill` or ask a touring question. [Claude Code installation](https://code.claude.com/docs/en/skills) · [Codex skill discovery](https://developers.openai.com/codex/skills/)

**Claude Agent Skills.** Download `touring-manager-skill.zip` from the release assets. In Claude, enable code execution and upload the ZIP under Customize → Skills. Organization policy may control availability. For other hosts that implement Agent Skills, put the folder in that host's documented skill directory. See the [Claude upload guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude), [Agent Skills specification](https://agentskills.io/specification) and [runtime test record](references/validation.md).

For the Claude API, upload the custom skill to your workspace using the Skills API, then reference its custom skill ID and version in the Messages container with code execution enabled. This release was tested in the CLIs. API and Claude web provisioning are documented separately. [Anthropic API guide](https://platform.claude.com/docs/en/build-with-claude/skills-guide)

## Decisions you can bring

| Ask | What to expect |
| --- | --- |
| Compare three tour strategies by margin, competition and travel | Alternatives, assumptions, route feasibility and the booking decision |
| Analyze my ticket sales export and reassess venue capacity | Paid velocity, sell-through, break-even, capacity constraints and downside |
| Find underserved touring markets within 300 miles of this itinerary | Candidates, evidence of reachable demand, nearby alternatives and coverage gaps |
| Predict competitor dates for my next comedy tour | Historical engagements, rolling holdouts, unannounced return windows and a verification trigger |
| Compare an additional performance with the current plan | Incremental return after displacement, change costs and venue terms |

## Example results

The fictional itinerary starts with three stops. Reordering the flexible dates reduces modeled distance from **373.9 to 217.6 km**. The route still requires new venue holds and confirmation of actual driving times. One market has an announced competitor. In another, four prior visits suggest a March 13–27 return window with only one historical holdout. A candidate city's base contribution is $3,980, with a $520 loss in the downside case. The full report shows the inputs and conditions behind each decision. [Synthetic inputs and results](examples/)

![Dashboard comparing modeled touring outcomes on fictional data](docs/assets/dashboard.svg)

## Research methodology and data sources

The skill keeps historical performances, observations as of the cutoff, announced future dates and unannounced scenarios distinct. It treats missing API results as incomplete coverage. Public seat maps measure availability. Paid sales analysis uses verified counts net of refunds. Each decision identifies its sources, assumptions, confidence and material limitations.

The calculator reads aggregate CSVs. Agents can consult public calendars and search tools they already have, or normalize operator-authorized exports. Excel users can export the specified sheets to CSV. The source guide identifies tested tools, provider access and coverage constraints. [Data source guide](references/sources.md) · [Research method](references/research-methodology.md) · [Forecast method](references/recurrence.md)

## Architecture

![Agent workflow from a touring question to evidence and a decision](docs/assets/architecture.svg)

The host reads the skill description for discovery and loads task-specific references as needed. The local calculator produces repeatable results from the same inputs. The agent handles source verification, genre-specific comparability and conditional decisions. [Skill instructions](SKILL.md) · [Financial and route decisions](references/tour-decisions.md)

## Limits, privacy and roadmap

A geodesic route model omits road geometry, rest rules and venue holds. Recurrence windows describe historical timing and have limited predictive value for a changed production. Keep paid sales, contracts and buyer records local. Before sharing a report, review every source locator and remove private identifiers. The offline calculator makes no network requests.

Next priorities are multi-performance identity, richer coverage-aware recurrence backtests and constrained road-time routing. [Validation and scope](references/validation.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT license](LICENSE)

For historical venue research, the optional Wayback locator returns the nearest capture and its distance from the requested date. Inspect the returned capture before citing an event. [Archive lookup and provider coverage](references/sources.md)
