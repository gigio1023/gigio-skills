---
name: evaluation-design
description: >
  Discover what matters in real model outputs or design a comparison with
  cases, scoring criteria and a decision threshold. Use for "what counts as
  a good answer here", "reviewers disagree", "design an eval" or "build a
  judge". NOT for interpreting completed runs (evaluation-analysis),
  independently checking readiness (evaluation-audit), coordinating runs
  (evaluation-operations) or designing a training study (ml-experiment).
---

# Evaluation Design

Start from the decision or the uncertainty that prompted the request. When people still disagree about good behavior, return examples, competing judgments and the evidence that could settle them. When the criterion is stable, propose a comparison. A request to build the evaluation also covers implementing it in the project's runner within the approved resources.

## Discovery from cases

- Read authorized, de-identified inputs alongside actual outputs and relevant context. Mix ordinary samples with disputed, surprising and apparently successful cases. Include comparable cases that went well. A targeted sample reveals possibilities but cannot estimate frequency.
- Hide model identity and automated judgments from human and model graders. When an output gives its system away, record that. Collect independent human observations before showing suggested labels. Record what the user needed, what happened and which consequence matters. When only model observations are available, label them as hypotheses and leave human agreement unknown.
- Preserve the original ratings. For a disputed case, ask each reviewer to mark the specific passage, judge each relevant dimension and separately decide whether the answer passes overall. They may agree on facts and tone but disagree on whether tone changes the verdict. Use the available cases before proposing a new matched comparison.
- Group observations after the first read. Look for counterexamples. Distinguish missing context, a disputed objective, a system failure and an evaluator mistake. Keep conflicting interpretations and identify the smallest new observation that would separate them.
- Record which case changed a criterion, its earlier and revised wording and why the distinction matters. Reserve fresh cases from separate sources for testing the revision. If actual outputs are unavailable, propose a pilot and keep synthetic examples explicitly provisional.

For example, two reviewers may disagree about an answer citing an older handbook. One values the newest edition and the other values the edition in force on the requested date. Compare questions about past and current rules. A missing date may warrant clarification. An outdated reference label may also explain the disagreement. Resolve which date matters before measuring citation accuracy.

Stop at a useful discovery if the criterion remains open. A concise account of the cases and disagreement can stand on its own. Do not manufacture a score or require a new dataset, judge or tracking document.

## Comparison with a defined criterion

- Identify the decision, target population, unit of observation and smallest effect that could change the choice. State trade-offs among success, quality, latency and cost. A study without a decision threshold can still describe behavior.
- Cover cases on both sides of the boundary. Include cases where an action would be inappropriate. Split by the source, entity, conversation or time period that must generalize. Separate development and adjudication examples from independent assessment. See [cases and labels](references/cases-and-labels.md) for provenance and split checks.
- Check observable outcomes directly when possible. For actions, inspect the resulting state independently of the agent's account. For open-ended judgments, keep several acceptable examples, competing interpretations or pairwise preferences with reasons. Use a reference answer only where it actually defines a checkable outcome.
- For a binary judge, compare against independent human labels on held-out cases. Report false passes among reference failures and false failures among reference passes with their counts and uncertainty, and run a null/constant-output sanity check to rule out judge *Correlation Fallacy* and verbosity/position bias. Count unresolved judgments separately. See [judge validation](references/judge-validation.md) for label quality and calibration.
- Check all four validities (Statistical Conclusion, Internal, Construct, External) explicitly before scaling: include a dumb/null lower bound (and an input-independent baseline where leakage is possible), report both `pass@k` (capability ceiling) and `pass^k` (deployment consistency) for stochastic agents, and record end-to-end cost and latency alongside quality.
- Define the numerator, denominator and handling of missing outputs, timeouts, refusals and grading errors. Pair conditions on shared cases and account for repeated samples and related items. Compare pilot uncertainty with the smallest meaningful effect before scaling. See [measurement and scoring](references/measurement-and-scoring.md) for aggregation and precision.
- Record the model requested and the version actually observed, prompts, tools, retrieval sources, sampling settings and limits on turns, time and tokens. State what varies. For a deployed-system claim, use its authorized entry point. Distinguish target and judge usage and include retries in end-to-end latency.

## Implementation and evidence

When building, reuse the project's runner and schemas. Exercise the actual scoring path with clearly valid, invalid, borderline and missing responses. For a well-defined task include a known-good solution and a trivial baseline. For interpretive work check whether variations that should be equally acceptable receive consistent treatment. A mock exercises the scoring path only. Before a run that spends money or accelerator time, or before widening a pilot to the full matrix, fill in the [run gate](references/run-gate.md). Any triggered stop condition holds the launch.

Return the proposed comparison, remaining uncertainty and any implementation evidence at the depth the decision warrants. Keep case notes, a versioned rubric, a scoring example or a run command where they help a later reader reproduce the work. Retain sensitive material only in approved project storage. A consequential readiness decision calls for an independent check of the original evidence. The designer records the limits of the proposal and the probes that ran.

## Adversarial evaluations & refutation gates

When the eval tests whether a system resists attack, policy bypass, leakage, or security/robustness claims — or whenever an agent iterates against an automated scorer — read [adversarial evaluation design](references/red-team-design.md) and [adversarial and refutation audit](references/adversarial-and-refutation-audit.md) (Carlini/Tramèr adaptive attacks & Attack Unit Tests, Arp et al. P1-P10 confounder audit, independent refuting verifier, and host-isolated immutable evaluators). Use the project's run records for accounting.

Read [sources](references/sources.md) when maintaining this package.
