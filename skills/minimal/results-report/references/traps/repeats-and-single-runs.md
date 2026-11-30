# Repeats and Single Runs

**Applies when:** K is 1, K is small, or repeats are pooled into one number.

**Compute and write in the trap ledger:** K per compared row, what a repeat replicates (from the table below), and the per-run values with their range.

If the computed number shows the trap does not apply, write nothing about it.

| Repeat of | Varies | Supports |
| --- | --- | --- |
| Same items, new samples | Generation noise | Stability on these items |
| Same items, temperature 0 | Serving nondeterminism | Little about new items |
| New items | The item sample | Generalization to the item population |
| Same load workload, rerun | Run-to-run system noise | This config on this workload |

## Rules

- K × N rows are not N × K independent samples; the unit is the item. [Miller, `evaluation-analysis`]
- "Three runs with the same sign" is a run-level observation, not an item-level test, and is worded as such.
- A claim about a task class rests on the number of tasks, not the number of trials. [10x-bench-kit]
- One run is labelled at the number and supports "observed in one run" or "measured once" only, whatever its request or item count; a bound, test, or fit over the rows of one run does not make it "demonstrated". In an eval, items sampled independently are independent units inside one run; requests in one load-test run are not.
- With K under 5, show every run and no interval. A t interval over three run-level p95 values has two degrees of freedom and a width that says little; the runs themselves say more. [convention]
- A pooled statistic hides a bad run. Show per-run values, and when the claim is "every run meets the target", gate on the worst run.
- A run that is far from the others stays in the report with the count behind it. Dropping it needs a recorded cause, such as a generator fault, not its value.

## Chart

One dot per run, labelled with its request or item count. No bar of the mean alone.

See [sources](../sources.md).
