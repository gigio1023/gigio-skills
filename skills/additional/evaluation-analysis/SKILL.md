---
name: evaluation-analysis
description: >
  Analyze per-sample eval rows, paired diffs, exclusions and uncertainty. Use for "compare these runs", "is the difference real", "eval 결과 분석해줘", "카테고리별 차이". NOT for eval design (evaluation-design), verdicts (evaluation-audit), runs (evaluation-operations) or reports (results-report).
---

# Evaluation Analysis

Use the project's existing calculations when they preserve item identity, exclusions, pairing and uncertainty. Verify the headline from the underlying rows. If those calculations are missing or suspect, use the bundled script as a check. An item is one case and a sample is one answer to that case. Report what changed and what the comparison can support.

The analysis is read-only on result records. Write derived tables, scripts, and reports to a location the user names or to a scratch directory, never over raw results. Rerunning the eval or the grader is outside this skill; when an input is missing, say which one and what would supply it.

## Declare before looking at differences

Before computing any difference, write down the models and pairs with the baseline of each, the metric and its denominator, the key that identifies a row, the cluster column, the category family, and the interval level. A choice made after seeing which version looks significant is exploratory and labelled so. Choose the method from the design (paired items, clustered items, K samples per item), not from a diagnostic test's p-value, and report the planned result even when another method would look better.

## Grain and outcomes first

Match requested items and repetitions to result rows by stable keys, including the case-set revision. A results file alone cannot reveal an item missing from every run. If 12 answers were requested and 10 graded, show both counts and what happened to the other two. The script infers its item universe from observed records. Check the request manifest separately when available.

- Assert that the key (model, item, sample) is unique and compare the row count with models x items x K. Rows appended twice, missing (model, item) pairs, and items with fewer samples change every later number; find where they came from before dropping anything.
- Count outcome classes per model and partition every status explicitly: validly graded (`--ok-status`), system/model failures kept in the denominator under an explicit polarity score (`--system-fail-status` with `--system-fail-score`, e.g. `0.0` for capability timeouts or `1.0` for defense crashes so a crashing defense never looks safe), and instrument errors (`--exclude-status`, e.g. `grader_error`, `infra_error`) excluded listwise across paired models with Manski sensitivity bounds reported beside the rate. Check that a harness default did not already collapse no-answer or timeout rows into 0.
- Compare row counts before and after any join with item metadata; a join that adds rows has a repeated key on one side.
- Compute a rate from item scores and combined counts. An average of category averages is a different estimand (the macro mean) and is used only when stated.

Read [grain and outcomes](references/grain-and-outcomes.md) for the checks, the missingness questions, and the harness defaults that hide each problem.

## Unit, clusters, and pairing

- Average each item's K samples into one item score before any standard error. Pooling K x N rows treats samples of one item as independent and understates the standard error.
- When items come in groups that share construction (a template, a seed behavior, a passage, a source document, a conversation), use the clustered standard error at the highest such level, report the cluster count C beside the item count, and take the interval from t(C-1) or a cluster bootstrap.
- Compare two models on the same items through the paired item-level difference, clustered the same way, and report the correlation of their item scores. Never decide by whether two per-model intervals overlap: overlapping intervals can hide a clear paired difference.

Read [clusters and pairing](references/clusters-and-pairing.md) when choosing the cluster level, when clusters or items are few, when comparing more than two models, and for the noise split.

## Interpretation of paired changes

Count higher, lower and unchanged item means on shared graded items. With one binary correctness label per item, higher means a recovered answer and lower means a lost answer. With repeats or continuous scores, report the size and direction of change. An increase in an error rate is a regression. Equal means can conceal different answers. Keep unpaired items and missing grades visible.

Inspect a mix of losses, gains and stable controls. Match the same case version and follow the first observable difference through input, retrieval, answer, parser and judge. An older citation might reflect a stale index, an ambiguous date or a stale grading key. Distinguish observed differences from causal hypotheses. Check that the reference answer and scoring rule match across runs. Where replay is authorized, hold retrieved candidates fixed or parse the same stored output with each parser. Repeat a stochastic step before attributing a recovery to the change. A pair of named transitions does not establish the status of the remaining cases. Do not use hand-picked examples to estimate frequency.

## Categories and multiplicity

Declare the category family before testing. Test each category with its paired, cluster-aware p-value, then apply Holm when any single false claim is costly, as in a report naming which categories regressed, or Benjamini-Hochberg when screening which categories to investigate. Label every cut outside the family exploratory. A small category keeps its own interval with its own cluster count, and a category with fewer than two clusters supports counts, not a clustered interval. Read [categories and multiplicity](references/categories-and-multiplicity.md) before reporting per-category results.

## Effects in natural units

