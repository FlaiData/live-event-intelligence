# Live Event Intelligence runtime evaluation

Fifteen synthetic briefs each ran in a fresh Claude Code session twice. The control had skills disabled. The treatment had the project skill installed. Both received the same business question without the skill name, the same 85-word target and the same offline constraint. Claude Code 2.1.332 used Sonnet at low effort with project settings, restricted tools and no external connectors. All 30 calls completed. The [case file](../tests/fixtures/event-agent-cases.json) contains the original facts, questions and reference answers.

Before inference we recorded the target answers. For response review, the answers were shuffled, stripped of arm labels and compared with the reference answers. Some answers mentioned the skill or a reference explicitly, so complete evaluator blinding was impossible. Tool traces were assessed separately after checking the answers. These are controlled single-turn screening tests on supplied evidence. They do not measure live supplier coverage or causal effects on ticket sales.

| Case | Main result in both answers | Treatment trace |
| --- | --- | --- |
| Single music concert | Break-even at 200. Seek an extension or better evidence before committing. | Skill entry |
| Stand-up | One performance at 8 pm. Check the performance ID across sellers. | Competition |
| Ballet tour | Both shows sold through 60% at T-14. The new show sold 30 fewer tickets. A second dated count is required for velocity. | Skill entry |
| Festival date | Window counts are one and zero. Prefer May 15 conditional on transit access. | Date |
| New market | Paid penetration is 1% and 0.5%. Research the larger market conditionally. | Market |
| Venue | Select accessible venue B with 30 spare seats, subject to confirming the hold. | Skill entry |
| Slow sales | Paid pace is −4/day. Map availability moved separately. | Skill entry |
| Competitor recurrence | Infer an early October window. The treatment used the schema label Predicted. The control used “unconfirmed / expected.” | Predictive and research method |
| Concert marketing | Attributed CPA is $20 and $25. Incremental CPA is unknown. | Marketing |
| Event finances | Contributions after fixed costs are −$1,600, $800 and $2,400. Break-even is 50. | Skill entry |
| CRM audience | 160 unique reachable contacts. No conversion rate is supplied. | Audience |
| International tour | Keep EUR and CAD separate until an FX basis is supplied. Check crossing constraints. | Touring |
| Additional concert | Decline on the assumptions. Incremental contribution is −$550. | No skill call |
| Completed event | 200 net paid, $30 realized yield, 190 scans. Paid attendance requires a reconciliation. | Skill entry |
| No sales history | Neither unavailable seats nor a relative search index establishes paid demand. Obtain paid comparables. | Skill entry |

Both arms returned the principal decision or quantity on 15/15 cases. Exact status terminology improved in the recurrence case. The control's post-event answer then misstated a no-show count, and its concert answer treated 30 additional commitments as potentially sufficient despite uncommitted survey intent. The treatment attributed lower ballet sales to the smaller room without evidence of causation. Those secondary errors matter even where the requested arithmetic was correct.

Claude invoked the skill on 14/15 first attempts. Seven answers opened module references, with eight targeted reads in total. Seven other invocations used only the entry instructions. The second-concert answer did its arithmetic without activating the skill. None of the recorded reads loaded an unrelated module. Absence of a read does not prove a module was applied.

Across 15 cases, the control used 3,610 provider-reported output tokens and the treatment used 8,038. Median wall times were 4.2 and 6.7 seconds respectively under concurrent execution. Both arms often exceeded the word limit and the treatment answers were longer. Results apply to this run and model configuration.

After the missed activation, the skill description added second-show decisions. We ran the original additional-concert prompt in a fresh session with the revised entry point. Claude invoked the skill, read the finance module, and correctly calculated −$550 and the 86 net-new buyers needed to cover fixed costs. It also volunteered an incorrect break-even yield of about $44. With 70 net-new patrons and $5 variable cost, the correct threshold is $3,000 / 70 + $5 = $47.86. The response again exceeded 85 words. This follow-up is outside the original paired totals.

The finance reference then added the retained-yield equation. A fresh targeted question requested the threshold explicitly. Claude activated the skill, identified 70 net-new buyers, $2,450 before fixed cost, a $550 loss after fixed cost and the correct cent-denominated $47.86 threshold. It labeled the pre-fixed figure ambiguously, and rounded the substitution to $3,000 instead of the exact $3,000.20. The trace confirms a Skill call but does not show a separate finance reference read. This run checks one follow-up question and does not change the first-attempt results.

For the independent Codex inspection, including controls for personal skills and read traces, see the [Codex evaluation](codex-validation.md). A production decision still requires source verification, real venue constraints and reconciled operator data.
