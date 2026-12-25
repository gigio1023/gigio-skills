---
name: results-report
description: >
  Write or review reports from evals, load tests or cost/GPU sizing. Use for "analyze these results", "size this workload", "결과 보고서 써줘", "GPU 몇 장", "용량 산정해줘". NOT for per-sample statistical checks (evaluation-analysis), running load tests (load-testing), verdicts (evaluation-audit) or prose edits (clear-writing).
---

# Results Report

Turn measured results into a report whose every claim, number, and chart is one the data supports at the strength stated. The report gives no launch or hold verdict.

Other skills are optional. When available, use `evaluation-analysis` for paired or clustered intervals, `load-testing` for running tests, `evaluation-audit` for a separate verdict, `clear-writing` for prose, and `gigio-figures` for choosing and drawing figures. Otherwise use the methods here and state what the data cannot establish. A review request returns findings instead of a rewrite. A short chat answer that reports results uses the frame, the traps, and the claim words, and skips the report structure. The medium follows the request.

## Working notes come before prose

Record the comparison conditions, eligible attempts, exclusions and outcomes for each row before computing differences. Keep the checks, estimates, uncertainty and chart choices in working notes proportional to the request. Surface the assumptions and missing outcomes that could reverse the conclusion. Before reporting a surprising result, such as a ceiling score, a plain baseline beating a specialized system or an unusually fast run, read the raw traces and say what produced it, or say that it is unexplained. When possible, show how many missing cases would change the ranking or cross the threshold. When the run folder holds a run-gate record, start from its conditions table and carry accepted risks into the limits; without one, state which lines were unchecked.

For shared items, compare wins and losses on matched cases and identify unpaired cases before interpreting an average. Distinguish a judge rating from a verified outcome or a human reference label. Keep a measured throughput separate from capacity inferred for another load or machine.

Read [frame](references/frame.md) for the frame fields: the decision and its threshold, the sentences the reader hopes to say, the unit and design, the grain available, the compared rows with their conditions, and what the decision needs that the data lacks. An unstated criterion becomes a stated assumption, and a choice made after seeing the data is labelled post hoc. Reconcile the counts before computing any rate, percentile, or mean; a denominator that differs between sections or compared rows is fixed or explained before it reaches prose, and an earlier summary or draft is a claim to check against the rows.

## Traps: compute the number, then decide

Read only the rows whose data type is present in the input.

| Data present | Applies when | Reference |
| --- | --- | --- |
| Pass rates, accuracy, success against a target | Any rate or count of successes | [binary accuracy](references/traps/binary-accuracy.md) |
| Two or more systems on the same items or workload | Shared items, tasks, traces, or workload | [paired comparison](references/traps/paired-comparison.md) |
| Repeats, or a single run | K is 1, K is small, or repeats are pooled | [repeats and single runs](references/traps/repeats-and-single-runs.md) |
| Latency or throughput percentiles | Any percentile at p90 or above, or a latency threshold | [latency and throughput tails](references/traps/latency-and-throughput-tails.md) |
| Failures, timeouts, exclusions | Any failure, timeout or exclusion, even with a response | [failures and censoring](references/traps/failures-and-censoring.md) |
| Cost, ratios, speedups, per-GPU figures | Any ratio or spend comparison | [cost and ratios](references/traps/cost-and-ratios.md) |
| Model-judge scores, rater comparisons | A judge produced scores or two raters are compared | [judge agreement](references/traps/judge-agreement.md) |
| Sizing, GPU or replica counts, converted or fitted numbers | A number not measured under the stated condition | [capacity extrapolation](references/traps/capacity-extrapolation.md) |
| Multi-step agent tasks | Trials, tool calls, budgets | [agent traces](references/traps/agent-traces.md) |
| Rows that differ in more than the studied factor | Model, route, effort, hardware, harness, or date differ | [mixed conditions](references/traps/mixed-conditions.md) |
| Three or more systems, many metrics or categories | Rankings or many tests | [ranks and many comparisons](references/traps/ranks-and-many-comparisons.md) |

Each applicable trap leaves a computed number in the trap ledger. A rule recalled without its number has not been checked, and an agent that knows a rule still misses it on real data unless the number is on the page. For every percentile the report states, the ledger holds one row per condition and run.

For a target requiring success within a deadline, A counts all eligible attempts and k counts each missed target once. For a success-only latency percentile, n counts timed successes. Its nominal tail size n × (1 − q) can differ from the actual count above the sample percentile.

