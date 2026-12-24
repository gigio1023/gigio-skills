# Binary Accuracy

**Applies when:** pass rates, accuracy, refusal rates, or success against a target appear in the report.

**Compute and write in the trap ledger:** n, successes, failures, excluded rows by reason, K, the cluster count, and the flip count against any target.

If the computed number shows the trap does not apply, write nothing about it.

## Rules

- Denominators reconcile across sections and compared rows. Grader and infrastructure errors leave the denominator and are shown beside the rate, since counting them as failures charges the system for the harness. [`evaluation-analysis`]
- Zero observed events is reported as a count, such as "0 of 120", never as 0%. Add the upper bound, here 2.5% at 95%, only when the decision is about a rare event. [Hanley and Lippman-Hand]
- A micro mean over all items and a macro mean over categories are different quantities; name which one is reported. [`evaluation-analysis`]
- The Wilson interval covers independent binary items only; see [interval choice](../methods/interval-choice.md) for its scope.
- A single run against a pass threshold carries its flip count beside the rate, because a threshold verdict that two items can reverse is borderline. [convention]
- A rate over a subset chosen after seeing results, such as "excluding the hard category", is labelled post hoc and shown beside the full rate.

## Chart

One % bar per row with its value and n; an interval only when the claim rests on it. For a comparison of two systems, chart the paired difference rather than a pair of bars.

See [sources](../sources.md).
