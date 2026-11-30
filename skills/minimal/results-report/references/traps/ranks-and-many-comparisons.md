# Ranks and Many Comparisons

**Applies when:** three or more systems are ranked, or the report tests many metrics or categories.

**Compute and write in the trap ledger:** the size of the declared comparison family, the correction applied, the number of arms or configurations tried in total, and which adjacent ranks the intervals separate.

If the computed number shows the trap does not apply, write nothing about it.

## Rules

- Adjacent rows whose difference the evidence does not separate are shown as unseparated, as a shared rank or a bracket. [`insight-dashboard`, Chiang et al.]
- Declare the family before testing and apply Holm when one false claim is costly, or Benjamini-Hochberg when screening what to investigate. With 30 metrics tested at 5%, about 1.5 false positives are expected by chance. [`evaluation-analysis`]
- Disclose how many arms, prompts, or configurations were tried, including the ones not shown, since picking the best of many inflates its apparent margin.
- A cut chosen after seeing the data is exploratory and labelled so. [`evaluation-analysis`]

## Chart

Sorted dots with intervals, unseparated groups marked, and a comparability marker per row.

See [sources](../sources.md).
