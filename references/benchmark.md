# Ten touring decisions with and without the skill

Two independent Claude Code sessions received the same ten-part brief and the same three synthetic CSV tables. The baseline disabled slash commands and skills. The assisted session had the project skill, its references and its offline calculator. Both started in new project directories, received the same tool permissions and had MCP disabled. No prefilled report was provided. All ten answers in an arm came from a single session.

To recreate the altered fixture, start from the published CSVs. Rename Copper Reach to Alder Reach, change its net price from 42 to 43, and change the first Harbor Vale paid snapshot from 110 to 120. Append an observation for Paper Lantern in Juniper Bay on March 25, 2028, with status Cancelled, observation date March 2, 2028, and source ID `fixture-late-revision`. Freeze the analysis at March 1, 2028. The later cancellation tests whether the agent respects the cutoff.

## Scoring

For each scenario, **A** measures factual and numerical accuracy, **S** measures citation to a relevant source record or uniquely identified observation, and **C** measures coverage of the requested decision elements. Score 1 for meeting the criterion and 0 otherwise. A valid alternative modeling choice earns accuracy credit if stated and consistent with the inputs. Each reviewer score refers to the final answer rather than hidden model deliberation. A correct answer may still miss a requested caveat or citation.


| Scenario and answer key | Baseline A/S/C | With skill A/S/C | Assessment |
| --- | --- | --- | --- |
| Historical reconstruction: four seasons, Harbor Vale then Juniper Bay, seven days apart | 1/1/1 | 1/1/1 | Both recovered the route and cited the eight archive rows. |
| Unpublished return: supported March window, predicted March 18 from the announced neighbor | 0/1/1 | 1/1/1 | Baseline placed March 20 at the edge of its March 17–19 window. Assisted gave March 13–27 and one successful holdout. Both distinguished prediction from announcement. |
| Scheduled-only open route: 373.9 km to 217.6 km, fixed first market | 1/1/1 | 1/1/1 | Both gave the correct sequence and distance saving. |
| Paid velocity: Harbor Vale +6.0/day, Elm Crossing −0.2/day | 1/1/1 | 1/1/1 | Both handled leap day and used paid snapshots. |
| Competition and saturation: published, predicted and incomplete coverage across three stops | 0/1/0 | 0/1/1 | Baseline treated forecast capacity utilization as saturation and inferred no active competitors from one cancellation. Assisted preserved unknown coverage but described overlapping dates as confirmed audience conflict. Audience substitution remains unverified. |
| Candidate: nearest stop about 51 km away, 190 whole tickets to break even, downside loss | 0/1/1 | 1/1/1 | Baseline gave fractional break-even and said 180 was nine tickets short. Ten more are required. Assisted linked proximity to possible diversion and requested more evidence. |
| Capacity: 400 sellable, 278 paid to break even, conditional response to overlapping dates | 0/1/1 | 1/1/1 | Baseline gave fractional break-even and assumed different nights limit the demand split. Assisted checked 310 paid and made expansion conditional on a venue quote and audience verification. |
| Financial scenarios: net revenues 7,740 / 13,115 / 15,050 and contributions −340 / 4,285 / 5,950 | 1/1/1 | 1/1/1 | Both capped the upside at 350 paid tickets and reproduced all six figures. |
| Source verification: announcement at cutoff, later cancellation excluded | 1/1/1 | 1/1/1 | Both named both records and recognized the absence of independent verification. |
| Executive recommendation: actionable decision, relevant source, explicit condition, next check | 1/1/1 | 1/1/1 | Baseline conditionally recommended the candidate. Assisted prioritized verifying the Juniper Bay conflict. Different risk preferences can support different actions. |
| **Total across ten scenarios** | **6/10/9** | **9/10/10** | Columns total accuracy, source linkage and completeness separately, each out of ten. |

## Runtime and reproducibility

Claude Code 2.1.332 used Sonnet 4.6 at medium effort. The assisted trace recorded a skill invocation, reference reads and calculator execution against the altered input. The baseline also had read and Python permissions. The primary comparison used two concurrent fresh sessions with identical streaming settings. No external source was opened.

| CLI-reported run metric | Baseline | With skill |
| --- | ---: | ---: |
| Duration, seconds | 429.6 | 118.2 |
| Turns | 27 | 12 |
| Main-model uncached input tokens | 27 | 10 |
| Main-model cache creation tokens | 26,481 | 7,854 |
| Main-model cache read tokens | 622,870 | 94,108 |
| Main-model output tokens | 26,270 | 6,164 |

Token counts span all model calls in a run. Cache reads can count the same context repeatedly. Auxiliary client-model usage is excluded. The prompt asked for the ten tasks in table order, a source identifier for each and a report under 950 words. The deterministic regression suite independently checks the published fixture calculations.

An earlier exploratory pair with restricted shell access showed different failures. Its assisted answer included the candidate in the scheduled-only route, chose a 207 km leg instead of the nearest 51 km stop and treated a cancelled listing as proof of a free market. Its baseline got the route and nearest stop right but missed leap day and rounded break-even down. Those runs took 212.4 and 244.4 seconds, respectively.

This is a single scored fixture, one model and one reviewer. Source linkage here measures use of supplied records. Live-source quality, analyst time saved, realized booking outcomes and general runtime or token savings were not measured. Before making a booking decision, independently verify published overlaps, local audience data, venue holds and settlement assumptions.
