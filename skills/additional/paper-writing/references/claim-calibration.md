# Claim Calibration and Evidence Integrity

Use this reference whenever drafting prose from tables, tightening a manuscript, or auditing whether wording outruns the backing artifacts. The evidence ladder aligns directly with `results-report`.

## Contents

- [1. Evidence-to-wording ladder](#1-evidence-to-wording-ladder)
- [2. Revision labels for tightening drafts](#2-revision-labels-for-tightening-drafts)
- [3. Table-to-prose calibration patterns](#3-table-to-prose-calibration-patterns)
- [4. Hard integrity boundary](#4-hard-integrity-boundary)

## 1. Evidence-to-wording ladder

Select the strongest verb tier actually earned by the artifact—never step upward to make a paragraph sound punchier.

| Tier | Earned wording | Minimum backing artifact | Disallowed inflation |
| --- | --- | --- | --- |
| **1. Formal / Analytic** | `prove under Assumption A`, `guarantees within model M`, `bounds X by Y` | Verified formal proof with explicit assumptions, notation, and domain | Unqualified `provably secure`, `eliminates all attacks`, hiding assumptions in footnotes |
| **2. Prespecified Controlled Study** | `demonstrate`, `show`, `held in every run` | Prespecified evaluation criterion met across independent units (independent sampled items or $K \ge 3$ independent runs) against credible budget-matched baselines | `proves` (for empirical runs), extrapolating across untested domains or models |
| **3. Controlled Ablation** | `ablation delta` (`removing X reduces Y by Δ under matched budget`) | Controlled removal or swap holding data, compute, prompt, and hyperparameter budget fixed | Crediting component X when multiple settings or extra compute also changed |
| **4. Observational / Single-Run** | `observe`, `measured in one run`, `is associated with`, `correlates with` | Single run ($K = 1$), observational slice, or non-randomized comparison | `demonstrates`, `causes`, `establishes sustained improvement` |
| **5. Mechanism Hypothesis** | `hypothesize`, `is consistent with`, `suggests`, `remains untested` | Indirect diagnostic signal, qualitative trace inspection, or post-hoc interpretation | Presenting an untested explanation as an established causal mechanism |

## 2. Revision labels for tightening drafts

When cutting page length or revising draft prose, label candidate edits before deleting text so tightening never strips scientific caveats:

- **`DO_NOT_REMOVE`** — Prespecified primary metrics, adverse or null results, baseline losses, denominators ($n$), repeat counts ($K$), confidence/spread intervals that affect a conclusion, and threat-model or scope limits. Cutting these biases the paper.
- **`KEEP`** — Modifiers and qualifiers that materially change how a reader interprets or applies the claim (e.g., *"under black-box 1k-query access"*, *"on English synthetic prompts"*, *"excluding 12 timed-out tasks"*).
- **`REPHRASE`** — Empty apologies, defensive throat-clearing, and filler frames (*"we humbly note that"*, *"it is worth mentioning that"*, *"needless to say"*, *"due to space constraints we briefly"*). Delete the frame while keeping the substantive qualifier intact.
- **`MOVE`** — Exhaustive hyperparameter grids, full prompt templates, secondary ablations, and hardware inventory that bloat the main narrative -> move to Experimental Setup or Appendix with a direct pointer, leaving the headline condition beside the main claim.
- **`NEEDS_EVIDENCE`** — Any sentence whose scope, causal verb, or comparator goes beyond the Claim-Evidence Map or source table. Pause inflation immediately: either narrow the verb to the earned tier or mark `[TODO: evidence needed for ...]` for the author.

## 3. Table-to-prose calibration patterns

Check each sentence against its source row before accepting the draft:

| Source artifact | Overclaimed draft (reject) | Calibrated draft (accept) |
| --- | --- | --- |
| Table 1: Defense drops static GCG ASR from 64% to 6% ($n=200$, $K=1$); adaptive attack ASR is 31% | `Our defense completely stops jailbreaks, proving robustness across attacks.` | `Against static GCG prompts, the filter lowers attack success from 64% to 6% in one run (n=200), but an adaptive attacker recovers 31% success (Table~\ref{tab:attacks}).` |
| Table 2: Method wins 4/6 benchmarks (+1.8 avg), trails Baseline B by 2.1 pts on CodeBench | `Our method consistently outperforms all prior baselines across benchmarks.` | `Our method improves over Baseline B on 4 of 6 benchmarks (+1.8 average), while trailing by 2.1 points on CodeBench where strict syntax constraints dominate (Table~\ref{tab:main}).` |
| Ablation: Removing verifier drops accuracy 4.2 pts; runtime drops 35% | `The verifier is essential for understanding complex inputs.` | `Removing the deterministic verifier lowers accuracy by 4.2 points while reducing wall-clock latency by 35%, isolating the accuracy–latency trade-off (Table~\ref{tab:ablation}).` |
| LLM judge scores 500 pairs; human check not yet run | `Our system demonstrates superior human-aligned quality.` | `An automated LLM judge prefers our outputs on 62% of 500 pairs ([TODO: add human-agreement validation before claiming user preference]).` |

## 4. Hard integrity boundary

These rules override page budgets, reviewer optimism, and stylistic polish:

1. **Never hide unfavorable rows or losses:** if a baseline wins on a slice, a metric regresses, or a defense breaks under adaptive attack, report it beside the main result.
2. **Never alter numbers, denominators, CIs, or p-values:** do not silently round selectively, drop failed/timed-out attempts from denominators, or rewrite intervals to cross a threshold.
3. **Never fabricate citations or baselines:** do not invent paper titles, authors, years, DOIs, or competitor numbers from memory.
4. **Reconcile every surface:** every number written in Abstract, Introduction, Experiments, Captions, and Conclusion must trace 1-to-1 to the exact source table or figure record.
