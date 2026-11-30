# Interval Choice

Read when a claim needs an interval or a test. The design sets the estimand and the unit; the sample size then sets how the interval is built. For per-item eval rows, `evaluation-analysis` runs the computation and holds the derivations. Compute freely in the notes; an interval or test reaches the report only when a decision sentence uses it.

| Data and design | Estimate and interval | Source |
| --- | --- | --- |
| One proportion, independent binary items, K = 1 | Wilson interval; with 0 or n successes, a one-sided bound near 3/n | Brown, Cai, DasGupta; Hanley and Lippman-Hand |
| Fractional or graded item scores | Mean with the standard error of item scores | Miller |
| K samples per item | Average within the item, then the interval over items | Miller |
| Items in groups | Clustered standard error with t(C − 1), or a cluster bootstrap; report C | Miller, Bowyer |
| Two systems, same items | Paired per-item difference with its interval; exact McNemar or sign test when discordant pairs are under 25 | Miller, Dietterich, convention |
| Two systems, different items | Unpaired difference, stated as unpaired | |
| Several systems | Declared pairs with Holm, or rank intervals from a bootstrap over items | `evaluation-analysis`, Chiang et al. |
| A ratio | Bootstrap over the sampled unit, resampling numerator and denominator together | convention |
| Latency quantile from raw rows | Order-statistic interval, and the exceedance count against the threshold | order statistics |
| Per-run summaries only | Every run shown, with the range; no interval when K is under 5 | convention |
| A claim of no difference | The whole interval inside a stated equivalence margin | `evaluation-analysis` |

## Small samples and the CLT

- Large samples: with about 300 or more independent units and at least 10 events on each side, a CLT interval on item means or paired differences is adequate. [Miller; thresholds are a convention]
- Small samples: under about 100 units, or under 10 events on either side, CLT intervals under-cover. [Bowyer]
  - One proportion: Wilson, or a Beta posterior.
  - Paired binary outcomes: an exact McNemar test on the discordant pairs, with the discordant count stated, and a paired Bayesian interval for the difference; a plain bootstrap also under-covers here. [Dietterich, Bowyer]
  - Clusters: t(C − 1) labelled approximate, or a clustered Bayesian model, since clustered CLT intervals also under-cover with few clusters. Under 5 clusters, report per-cluster results only. [Bowyer]
- Between about 100 and 300 units, compute both. If they lead to the same decision, report the small-sample interval. If they disagree, the claim is "not resolved at this n", with the n that would resolve it. This band is a convention; the papers give no cutoff, and the choice of interval matters only when it changes the decision.
- Name the interval in the caption and in the methods table.

## Scope of the Wilson interval

The Wilson interval covers one proportion over independent Bernoulli trials. It is the wrong supporting interval for fractional scores, K × N pooled samples, clustered items, percentiles, means, ratios, run-level pass counts when runs share items, and a comparison of two systems on shared items. Applying it to pooled rows treats correlated samples as independent and gives an interval that is too narrow.

## Overlap is not a test

Two per-system intervals that overlap can hide a clear paired difference, and non-overlap is only a conservative, approximate signal for independent estimates. Decide from the interval of the difference. [Schenker and Gentleman]

See [sources](../sources.md).
