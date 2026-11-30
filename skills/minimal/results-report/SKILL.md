---
name: results-report
description: >
  Write or review an analysis report, capacity-sizing answer, or GPU and replica estimate from measured results (LLM or agent evals, model comparisons, load and latency tests, cost): what each claim rests on, the data's traps as computed numbers, a chart per claim, and a plain headline. Use for "write a report on these results", "analyze these results", "how many GPUs or replicas do we need for this load", "load test report", "결과 보고서 써줘", "부하 시험 결과 보고서 써줘", "GPU 몇 장 필요한지 정리해줘", "용량 산정해줘". NOT for eval statistics alone (evaluation-analysis), running a load test (load-testing), a launch or hold verdict (evaluation-audit), dashboards (insight-dashboard), or prose-only edits (copydesk).
---

# Results Report

Turn measured results into a report whose every claim, number, and chart is one the data supports at the strength stated. The skill covers the step between computed numbers and prose for any measurement: eval scores, model comparisons, latency and throughput under load, capacity and sizing figures such as how many GPUs or replicas a load needs, cost, and judge agreement. It decides what each claim rests on, which traps the data has, which method and chart carry each claim, and how the report is ordered and checked. It gives no launch or hold verdict; that belongs to `evaluation-audit`.

Neighbors keep their detail. `evaluation-analysis` computes clustered and paired intervals from per-item eval rows, `load-testing` runs tests and owns the step-table rules, `copydesk` owns sentences, and `gigio-figures`, when installed, owns how every chart looks: form construction, palette, type, labels, denominators, and rendering. A review request returns findings instead of a rewrite. A short chat answer that reports results uses the frame, the traps, and the claim words, and skips the report structure. The medium follows the request.

## Working notes come before prose

Keep working notes beside the report or in a scratch location; the report is written from them, and the final check reads them. Before any difference is computed, the notes hold the frame, 8 to 12 lines or 3 for a chat answer, and the attempted, completed, and failed counts for every compared row. Then, in any order: the trap ledger for the data types present, the estimate, interval name, and chart form for each claim that has an uncertainty question, one strength word per claim, and the self-check results. The ledger and the trap computations stay in the notes; the report carries only the conclusions they change.

Read [frame](references/frame.md) for the frame fields: the decision and its threshold, the sentences the reader hopes to say, the unit and design, the grain available, the compared rows with their conditions, and what the decision needs that the data lacks. An unstated criterion becomes a stated assumption, and a choice made after seeing the data is labelled post hoc. Reconcile the counts before computing any rate, percentile, or mean; a denominator that differs between sections or compared rows is fixed or explained before it reaches prose, and an earlier summary or draft is a claim to check against the rows.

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
| Sizing, GPU or replica counts, converted or fitted numbers | A number not measured under the stated condition | [capacity extrapolation](references/traps/capacity-extrapolation.md) |
| Multi-step agent tasks | Trials, tool calls, budgets | [agent traces](references/traps/agent-traces.md) |
| Rows that differ in more than the studied factor | Model, route, effort, hardware, harness, or date differ | [mixed conditions](references/traps/mixed-conditions.md) |
| Three or more systems, many metrics or categories | Rankings or many tests | [ranks and many comparisons](references/traps/ranks-and-many-comparisons.md) |

Each applicable trap leaves a computed number in the trap ledger. A rule recalled without its number has not been checked, and an agent that knows a rule still misses it on real data unless the number is on the page. For every percentile the report states, the ledger holds one row per condition and run:

| Condition | Runs | q | n completed per run | n × (1 − q) above it | k over threshold, failures included | Supports |
| --- | --- | --- | --- | --- | --- | --- |
| 8 users | r1 | p99 | 140 | 1.4 | 0 | neither: fewer than 10 above |
| 64 users | r1 | p95 | 2,400 | 120 | 44, 3 of them timeouts | observed in one run |
| 64 users | r1 to r3 | p95 | 2,400 | 120 | 44, 39, 47 | held in every run |

