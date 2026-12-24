# Paired Comparison

**Applies when:** two or more systems ran the same items, tasks, traces, or workload.

**Compute and write in the trap ledger:** pairing coverage (shared units over all units), the discordant count for binary outcomes, and wins, losses, and ties at the unit.

If the computed number shows the trap does not apply, write nothing about it.

## Rules

- Report wins, losses, ties, and the paired difference; add its interval when the verdict turns on it. An unpaired test on shared items discards the precision that pairing gives for free. [Miller]
- Never decide by interval overlap, in either direction. Overlapping per-system intervals can hide a clear paired difference, and the overlap rule is not a test with a known error rate. [Schenker and Gentleman, `evaluation-analysis`]
- A claim-language table that reads overlapping intervals as "cannot distinguish" is wrong for paired designs; use the interval of the difference.
- Wins, losses, and ties show whether a few units carry the mean difference. When five items carry most of a 3-point gain, say so beside the gain.
- An interval that includes zero is inconclusive, not equal. [`evaluation-analysis`]
- Count pairs at the replicated unit. Run pairs multiplied by request types, or items multiplied by samples, are not independent comparisons.
- Pairing coverage below 100% is stated: items one system skipped or failed to return leave the paired set, and the count of lost pairs goes beside the difference.
- A comparison truncated or re-scored after the fact is labelled post hoc.

## Chart

The difference against a zero line, one row per comparison, with the number of pairs, and the interval when the verdict turns on it. Per-system levels, if shown beside it, carry a caption saying they do not support the comparison.

See [sources](../sources.md).
