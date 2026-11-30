# Encoding and Captions

Read when drawing any chart that carries an estimate, an interval, a distribution, or a threshold.

## Uncertainty drawn is uncertainty claimed

- The interval drawn is the interval behind the claim. When per-system intervals sit beside a paired claim, the caption says they do not support the comparison, and the paired difference is drawn where the comparison is made.
- No blanket error bars on every chart. Where no interval is computable, such as three runs of one configuration, the chart shows every run.
- Name the interval: "95% Wilson interval", "95% interval, clustered by template, t(23)", "range of 3 runs". Readers misjudge unlabelled bars, confusing standard errors with confidence intervals and independent with paired designs. [Belia et al.]

## Marks and scales

- Dots with intervals carry estimates. Bars are for counts and totals, since a bar with an error bar invites the reader to treat values inside the bar as more likely. [Correll and Gleicher, Cleveland and McGill]
- Latency, cost, and ratios go on log axes, named in the axis title, such as "p95 latency, s, log scale".
- Do not truncate a magnitude axis to enlarge a difference. A difference chart centers on zero instead.
- Dashed lines mean a threshold or a projection, nothing else. Derived values are hollow marks or a dashed region with its label.
- A threshold line carries its value and the percentile it applies to.

## Captions and titles

- A caption states what one mark is (a run, an item mean, a step), what the interval or band is, n and K, and any exclusion with its count.
- A chart title states the question or the finding it supports, such as "Config B stayed under 2 s p95 in every run", rather than the chart type. [OpenAI uncertainty-visualization skill, as an idea]
- Counts go in heatmap cells up to about 40 cells; beyond that they go in the table.

## Render and look

Render the chart in the delivered medium and look at it: labels legible at the delivered size, nothing clipped, no table or chart cut off at the right edge at desktop width, the threshold visible, the log scale stated, light and dark readable when the medium has both. A chart style skill, when the harness provides one, sets palette, mark styling, interaction, and accessibility; this file sets what the marks mean.

See [sources](../sources.md).