Fewer than about 10 observations above a percentile support neither a pass nor a fail. Requests inside one run share one system state, so a bound computed over them describes that run and supports "observed in one run", never "demonstrated"; the [latency](references/traps/latency-and-throughput-tails.md) and [failures](references/traps/failures-and-censoring.md) files hold the rest. Across load steps, put the percentiles side by side with their tail counts: a percentile that falls as load rises, at small tail counts, is noise and supports no operating point. If a computed number shows that a trap does not apply, write nothing about it in the report.

## Method and chart

Read [interval choice](references/methods/interval-choice.md) when a claim needs an interval or a test, and [resolution](references/methods/resolution.md) when a result is inconclusive or the report would say "no difference". Read [charts by question](references/charts/by-question.md) to choose the form for each reader question and [encoding and captions](references/charts/encoding-and-captions.md) for what the marks, intervals, and captions must say. This skill decides the question, the quantity on each axis, the mark unit, the uncertainty encoding, scales, reference lines, facets, and captions; `gigio-figures`, when installed, decides how they look.

Delete from the report every interval, test, bound, or fit that no decision sentence in the report uses; computing it in the notes is fine.

## Claim strength

Tag every claim in the notes with one word, and use the word in prose only with its evidence present. [Headline and claims](references/report/headline-and-claims.md) covers verbs such as "verified" and the borderline case.

| Word | Evidence required |
| --- | --- |
| Observed in one run | One run, however many requests or items it holds |
| Measured | Observed in the stated runs, with n and K |
| Held in every run | K of 3 or more, all on one side, margin larger than the run-to-run range |
| Demonstrated | A statistical criterion stated before reading the data, met over independent units: items sampled independently, or 3 or more independent runs; never requests inside one run |
| Borderline, not resolved | The point estimate passes and the bound does not, or 2 or fewer observations flip the verdict |
| Derived | Computed from measurements under a stated assumption |
| Not measured | No data under the stated condition |

Wrong: "One closed-loop run demonstrated that one replica handles 64 users within the 2 s p95 budget (Clopper-Pearson upper bound 2.4%)." / "단일 실행으로 64명 처리를 입증했다."
Right: "In one run, one replica kept p95 under 2 s at 64 users, with 44 of 2,400 requests over 2 s. A second and third run would show whether that holds."

## Report

The first screen holds only the answer to the decision question, the condition it depends on, and the strength word, with one number per claim and its unit, in one or two sentences that stay true when quoted alone. Test names, p-values, bracketed intervals, trap tables, and methods go lower: n and K in an evidence line or the evidence table, each trap that changes a claim as one sentence beside that claim, and computations in the methods section. Read [structure](references/report/structure.md) for the section order: conclusion, main chart, evidence table, limits, secondary views, not measured, open questions, methods.

## Check before delivery

Read [self-check](references/report/self-check.md) and confirm, from the notes and the rendered output, that this consistency check passes; a verdict on the result belongs to `evaluation-audit`:

- the trap ledger has a row for every percentile and rate the report states, with n and the tail count filled in from the data;
- every prose number comes from one computed table, and the headline numbers were recomputed from rows;
- every strength word matches its evidence, a single run carries "observed in one run" or "measured once", and every caveat carries its number and applies to this data;
- every interval, test, bound, or fit left in the report is used by a decision sentence;
- derived numbers are marked as derived wherever they appear, including tiles and chart points;
- the page was rendered and viewed: labels legible, nothing clipped, no table cut off at the right edge at desktop width, threshold visible, captions complete;
- the first screen contains no test name, p-value, bracketed interval, or trap table.

## Synthetic example

Before, for two configurations with three runs of 300 requests each and a 2 s p95 threshold: "Config B passes the latency target with p95 1.64 s (95% CI 1.51–1.77, Welch t-test p = 0.03 vs A), verified across 3 reps."

After: "Config B stayed under the 2 s p95 target in every run, at 1.6 to 1.7 s; config A missed it in two of three runs. Three runs show that B held, not how often it would miss."
Evidence line: 300 requests per run, 15 above each p95; one timeout in B run 2 counted at the 30 s timeout; per-run values in the table.

Read [sources](references/sources.md) when maintaining this package.
