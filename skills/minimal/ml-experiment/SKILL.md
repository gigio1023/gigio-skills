---
name: ml-experiment
description: >
  Design or interpret an ML experiment, ablation, reproduction, or standalone serving comparison. Use for "design this ablation", "compare inference settings", "실험 설계", "실험 결과 해석", or "서빙 설정 비교". NOT for weight-update/SFT/RLVR mechanics (llm-training), eval criteria (evaluation-design), or per-item stats (evaluation-analysis).
---

# ML Experiment

Turn an empirical question into evidence that supports a decision: a comparison that can answer it, training data fit for its intended use, and a serving configuration whose results you can attribute. A trained checkpoint, a working runner, or a higher number is not by itself that evidence; a negative finding or a bounded unresolved question can finish the work.

For existing results start with the experiment interpretation section below. For a proposed run establish the comparison first. For hands-on weight-update mechanics (loss masking, sequence packing, LoRA/SFT/VLM recipes, DPO/GRPO/RLVR debugging, train-inference rollout parity, FSDP2/NCCL, or checkpoint resume), hand off to `llm-training`. Use the parts that affect the decision.

## Start from the question

Recover the question, the decision the answer could change, existing results, the model, data, and serving setup in use, and the constraints before asking. Name the unit being compared (a run, record, response, or task completion) and keep counts in that unit; records, source groups, and independent observations are not interchangeable.

Run, train or adapt only when requested. Quick checks within the same question and granted resources can proceed. Before new spending, a change in direction or long work outside the request, describe the observation, proposed change, predicted outcome and cost, and obtain approval. Apply any project limits for compute, shared hardware, data access, provider quotas and external annotation. Check permitted use even for public data.

Use the project's runner, records, identifiers, schemas, and plan. Do not create a new tracking framework, registry, or harness.

## Experiment

State at least two competing hypotheses that the next observation can distinguish, how the result changes the next decision, and a pre-committed kill or stop criterion (budget, run count, or signal threshold that ends a degenerating line cleanly). For performance improvement, identify the intended benefit and a credible current baseline; for reproduction, the original claim and its conditions. Choose the smallest comparison that can answer this round: the changed factor, the baseline, comparison conditions, meaningful outputs, and why it is informative. Tune nuisance settings fairly when they interact with the factor under study; identical settings are not always a fair comparison. Separate exploratory selection from a confirmatory comparison, and log refuted or null paths with their exact conditions so dead branches are not re-run.

With little compute, iterate at the smallest scale where the phenomenon still appears. Identify what may change at full scale. With limited labels, protect an independent comparison before using examples for tuning. Decide what the remaining data supports from coverage, learning curves and label quality.

For requested execution, separate **Explore** (fast, flat Speed-1 probes seeking signs of life), **Understand** (hostile falsification and causal ablations), and **Confirm** (locked protocol on untouched held-out splits). Inspect the actual runner, checkpoint, preprocessing, split, objective, optimizer, schedule, compute allocation, and result records the experiment depends on, following the framework's version-specific documentation. Before an expensive run, run Karpathy's defensive checks: inspect 20-30 raw inputs/labels directly, verify step-0 loss against analytical expectation, overfit one tiny batch, and test an input-independent (zeroed-input) baseline to catch silent leakage; keep the evaluator script, held-out splits, and timeouts host-isolated and read-only so automated loops cannot reward-hack them. Before launching a paid or full-matrix run, fill in the [run gate](references/run-gate.md) so every field that differs between arms is recorded while the design can still change. Keep enough identity to tie results to their inputs and configurations, preserve unsuccessful attempts, and inspect live state before restarting. For a sweep, keep attempts, ownership, priorities and resume decisions in the existing campaign log.

Read [design and interpretation](references/design-and-interpretation.md) for baselines, interactions, variance, or inconclusive outcomes, and [training and recovery](references/training-and-recovery.md) for execution decisions.

## Training data

Recover the target task, intended population, unit of observation, source material, permitted handling, and the data decision the recipe needs: what to train on, which known problem to revise, or whether the data supports the intended behavior change. Inspect real records before prescribing categories.

