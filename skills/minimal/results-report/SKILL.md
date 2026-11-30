---
name: results-report
description: >
  Write or review an analysis report of measured results (LLM or agent evals, model comparisons, load and latency tests, capacity sizing, cost) with what each claim rests on, the data's traps as computed numbers, a chart per claim, and a plain headline. Use for "write a report on these results", "analyze these results", "load test report", "결과 보고서 써줘", "부하 시험 결과 보고서 써줘", "결과 분석해서 정리해줘". NOT for eval statistics alone (evaluation-analysis), running a load test (load-testing), a launch or hold verdict (evaluation-audit), dashboards (insight-dashboard), or prose-only edits (copydesk).
---

# Results Report

Turn measured results into a report whose every claim, number, and chart is one the data supports at the strength stated. The skill covers the step between computed numbers and prose for any measurement: eval scores, model comparisons, latency and throughput under load, capacity figures, cost, and judge agreement. It decides what each claim rests on, which traps the data has, which method and chart carry each claim, and how the report is ordered and checked. It gives no launch or hold verdict; that belongs to `evaluation-audit`.

Neighbors keep their detail. `evaluation-analysis` computes clustered and paired intervals from per-item eval rows, `load-testing` runs tests and owns the step-table rules, `copydesk` owns sentences, and a chart style skill, when the harness provides one, owns palette and mark styling. A review request returns findings instead of a rewrite. A short chat answer that reports results uses the frame, the traps, and the claim words, and skips the report structure. The medium follows the request.

## Working notes come before prose

Keep working notes beside the report or in a scratch location; the report is written from them, and the final check reads them. Before any difference is computed, the notes hold the frame, 8 to 12 lines or 3 for a chat answer, and the attempted, completed, and failed counts for every compared row. Then, in any order: the trap ledger for the data types present, the estimate, interval name, and chart form for each claim that has an uncertainty question, one strength word per claim, and the self-check results.

Read [frame](references/frame.md) for the frame fields: the decision and its threshold, the sentences the reader hopes to say, the unit and design, the grain available, the compared rows with their conditions, and what the decision needs that the data lacks. An unstated criterion becomes a stated assumption, and a choice made after seeing the data is labelled post hoc.

Reconcile the counts before computing any rate, percentile, or mean. A denominator that differs between sections or between compared rows is fixed or explained before it reaches prose. An earlier summary or draft is a claim to check against the rows, not a source.

## Traps: compute the number, then decide

Read only the rows whose data type is present in the input.

| Data present | Applies when | Reference |
| --- | --- | --- |
| Pass rates, accuracy, success against a target | Any rate or count of successes | [binary accuracy](references/traps/binary-accuracy.md) |
| Two or more systems on the same items or workload | Shared items, tasks, traces, or workload | [paired comparison](references/traps/paired-comparison.md) |
| Repeats, or a single run | K is 1, K is small, or repeats are pooled | [repeats and single runs](references/traps/repeats-and-single-runs.md) |
| Latency or throughput percentiles | Any percentile at p90 or above, or a latency threshold | [latency and throughput tails](references/traps/latency-and-throughput-tails.md) |
| Failures, timeouts, exclusions | Attempted differs from completed | [failures and censoring](references/traps/failures-and-censoring.md) |
| Cost, ratios, speedups, per-GPU figures | Any ratio or spend comparison | [cost and ratios](references/traps/cost-and-ratios.md) |
| Model-judge scores, rater comparisons | A judge produced scores or two raters are compared | [judge agreement](references/traps/judge-agreement.md) |
| Sizing, supported users, converted or fitted numbers | A number not measured under the stated condition | [capacity extrapolation](references/traps/capacity-extrapolation.md) |
| Multi-step agent tasks | Trials, tool calls, budgets | [agent traces](references/traps/agent-traces.md) |
| Rows that differ in more than the studied factor | Model, route, effort, hardware, harness, or date differ | [mixed conditions](references/traps/mixed-conditions.md) |
| Three or more systems, many metrics or categories | Rankings or many tests | [ranks and many comparisons](references/traps/ranks-and-many-comparisons.md) |

