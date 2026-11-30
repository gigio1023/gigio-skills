# Latency and Throughput Tails

**Applies when:** the report states any percentile at p90 or above, a pass or fail against a latency threshold, or an operating point from a load ramp.

**Compute and write in the trap ledger, per condition and per run, for every percentile the report states:**

- n, the completed requests in that condition and run, counted from the rows rather than taken from the planned rate;
- n × (1 − q), the number of observations above the percentile;
- k, the requests over the threshold, with failures and timeouts counted as over it;
- the one-sided 95% upper bound on k / n, and whether it is below 1 − q; this is a notes-only check of whether the run held enough requests;
- what the row supports: neither, observed in one run, held in every run, demonstrated, or borderline.

In a ramp with a fixed hold time, low-load steps complete far fewer requests than high-load steps, so n is computed per step. A ledger row left blank is a check not done; the report does not state that percentile until the row is filled.

If the computed number shows the trap does not apply, write nothing about it.

## Rules

- **Fewer than about 10 above the percentile:** the value rests on a handful of requests. Report it with that count, or as a range across runs, and draw no pass or fail from it. A p99 over 500 requests rests on 5. [`load-testing`, convention for the threshold of 10]
- **One run is one observation of the system.** Requests inside a run share its warm caches, batch state, and neighbors, and in a closed-loop run each request waits on the previous one, so they are not independent units for a claim about the configuration. A single run supports "observed in one run" at any n; a bound over its requests does not raise that to "demonstrated" and stays out of the report unless a decision sentence uses it.
- **Enough requests per run:** the exceedance bound tells whether a run could show the target at all. With zero exceedances the upper bound reaches 1 − q only at 59 requests for p95, 299 for p99, and 2,995 for p99.9, from n ≥ ln 0.05 / ln q. Below that, write "no exceedance in n requests; too few to show the target". [arithmetic, Clopper-Pearson bound]
- **Demonstrated pass:** 3 or more independent runs, each with its bound at or below 1 − q. With fewer runs, the strongest word is "held in every run" or "observed in one run".
- **Borderline:** in any run, the point estimate passes and the bound does not. Synthetic example: 2 of 70 requests over the threshold is 2.9%, under the 5% a p95 target allows, but the upper bound is 8.7%.
- **Interval for the quantile itself:** from raw rows, a 95% interval for a quantile runs between two order statistics. For p99 of 1,000 requests it spans the 4th to 18th largest values. Give this interval when the reader needs the value rather than a pass or fail. [order statistics]
- **Across load steps:** list each step's percentile beside its tail count. A percentile that falls as load rises, or jumps and returns, with fewer than 10 observations above it, is sampling noise. It supports no operating point and no curve fitted through it; the step's lower percentiles, such as p50 and p90, carry the shape instead.
- **No averaging of percentiles** across runs, steps, or instances; merge raw rows or histograms. [`load-testing`]
- **Achieved rate:** a step where the achieved send rate fell below the target rate is invalid for latency claims, since the generator omitted the requests that would have waited longest. [Tene, `load-testing`]
- **Throughput counts valid successes only;** a fast error response raises apparent throughput. [`load-testing`]
- **Precision follows the tail count.** A p99 resting on 5 requests is given to two significant figures.

## Chart

Per-run dots on a log latency axis against the threshold line, labelled with requests per run. With raw rows, an ECDF or CCDF per condition. For a ramp, percentiles against offered load, with steps whose tail count is under 10 drawn hollow or omitted for that percentile, and aligned panels for throughput and errors.

See [sources](../sources.md).
