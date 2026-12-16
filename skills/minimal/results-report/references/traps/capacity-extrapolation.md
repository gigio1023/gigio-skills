# Capacity Extrapolation

**Applies when:** the report states a number that was not measured under the condition it is stated for: GPU or replica sizing, supported users, throughput converted across hardware or configuration, a fitted crossing point, or a figure scaled from one replica to many.

**Compute and write in the trap ledger:** for every number in the report, whether it is measured, derived, or assumed; for each derived number, its formula, inputs, and the assumption that carries it; the tested range of load and configuration.

If the computed number shows the trap does not apply, write nothing about it.

## Rules

- Every number in the report is measured, derived, or assumed. A derived number carries its formula, inputs, and assumption beside it, such as "about 3 replicas: 120 users ÷ 40 per replica, assuming linear scaling, which was not tested". [`load-testing`]
- A derived number never appears as a headline value, a KPI tile, or a chart point drawn with the same mark as measured values. The reader of a tile cannot see the assumption.
- Between tested points, report the bracket: "met the budget at 32 users, missed it at 48". A crossing fitted between them is a derived number and is labelled as one. A regression or prediction band through a handful of steps from one run adds no evidence the bracket lacks and stays in the notes.
- Beyond the tested range, label the figure an extrapolation and give a range that reflects the assumption, not a single value.
- Throughput and latency logged by an evaluation run are not capacity evidence. [`load-testing`]
- Conversions between concurrency and arrival rate by Little's law are derived; show both units and the mean latency used. [`load-testing`, Little]
- A result at one input-length mix, configuration, or engine version does not transfer to another. A step ramp run closed-loop at fixed concurrency does not show behavior under open arrivals at the same mean rate. [`load-testing`]
- Name the run that would replace each consequential derivation with a measurement, such as two replicas at the target load, or the target hardware at the top step.

## Chart

Measured points solid; derived or extrapolated values hollow or dashed inside a labelled region, with the assumption written at the chart.

See [sources](../sources.md).
