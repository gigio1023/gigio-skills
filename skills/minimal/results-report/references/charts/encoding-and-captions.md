# Encoding and Captions

Read when drawing any chart that carries an estimate, an interval, a distribution, or a threshold.

## Uncertainty drawn is uncertainty claimed

- The interval drawn is the interval behind the claim. When per-system intervals sit beside a paired claim, the caption says they do not support the comparison, and the paired difference is drawn where the comparison is made.
- No blanket error bars on every chart. Where no interval is computable, such as three runs of one configuration, the chart shows every run.
- Name the interval: "95% Wilson interval", "95% interval, clustered by template, t(23)", "range of 3 runs". Readers misjudge unlabelled bars, confusing standard errors with confidence intervals and independent with paired designs. [Belia et al.]

## Marks and scales

- When the claim rests on an interval, draw point and range: a dot for the estimate on a line for its interval. When a rate is shown without an interval, such as a mean of three runs per row, draw a % bar from zero with the value at its end. Bars also carry counts and totals. A bar never carries an error bar, since it invites the reader to treat values inside the bar as more likely. [Correll and Gleicher, Cleveland and McGill]
- A mark carries a percentage, not a fraction such as `12/18` beside it; the denominator is stated once, per row or for the whole chart, and only a row with a different count carries its own.
- Latency, cost, and ratios go on log axes, named in the axis name, such as "p95 latency, s, log scale".
- Do not truncate a magnitude axis to enlarge a difference. A difference chart centers on zero instead.
- Dashed lines mean a threshold or a projection, nothing else. Derived values are hollow marks or a dashed region with its label.
- A threshold line carries its value and the percentile it applies to.

## Framing and captions

- Follow the figure mode. A figure that stands alone carries its title, reading key and conditions inside the image. A paper-style figure carries a numbered caption. Say each thing once.
- When a caption sits under the chart outside the image, keep it to one line: what one mark is (a run, an item mean, a step), the interval or band by name when drawn, and n and K, such as "p95 per run, 3 runs of 300 requests each". An exclusion and its count go in the evidence line.
- Counts go in heatmap cells up to about 40 cells; beyond that they go in the table.

## Render and look

Render the chart in the delivered medium and look at it: labels legible at the delivered size, nothing clipped, no table or chart cut off at the right edge at desktop width, the threshold visible, the log scale stated, readable on the medium's light and dark themes. `gigio-figures`, when installed, sets the form's construction, palette, type, labels, and rendering; this file sets what the marks mean.

See [sources](../sources.md).