Report a rate difference in percentage points with its interval, item count, and cluster count. Cohen's d, odds ratios, and log-odds are added on request and placed beside the points, because a reader acts on "9 points more refusals". An interval that includes zero is inconclusive, not evidence of no difference; state which differences it rules out, and compare it with the smallest decision-relevant difference when evaluation-design recorded one.

## Noise and planning

Split the variance of the per-item difference into prediction noise (sample to sample within an item) and data noise (item to item). When prediction noise dominates, more samples per item narrow the interval; when data noise dominates, only more items do. Plan the next run from pilot variances and the number of independent sources. The single-rate approximation `1/sqrt(n)` gives no bound on paired differences.

## Script

`scripts/eval_compare.py` runs on Python 3.10 or newer with the standard library only. Prefer `uv run --no-project python` (fall back to system `python3` when `uv` is unavailable). Resolve the directory that holds this `SKILL.md`, then run:

```bash
uv run --no-project python <skill-dir>/scripts/eval_compare.py results.jsonl \
  --item prompt_id --sample sample_idx --score correct \
  --cluster source_id --category category \
  --status judge_status --ok-status ok \
  --system-fail-status timeout,no_answer --system-fail-score 0 \
  --exclude-status grader_error,infra_error \
  --pair model_a model_b --family dates,editions,titles --json analysis.json
```

Use a fresh path for `--json`. Existing files and links are refused with exit status 2. The report includes the input path and grouping labels. Keep it within the data's approved scope.

It prints the grain report (including extra `n > K` sample pairs), outcome classes per model, and per-model rates (Wilson score CI for independent `K=1` binary rates, clustered `t(C-1)` otherwise, with no p-value against zero), then for each pair the paired clustered difference on listwise-clean shared items (with degenerate-SE protection and exact cluster sign-flip `p` separated from t-test `p`), across-pair Holm when comparing `>= 3` models, Manski sensitivity bounds for exclusions, cluster bootstrap CI, unclustered and unpaired-unclustered contrast SEs, the `K >= 2` noise split, optional `--pass-k` (`pass@k` and `pass^k`, with `--pass-threshold` for non-binary scores), optional `--cost` / `--latency` summaries, per-category Holm/BH retaining full family size `m`, and methodological warnings. It exits with status 2 on missing columns, malformed CSV extra columns, blank keys, non-numeric or infinite scores, unclassified or overlapping statuses, contradictory `--system-fail-score` values, repeated keys (and conflicting duplicates even under `--on-duplicate keep-first` unless `--allow-conflicting-duplicates` is passed), inconsistent item groupings, or empty declared categories. `--seed` fixes the bootstrap; `--help` lists every option.

An analysis the script does not cover, such as another estimand, a regression on item features, or judge agreement, is written as a seeded script beside the data with its package versions recorded. Headline numbers are recomputed from raw rows, not copied from a summary table, which is the evidence evaluation-audit's "headline recomputes" check reads.

## Pre-report hold gate

Before handing numbers to a report or decision, check every line below and hold the claim if any fails:

1. **Denominator and attrition**: verify every status is partitioned; if exclusion rate exceeds 2% or differs across models, report listwise-clean paired rates alongside Manski sensitivity bounds before claiming a win.
2. **Degenerate SE and small `C`**: when clustered `SE <= 1e-12`, never claim `p = 0` or a zero-width CI—report the exact cluster sign-flip bound; when `C < 6`, state that exact sign-flip `p` cannot reach `0.05` and intervals are approximate.
3. **Adversarial stratification**: never pool static and adaptive attacks into one aggregate mean; report worst-case ASR alongside per-strategy breakdowns.
4. **Identifiable names**: replace opaque lettered or numbered variant aliases with explicit model, prompt, or configuration names tied to revisions.
5. **Formal readiness verdicts**: this skill cannot issue a launch or report verdict; direct the user to run `/evaluation-audit` explicitly (`evaluation-audit` is manual-only).

## Synthetic example

A handbook QA baseline answers 3 of 6 correctly. The candidate answers 3 of 5 graded items correctly and has one judge error. Only four graded items overlap. The baseline and candidate each answer two of those correctly. One case improves, one regresses and two stay the same. Report a paired change of zero points on four items, the two baseline-only and one candidate-only grades and the unresolved judge error. The apparent ten-point increase across different sets cannot establish an improvement.

## Report

The analysis note states, at the length the decision needs:

- the declared pairs, metric, denominator, cluster level, category family, and interval level;
- the grain findings and what was done about each;
- outcome counts per model and the resulting denominator;
- each rate and paired difference with its interval, item count, cluster count and both directions of change;
- the per-category table with the correction named, and which results are exploratory;
- the noise split when items have more than one sample;
- the command, input file and revision, and script version that regenerate the numbers.

Charts and figures built from these numbers keep their intervals and denominators; `gigio-figures` decides how to draw and present them. A reader-facing report built from them belongs to `results-report`, which settles claim strength, charts, and the headline.

Read [sources](references/sources.md) when maintaining this package.
