# Charts by Question

Use this table when the reader scans known metrics or `gigio-figures` is not installed. Choose the form from the question the reader brings to the chart, then put on the chart what that question needs. Position on a common scale is read most accurately, so estimates go on aligned axes before color or area carry them. [Cleveland and McGill, Munzner]

| Reader question | Form | Must show |
| --- | --- | --- |
| Is A better than B on the same items? | Paired difference against a zero line; interval only when the verdict turns on it | n and pairs |
| What is each system's level? | % bars from zero, or one dot per run; point and range only when the claim rests on an interval | n and K per row |
| Does a config meet a latency threshold? | Per-run dots on a log axis with the threshold line | Requests per run, failures |
| What is the latency distribution? | ECDF or CCDF per config | Label the timed population and show errors and timeouts separately |
| Where does load saturate? | Percentiles against offered load, with aligned throughput and error panels | Achieved against target rate; tail counts per step |
| Is the gain worth the cost? | Score against cost, log cost axis, Pareto frontier | Spend per point |
| How do many systems rank? | Sorted dots with unseparated groups marked | Comparability per row |
| How do factors interact? | Small multiples or a heatmap | n per cell |
| What changed between versions? | Slope chart or dumbbell on shared items | The paired difference beside it |
| What is measured and what is derived? | Solid and hollow marks with a labelled region | Assumption text at the chart |
| Does the judge agree with the reference? | Confusion matrix with counts | Per-class rates |
| How reliable is the agent? | Task by trial grid | k and budget |
| What is the exact value? | A table | Units in the headers |

## Rules

- Choose between dots and bars by whether the claim rests on an interval. A claim that one system is above another or above a threshold beyond chance is drawn as point and range, with the interval named in the caption. A rate shown without an interval, such as a pass rate averaged over three runs, is a % bar from zero with its value at the bar end and its denominator stated once.
- One main chart answers the decision question and sits under the conclusion. Secondary views follow the evidence table.
- Aligned panels replace a dual axis: latency and throughput share the x axis, each with its own y.
- Facet by a differing condition before adding hues; more than about six series on one panel stop being comparable.
- Every chart has its numbers in a table; the evidence table serves when it holds them.
- A chart whose question no claim in the report asks is cut.

Dashboard encodings, selections, and leaderboards are covered by `insight-dashboard` when available.

See [sources](../sources.md).
