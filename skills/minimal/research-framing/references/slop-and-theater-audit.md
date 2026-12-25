# Research Theater Circuit Breaker & Suspected-Slop Audit

## 10-Flag Research Theater Circuit Breaker

Run this check before scaling compute, running a multi-week sweep, or drafting a paper. If **2 or more** flags are active, pause execution and fix the methodology first.

| # | Red Flag (Standard Concept) | Symptom | Immediate Corrective Move |
| --- | --- | --- | --- |
| **1** | **Law of the Instrument** (Kaplan 1964) | Starting from technique X and reverse-engineering a problem or threat model to justify it | Rewrite the problem in 3 jargon-free sentences without naming your method; test a dumb baseline first |
| **2** | **Literature Paralysis** (Keshav 2007) | Collecting/coding dozens or hundreds of papers while zero papers were read Pass-3 and zero empirical probes ran | Freeze reading immediately; do Pass-3 + code forensics on 3-5 anchors and run a 2-hour MVE |
| **3** | **Single-Hypothesis Confirmation Bias** (Platt 1964) | Designing experiments only to show the pet idea can work, with no rival explanation or refutation test | Write 2 competing hypotheses (including a boring artifact hypothesis) and run a discriminating check |
| **4** | **Degenerating Programme / Epicycles** (Lakatos 1970) | Bolting on ad-hoc filters, thresholds, or prompt rules after every failure without new corroborated predictions | Ablate the last 2-3 additions; if the core collapses, pivot or reframe as a diagnostic study |
| **5** | **Garden of Forking Paths** (Gelman & Loken 2013) | Iteratively tweaking prompts, seeds, or subsets on the test set until Table 1 turns green | Separate EDA (dev) from locked confirmatory eval (held-out test); report variance and tuning budget |
| **6** | **HARKing** (Kerr 1998) | Rewriting the intro to claim you predicted an accidental post-hoc subgroup quirk | Test the discovered hypothesis on fresh independent data/models, or label it explicitly exploratory |
| **7** | **Goodhart's Law / Construct Invalidity** (Shadish 2002) | Optimizing a proxy (refusal rate, raw judge score, crash count) that diverges from the real capability or risk | Add orthogonal construct checks, null-model checks, and operational utility/low-FPR metrics |
| **8** | **Security Theater / Non-Adaptive Eval** (Carlini 2019; Tramèr 2020; Arp 2022) | Evaluating a defense only against static/canned attacks or with temporal/spurious data leakage | Spend 30-50% of eval effort building a bespoke adaptive attacker + run Carlini/Arp checklists |
| **9** | **Aggregate-Metric Blindness** (Karpathy 2019; Paxson 2004) | Steering weeks of runs from summary curves without inspecting raw failure traces | Halt runs; inspect 20-30 raw failures and 10 successes by eye and build a failure-mode taxonomy |
| **10** | **Mathiness & Suitcase Words** (Lipton & Steinhardt 2019) | Decorative equations disconnected from mechanisms, or undefined terms ("reasoning", "safe", "provably secure") | Replace every buzzword with its exact measured operation and audit via a 1:1 Claim-Evidence Matrix |

## Suspected-Slop Audit (Check Specific Habits Without Scraping 300 Papers)

When a plan includes any habit below, require the stated validation or drop the habit:

| Suspected Habit | Why It Fails Review | Required Validation (or Drop) |
| --- | --- | --- |
| **Uncalibrated LLM-as-a-judge** | *Correlation Fallacy*; Zheng et al. (ICLR Oral) showed null models score >86% win rate on AlpacaEval 2.0 via judge biases | Measure judge-vs-human agreement on held-out items (false pass + false failure counts + CI) and run a null/constant-output sanity check (compare Gaia2, ICLR 2026: 0.98 programmatic vs. 0.72 LLM-only) |
| **Circular synthetic benchmark (same family generates & grades)** | Construct leaks and mode collapse; high rejection rate under modern provenance rules | Separate authorship/verification from the generator, inspect and edit real items by hand (compare LongMemEval, ICLR 2025: ~70% human-edited), and verify against executable ground truth |
| **Pairwise preference as sole headline metric** | Hides absolute capability and depends on pair-difficulty sampling | Report absolute end-state / task completion alongside any pairwise comparison |
| **Slot-filled templates or flat event pools** | Easy shortcut cues destroy construct validity | Author natural realistic cases verified against real DB/tool states with causal multi-turn context |
| **Single-model adversarial difficulty filtering** | Benchmark overfits one model's idiosyncratic blind spots | Use multi-model ensembles or principled task-complexity axes instead of single-model failure filtering |
| **Post-hoc dropping of "defective" items without pre-registered rule** | Selection on outcomes flips rankings (AgentSuite, ICML 2026: 5.75% reversals vs. 1.50% random) | Lock exclusion rules before viewing model scores, or report sensitivity with and without exclusions |
| **Static jailbreak/attack suites for defense claims** | Fails *The Attacker Moves Second* (Nasr, Carlini, Tramèr et al. 2025: 12/12 LLM defenses broken >90% ASR) | Evaluate with custom adaptive attacks (gradient, RL, search, human red-team) and structural containment |
| **Single run / single seed with no variance or cost** | Hides instability and compute/token asymmetry (Kapoor et al.; Bouthillier et al.) | Report multi-run variance (`pass@k` and `pass^k`), clustered/paired uncertainty where needed, and end-to-end cost/latency |
