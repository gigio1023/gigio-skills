# Latency and Throughput Tails

**Applies when:** the report states any percentile at p90 or above, a pass or fail against a latency threshold, or an operating point from a load ramp.

**Compute and write in the trap ledger, per condition and per run, for every percentile the report states:**

- n, the size of the named sample used to compute the percentile, such as timed successes.
- n × (1 − q), the nominal tail size. Count actual threshold violations from the outcomes.
- For success by a deadline, use A eligible attempts and k misses. Count a late success, an error or a timeout once each. Report k / A. For a threshold conditional on success, use only timed successes in both counts and report failures separately.
- Check the stated boundary, including equality. With unknown outcomes, give the range from confirmed misses to confirmed plus possible misses over A. An empty denominator gives no rate. Mark a missing threshold as inapplicable.
- For a defined miss rate with independent Bernoulli outcomes, compare its one-sided 95% upper bound with 1 − q. If dependence is unresolved, report the observed fraction without a binomial verdict.
- Record what the row supports under the main skill’s claim-strength rules.

In a ramp with a fixed hold time, low-load steps complete far fewer requests than high-load steps, so count each population separately per step. A ledger row left blank is a check not done; the report does not state that percentile until the row is filled.

If the computed number shows the trap does not apply, write nothing about it.

## Rules

- **Nominal tail below about 10:** the value rests on a handful of requests. Report it with that count, or as a range across runs, and draw no pass or fail from it. For p99 over 500 requests, the nominal tail size is 5. [`load-testing`, convention for the threshold of 10]
- **One run is one observation of the system.** Requests inside a run share its warm caches, batch state, and neighbors, and in a closed-loop run each request waits on the previous one, so they are not independent units for a claim about the configuration. A single run supports "observed in one run" at any n; a bound over its requests does not raise that to "demonstrated" and stays out of the report unless a decision sentence uses it.
- **Independent trials only.** For zero misses in A eligible attempts with a common miss probability, the one-sided 95% Clopper-Pearson upper bound is 1 − 0.05^(1/A). A bound at or below 1 − q requires A ≥ ln 0.05 / ln q, at least 59 attempts for q = 0.95, 299 for 0.99 and 2,995 for 0.999.
- **Demonstrated pass:** apply the predeclared criterion to independent units as in the main skill. Per-request bounds within runs cannot establish a configuration-level result.
- **Borderline.** A point estimate may meet the target while its bound does not. With 2 misses in 70 independent attempts, the observed miss rate is 2.9% and the one-sided 95% exact upper bound is 8.7%.
- **Interval for the quantile itself:** from raw rows, a 95% interval for a quantile runs between two order statistics. For p99 of 1,000 requests it spans the 4th to 18th largest values. Give this interval when the reader needs the value rather than a pass or fail. [order statistics]
- **Across load steps:** list each step's percentile beside its tail count. A percentile that falls as load rises, or jumps and returns, with a nominal tail below 10, may reflect sampling noise. It supports no operating point and no curve fitted through it; the step's lower percentiles, such as p50 and p90, carry the shape instead.
- **No averaging of percentiles** across runs, steps, or instances; merge raw rows or histograms. [`load-testing`]
- **Achieved rate:** a step where the achieved send rate fell below the target rate is invalid for latency claims, since the generator omitted the requests that would have waited longest. [Tene, `load-testing`]
- **Throughput counts valid successes only;** a fast error response raises apparent throughput. [`load-testing`]
- **Precision follows the nominal tail size.** For p99 with a nominal tail size of 5, use two significant figures.

## Chart

Per-run dots on a log latency axis against the threshold line, labelled with requests per run. With raw rows, an ECDF or CCDF per condition. For a ramp, percentiles against offered load, with steps whose nominal tail size is under 10 drawn hollow or omitted for that percentile, and aligned panels for throughput and errors.

See [sources](../sources.md).
