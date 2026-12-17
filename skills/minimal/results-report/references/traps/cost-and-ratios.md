# Cost and Ratios

**Applies when:** the report states cost per success, tokens per task, a speedup, price-performance, per-GPU figures, or a comparison "at equal spend".

**Compute and write in the trap ledger:** numerator and denominator totals per row, the spend on each side of every comparison, and whether a ratio is a ratio of sums or a mean of ratios.

If the computed number shows the trap does not apply, write nothing about it.

## Rules

- State whether a figure is a ratio of sums or a mean of per-item ratios; they differ whenever item sizes differ. [`clear-writing` measurements, `insight-dashboard`]
- Cost per success includes the cost of failed attempts and is undefined at zero successes. [10x-bench-kit]
- When budgets differ, compare at equal spend. A sentence comparing two systems names the spend on both sides. [Kapoor et al.]
- A run stopped by a cost cap is censored on the cost axis; its cost is a lower bound, and its score is the score at that spend.
- An estimated cost and a billed cost are labelled apart and not summed together.
- When hardware counts differ, add a per-GPU or per-cost view before comparing totals.
- Percent, percentage points, and ratios stay distinct: a rise from 40% to 44% is 4 points and 10%.

## Chart

Score against cost on a log cost axis, with intervals on both axes where computable, and the Pareto frontier marked. [Kapoor et al.]

See [sources](../sources.md).
