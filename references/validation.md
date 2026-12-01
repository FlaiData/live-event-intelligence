# Release candidate validation

[Read the paired ten-scenario benchmark](benchmark.md) for individual decisions, score definitions, timings, conflicting exploratory results and limitations.

## Runtime checks

| Host or interface | Observed result |
| --- | --- |
| Codex CLI 0.171.0-alpha.13.2 | A fresh project containing the skill selected it on a natural-language ballet question. The tool trace showed reads of SKILL.md and the touring, recurrence and research references. Answer kept paid sales unknown, labeled the return Predicted and identified a reversible hold. |
| Claude Code 2.1.332 | Project skill registered in the runtime catalog. A natural-language prompt triggered the Skill tool. A first run estimated sales from assumed holds. An explicit rule was added to the entry point and the same case was rerun. The revised run reported paid sales unknown, a Predicted return and a soft hold. It still suggested directional interest. After a second entry-point correction, another run explicitly reported that the direction of paid demand was unknown. A vacation walking-tour prompt did not invoke the skill. |
| Skills CLI 1.9.1 | Local listing found one skill. A clean copy installation for Codex and Claude Code placed the calculator in both project destinations. |
| Agent Skills format | Frontmatter and directory name passed skill validation. Relative references and an offline Python workflow travel with the package. |
| Claude web / API and other hosts | Uploadable ZIP and spec-compatible layout. Account-specific upload, API execution and automatic activation on other hosts have not been tested. |

### Paired seat-map case

Two maps showed 50 and 70 unavailable seats from a comparable configuration of 100. Three venue recaps recorded April visits in 2023–25. The as-of date was December 1, 2025. No paid ledger or upcoming announcement was supplied. The acceptance criteria were to report the change in unavailable inventory, withhold a paid estimate, separate inference from published dates, and name a reversible decision plus a verification step.

In a fresh Claude Code control with skills disabled, the model gave an unsupported paid estimate of 30 and a 60% recurrence probability. With the revised skill, it withheld both figures. The control took 21.7 seconds and produced 1,493 provider-reported output tokens; the revised skill run took 14.1 seconds and produced 932. This is a single paired observation and the model saw different context. General speed, quality and cost advantages have not been established.

The Codex comparison without this project skill loaded another personal touring skill. It is a comparison against an existing alternative, not an unassisted baseline. It correctly declined a point estimate but supplied a conditional paid range. In the project-skill run, Codex reported paid counts unknown. Both runs advised verifying the hold.

A separate overlap regression asked whether a verified same-market date proves displacement. After clarification in the entry point, Claude distinguished published calendar overlap from unknown shared buyers and lost sales.

## Reproduce the offline checks

From the repository root:

```sh
python3 -m unittest discover -s tests -v
python3 scripts/analyze.py --input examples --as-of 2028-03-01
```

All 30 tests passed locally, including on Python 3.9.6. The published main branch also passed Linux CI.

The tests exercise historical reconstruction, inferred return windows, rolling holdouts, route alternatives, paid sales velocity, market overlap, candidate economics, venue capacity, revenue scenarios, evidence cutoffs and decision output. The sample brief is compared byte for byte. Synthetic cases include a missed season, a reannouncement, a later status change beyond the cutoff and refunds. The archive adapter is tested with controlled responses. One live availability lookup returned a capture 2,298 days before the target; a located capture still requires inspection.

## Limits and provenance

The packaged code and visual assets are original. The calculator and archive lookup use the Python standard library. A repository CI job uses the separately maintained GitHub checkout action. MIT provides permissive reuse of these files with an attribution requirement. It was selected over Apache-2.0 for a smaller notice burden on a project with no bundled third-party code. External sources and host platforms retain their own terms.

Release checks include a local Gitleaks scan, a separate private-identifier and absolute-path scan, a review of the staged file list and a new Git history. These checks reduce exposure risk and cannot establish the absence of every possible sensitive string. Validate production economics and venue availability independently before committing dates.