- Inspect tokens and loss masks after the actual template, truncation and collation. Verify which role's tokens receive supervision and that the intended target survived. A model-specific chat format can be essential to a fair comparison.
- Define the unit that must generalize. If the claim concerns unseen sources, split by source family before augmentation and check for shared parents and near-duplicates across splits. Repartitioning rows after training cannot undo exposure. Trace each checkpoint to the sources it saw, report overlap and re-evaluate on untouched families when possible.
- Relate sampling weights and coverage to the target population. Convenience sources, oversampling, and synthetic examples change the distribution the model learns; distinguish construction counts from deployment prevalence.
- Treat label noise as a measured quantity, not an assumption. A model-generated label is a candidate until the required review establishes it, and preserving disagreement is better than forcing uncertain items into a clean label.

Pair structural checks with content review sampled across relevant groups and failure modes; a reviewed sample is not proof that every record is correct. Read [construction and review](references/construction-and-review.md) for sampling, annotation, splitting, generated data, or lineage decisions. When one corpus serves both training and evaluation, document which groups remain untouched through selection.

## Serving and inference comparisons

Distinguish choosing a deployable stack from isolating a component. For a deployment choice use each model's valid template, supported mode and comparably tuned settings under the same service constraints. For attribution hold the other factors fixed where valid and name any inseparable differences. Before using one common template, check role boundaries, special tokens, generation prefix and tool formatting for both checkpoints. If either misreads it, compare supported stacks and qualify the attribution. Unloaded timings cannot establish capacity.

- Pin revisions. The model, tokenizer, serving engine, and quantization each have a version; a mutable alias can resolve to a different checkpoint between runs, so record the resolved revision, not the alias.
- Treat a mode switch as a first-class variable. Reasoning on or off, a thinking budget, a tool-use mode, or a decoding preset can move the result as much as the model choice, so vary it deliberately and report which mode each number came from.
- Bind published model-card numbers to the serving configuration and mode they were measured under. A card figure measured with reasoning off, on a specific engine and sampler, does not predict a reasoning-on deployment on a different stack; carry the conditions with the number or do not reuse it.
- Run a small comparison before freezing a configuration for a full run. A short comparison at pinned revisions can show that a mode, a sampler, or an engine changes the outcome class, for a fraction of the cost of discovering it after a full campaign.

## Experiment interpretation

Start with the strongest conclusion the observations support. Separate current performance, the cause of the difference and the expected gain from the next unit of data or compute. A comparison of trained checkpoints answers the first question. Attribution needs a control. Marginal value needs evidence at different resource levels under comparable conditions. See [worked comparisons](references/experiment-interpretation.md) for supervision masks, overlapping data, partial reproductions and load-dependent reversals.

Inspect actual raw failure traces (20-30 errors plus apparent successes), comparison conditions, and build a root-cause failure-mode taxonomy before trusting aggregate curves. Run a **Lakatos progressive-vs-degenerating check** after repeated iterations: if deleting the last 2-3 ad-hoc patches collapses the method without yielding novel corroborated predictions, stop epicycle patching and either pivot or reframe the structural failure as a clean diagnostic finding. Separate measured observations from explanations and untested expectations. Before attributing an apparent improvement to the intended change, generate rival explanations from genuinely different classes and name a check that would separate them:

- measurement or processing artifact: a changed scorer, a truncation setting, or a parsing difference raised the number without the capability changing.
- confound: data, compute budget, or a serving mode changed alongside the factor under study, so the comparison does not isolate it.
- selection: the result was chosen on validation outcomes, or the cases favour the candidate.
- reverse causation: the outcome shaped the training or selection, rather than the change producing the outcome.

This rival-class framing is adapted from K-Dense hypothesis-generation (see [sources](references/sources.md)). Prefer a check where the rival and the intended explanation predict meaningfully different outcomes. Repetition and uncertainty estimates should answer a real decision question at the actual independent unit, not satisfy a fixed seed-count ritual. An inconclusive difference is not equivalence.

Report the result at its supported strength with the conditions that matter to the reader, and keep full configuration and provenance in the project records. Do not hide a consequential failure to make a conclusion more favourable. Record what changed in the project's understanding, where the decisive result lives, and the next action or proposed test. Broader direction changes remain the user's decision.

Before attributing a gain to updated weights, compare the revised prompt alone and check preserved behavior on a separate set. For a weight-adaptation or capability-preserving comparison, read [model adaptation](references/model-adaptation.md); it applies whenever the task changes one behavior while trying to preserve the rest.

When installed, evaluation-analysis can extend a per-item comparison and load-testing can measure capacity. Otherwise report the observed differences at the independent unit and which load conditions remain untested.

Read [sources](references/sources.md) when maintaining this package.