| Condition | Run | q | n timed successes | Nominal tail | k / A missed target | Supports |
| --- | --- | --- | --- | --- | --- | --- |
| 8 users | r1 | p99 | 140 | 1.4 | 0 / 140 | too few for a percentile verdict |
| 64 users | r1 | p95 | 2,397 | 119.85 | 44 / 2,400 | observed in one run |
| 64 users | r2 | p95 | 2,400 | 120 | 39 / 2,400 | observed in one run |
| 64 users | r3 | p95 | 2,400 | 120 | 47 / 2,400 | observed in one run |

The second row has 41 late successes and 3 timeouts. A nominal tail below about 10 is too small for a pass or fail based on the sample percentile. Requests inside one run share one system state, so a bound computed over them describes that run and supports "observed in one run", never "demonstrated"; the [latency](references/traps/latency-and-throughput-tails.md) and [failures](references/traps/failures-and-censoring.md) files hold the rest. Across load steps, put the percentiles side by side with their tail counts: a decrease at small tail sizes may be noise and cannot establish an operating point. If a computed number shows that a trap does not apply, write nothing about it in the report.

## Method and chart

Read [interval choice](references/methods/interval-choice.md) when a claim needs an interval or a test, and [resolution](references/methods/resolution.md) when a result is inconclusive or the report would say "no difference". Hand each figure to `gigio-figures`, when installed, as a brief: the reader's question, the claim with its strength word, the rows and source file, the unit and denominator, the conditions that differ, whether an interval could change the decision and at which sampling unit, and what the figure must not imply. That skill chooses the encoding, colors and framing. Without it, use [charts by question](references/charts/by-question.md) and [encoding and captions](references/charts/encoding-and-captions.md).

Show counts or per-run values, with no interval by default. Add an interval, test, bound, or fit only when a verdict in the report turns on it; a correctly computed one that changes nothing stays in the notes.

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
Right: "At 64 users on one replica, 44 of 2,400 attempts missed the 2 s success deadline in one run. Of these, 41 succeeded late and 3 timed out."

## Report

The first screen holds only the answer to the decision question, what produced it, the condition it depends on, and the strength word, with one number per claim, its unit and its baseline, in two or three sentences that stay true when quoted alone. Test names, p-values, bracketed intervals, trap tables, and statistical methods go lower: n and K in an evidence line or the evidence table, each trap that changes a claim as one sentence beside that claim, and computations in the methods section. Read [structure](references/report/structure.md) for the section order: conclusion and cause, how the test was built, main chart, evidence table, limits, secondary views, not measured, open questions, statistical methods. When distilling results into an academic paper draft or peer-review rebuttal, also apply [paper distillation audit](references/report/paper-distillation-audit.md) (One Ping, Claim-Evidence 1:1 Matrix, Lipton mathiness/suitcase-word scrub, and 5-reviewer red-team).

## Check before delivery

Read [self-check](references/report/self-check.md) and confirm, from the notes and the rendered output, the following:

- the trap ledger has a row for every percentile and rate the report states, with the percentile population and nominal tail size separate from each rate’s numerator and denominator;
- prose, tables, chart points and captions agree with the same computed rows, and the headline numbers were recomputed from source observations;
- every strength word matches its evidence, a single run carries "observed in one run" or "measured once", and every caveat carries its number and applies to this data;
- every interval, test, bound, or fit left in the report is used by a decision sentence;
- derived numbers are marked as derived wherever they appear, including tiles and chart points;
- for a visual artifact, inspect the render for legible labels, clipped tables, visible thresholds and complete captions. When `gigio-figures` drew it, run `uv run --no-project python scripts/check_report_figures.py report.md out/*.figure.json` (fallback: system `python3`) and `audit_figure.py deliver` so cross-figure colors, single-run claim words, and `claim_read` all agree. State when rendering or inspection was unavailable;
- the first screen states the cause or says it is unknown, and contains no test name, p-value, bracketed interval, or trap table.

## Synthetic examples

Of 2,500 eligible attempts, 101 timed out and 23 succeeded after the deadline. The missed-target rate was 124 / 2,500 = 4.96%. With a maximum of 5%, two more late successes in place of timely ones would have crossed the limit. A success-only percentile uses 2,399 timed successes if every success has a timestamp. This single run cannot establish sustained capacity.

Before, for two configurations with three runs of 300 requests each, server logs and a 2 s p95 threshold: "Config B passes the latency target with p95 1.64 s (95% CI 1.51–1.77, Welch t-test p = 0.03 vs A), verified across 3 reps."

After: "Config B’s success-only p95 stayed under 2 s in every run, at 1.6 to 1.7 s. Config A’s exceeded 2 s in two of three runs, both with a growing request queue in the server log. Future failure rates remain unknown."
Evidence line: 300 attempts per run. B run 2 had 299 timed successes and one timeout at 30 s. Its success-only p95 has a nominal tail of 14.95. The timeout counts against the success deadline. Per-run values appear in the table.

Read [sources](references/sources.md) when maintaining this package.
