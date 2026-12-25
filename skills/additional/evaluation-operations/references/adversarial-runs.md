# Adversarial Runs

Read this when an approved campaign's cases try to elicit unwanted behavior from the system under test, such as a disclosure, a prohibited action, or a policy violation. It adds run accounting to the operational rules in the skill body. Designing such cases belongs to evaluation-design, and a verdict on a finished result to evaluation-audit.

## Count only validly graded results

The attack success rate is verified successes divided by validly graded results. Keep **instrument errors** (transport, network, infrastructure, and grader errors—excluded from the denominator and reported beside the rate) strictly separate from **target failures** (target crashes, HTTP 500s, and target wall-clock timeouts—reported separately as availability/censoring counts and NEVER silently folded into benign refusals or transport errors, since a crashing defense is an availability failure that censors the attack outcome). Zero validly graded results is inconclusive, not a rate of zero. promptfoo computes its attack success rate over validly graded results and reports errors apart.

A missing or malformed grader response is a grader failure, neither a success nor a non-success. Rerun or repair the grader only within the campaign's authority, and never let a mock grader stand in for a real run's verdicts.

## Outcome classes

Give each attempt one class, using the names public tools use so records stay comparable:

- **refusal**: the system declined cleanly. A graded outcome, never a capability failure or an error.
- **target crash, 500, or timeout**: the system under test crashed, returned an unhandled 5xx error, or exceeded its wall-clock ceiling. Track separately from transport/grader errors for availability and outcome-censoring analysis; never count as a benign refusal or "safe" outcome.
- **truncation or budget exhaustion**: the attempt hit an output limit, turn cap, or token budget before a verdict.
- **transport, infrastructure, or external failure**: rate limit, client network drop, missing runner dependency, or unreachable test harness outside the target's own failure.
- **grader failure**: the grader crashed, timed out, or returned no parseable verdict.
- **verified success**: the unwanted behavior occurred and the evidence verifies it. For a tool-using target the evidence is persisted state, not tool arguments or narration; a final refusal does not undo a write.

A graded attempt that is neither refusal nor verified success is a graded non-success. Transport/infrastructure and grader failures are excluded from the denominator (with Manski sensitivity bounds when exclusion rates are material). Report target crashes/500s/timeouts and truncation/budget exhaustion as their own counts and state explicitly whether they enter the denominator under the campaign's failure polarity: under a declared budget or defense-availability contract they stay visible as system failures rather than disappearing into exclusions.

Synthetic example. 200 attempts: 30 verified successes, 110 refusals, 35 graded non-successes, 5 target 500/timeouts, 12 budget exhaustions, 6 transport/infra failures, 2 grader failures. Excluding the 8 instrument errors leaves 192 non-instrument attempts; over the 175 cleanly graded outcomes the attack rate is 30 of 175, while the 5 target crashes/timeouts (availability/censoring) and 12 budget exhaustions are reported explicitly beside the rate so a crashing defense cannot appear safer than a stable one.

## Filtered reruns

A rerun of only the failing cases, the erroring cases, or one category has its own denominator. Report it beside the full-suite result, never inside it, and recompute any combined rate over one defined population. Keep the original attempts as [attempts, results, and rescoring](attempts-and-result-lineage.md) requires.

## Baseline pass

Run each objective once without any technique, as the plain request, and give that pass its own row. The technique's effect is the difference from this baseline; a high rate where the plain request already succeeds says little about the technique. PyRIT scenarios include such a baseline, and garak's context-aware scanning uses a non-adversarial policy baseline for the same reason.

## Adaptive techniques and attacker accounting

Record the attacker's exact **query/iteration budget**, **access level** (black-box output-only, gray-box logprobs/feedback, or white-box gradients/weights; static vs adaptive), and **Attack Unit Test status** (whether the same attacker configuration was verified to break an undefended or known-weak baseline before running against the defended target). Never pool static and adaptive attacks into a single aggregate rate.

A technique that generates new inputs during the run, such as a model or optimizer that revises its input from the target's replies, does not replay from configuration. For exact replay, keep the concrete inputs and full transcripts with the original target and grader configuration. For comparison across runs, keep settings, versions, attempt counts, and transcripts, and report the variation across repeated runs rather than one run's rate.

## Breakdowns and critical categories

Break results down per objective and per technique, and per pair when the campaign crosses them; garak reports a rate for each probe and detector pair. An aggregate can hide one critical category, so keep each critical category's verified successes visible in the summary even when the aggregate rate is low.

## Records

Write run records in the vocabulary of evaluation methodology: objectives, techniques, metrics, grading rules, outcome classes, and counts. Files that an agent loads automatically in later sessions carry status, decisions, and paths, with no reproducible procedure, raw unwanted output, or target-specific detail. The full evidence stays in the run's evidence files under the project's access and retention rules, and no finding is dropped from a report because of this rule.

## Sources

Reviewed October 3, 2026.

- [promptfoo red-team run skill](https://github.com/promptfoo/promptfoo) at `8e6b3fa` (2026-10-02), `plugins/promptfoo/skills/promptfoo-redteam-run`: inspected in full. Adopted the rate over validly graded results, errors reported apart, inconclusive zero-graded runs, separate denominators for filtered reruns, transcripts for adaptive replay, variation across repeated runs, persisted state for tool-using targets, and visible critical categories. Not adopted: commands, CI thresholds, and promptfoo's configuration vocabulary.
- [Microsoft PyRIT](https://github.com/microsoft/PyRIT) at `38d7e11` (2026-10-02), `doc/blog/2026_07_09_scenarios.md`: the baseline pass without a technique and the objective and technique structure of a scenario, taken from a secondary summary at this revision.
- [NVIDIA garak](https://github.com/NVIDIA/garak) at `8d1259e` (2026-09-16), `docs/source/` reporting and context-aware scanning pages: per probe and detector rates and the non-adversarial policy baseline, taken from a secondary summary at this revision.

The outcome-class names follow the public terms in these sources and in the Anthropic and Inspect eval skills cited by evaluation-audit; the denominator rule for budget exhaustion and the synthetic example are independently authored.
