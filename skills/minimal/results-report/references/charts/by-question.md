# Charts by Question

Choose the form from the question the reader brings to the chart, then put on the chart what that question needs. Position on a common scale is read most accurately, so estimates go on aligned axes before color or area carry them. [Cleveland and McGill, Munzner]

| Reader question | Form | Must show |
| --- | --- | --- |
| Is A better than B on the same items? | Difference with its interval against a zero line | n, pairs, interval name |
| What is each system's level? | Dots with intervals on one scale; % bars from zero when no interval is computed | n and K per row |
| Does a config meet a latency threshold? | Per-run dots on a log axis with the threshold line | Requests per run, failures |
| What is the latency distribution? | ECDF or CCDF per config | Label the timed population and show errors and timeouts separately |
| Where does load saturate? | Percentiles against offered load, with aligned throughput and error panels | Achieved against target rate; tail counts per step |
| Is the gain worth the cost? | Score against cost, log cost axis, Pareto frontier | Intervals on both axes, spend per point |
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

The forms here are drawn with `gigio-figures` when installed: its point and range, evaluation comparison, score against cost, and before and after forms cover the common rows. Dashboard encodings, selections, and leaderboards are covered by `insight-dashboard` when available.

See [sources](../sources.md).