Each applicable trap leaves a computed number in the trap ledger. A rule recalled without its number has not been checked, and an agent that knows a rule still misses it on real data unless the number is on the page. For every percentile the report states, the ledger holds one row per condition and run:

| Condition | Run | q | n completed | n × (1 − q) above it | k over threshold, failures included | Supports |
| --- | --- | --- | --- | --- | --- | --- |
| 8 users | r1 | p99 | 140 | 1.4 | 0 of 140 | neither: fewer than 10 above |
| 64 users | r1 | p95 | 2,400 | 120 | 44 of 2,400, 3 of them timeouts | pass: upper bound 2.4%, under 5% |

Fewer than about 10 observations above a percentile support neither a pass nor a fail, and a pass is demonstrated only when the one-sided 95% upper bound on k / n is at or below 1 − q; the [latency](references/traps/latency-and-throughput-tails.md) and [failures](references/traps/failures-and-censoring.md) files hold the rest. Across load steps, put the percentiles side by side with their tail counts: a percentile that falls as load rises, at small tail counts, is noise and supports no operating point. If a computed number shows that a trap does not apply, write nothing about it in the report.

## Method and chart

Read [interval choice](references/methods/interval-choice.md) when a claim needs an interval or a test, and [resolution](references/methods/resolution.md) when a result is inconclusive or the report would say "no difference". Every interval or test shown supports a claim in the report; none appears for reference. Read [charts by question](references/charts/by-question.md) to choose the form for each reader question and [encoding and captions](references/charts/encoding-and-captions.md) for what the marks, intervals, and captions must say. This skill decides the question, the quantity on each axis, the mark unit, the uncertainty encoding, scales, reference lines, facets, and captions; a chart style skill, when present, decides the rest.

## Claim strength

Tag every claim in the notes with one word, and use the word in prose only with its evidence present.

| Word | Evidence required |
| --- | --- |
| Measured | Observed in the stated runs, with n and K |
| Held in every run | K of 3 or more, all on one side, margin larger than the run-to-run range |
| Demonstrated | A stated statistical criterion is met |
| Borderline, not resolved | The point estimate passes and the bound does not, or 2 or fewer observations flip the verdict |
| Derived | Computed from measurements under a stated assumption |
| Not measured | No data under the stated condition |

Read [headline and claims](references/report/headline-and-claims.md) for verbs such as "verified" and for the borderline case.

## Report

The headline answers the decision question in one or two sentences: the answer, the condition it depends on, and the strength word, with one number per claim and its unit. It stays true when quoted alone. Test names, p-values, and bracketed intervals stay out of it; n, K, and the interval go in an evidence line below it or in the evidence table. Read [structure](references/report/structure.md) for the section order: conclusion, main chart, evidence table, limits with their numbers, secondary views, not measured, open questions, methods.

## Check before delivery

Read [self-check](references/report/self-check.md) and confirm, from the notes and the rendered output:

- the trap ledger has a row for every percentile and rate the report states, with n and the tail count filled in from the data;
- every prose number comes from one computed table, and the headline numbers were recomputed from rows;
- every strength word matches its evidence, and every caveat carries its number and applies to this data;
- every interval or test shown supports a claim;
- derived numbers are marked as derived wherever they appear, including tiles and chart points;
- the page was rendered and viewed: labels legible, nothing clipped, threshold visible, captions complete;
- the headline contains no test name, p-value, or bracketed interval.

This is a consistency check; a verdict on the result belongs to `evaluation-audit`.

## Synthetic example

Data: two configurations, three runs each of 300 requests, threshold p95 at most 2 s, one timeout in config B.

Before: "Config B passes the latency target with p95 1.64 s (95% CI 1.51–1.77, Welch t-test p = 0.03 vs A), verified across 3 reps."

After: "Config B stayed under the 2 s p95 target in every run, at 1.6 to 1.7 s; config A missed it in two of three runs. Three runs show that B held, not how often it would miss."
Evidence line: 300 requests per run, 15 above each p95; one timeout in B run 2 counted at the 30 s timeout; per-run values in the table.

Read [sources](references/sources.md) when maintaining this package.
