# Failures and Censoring

**Applies when:** attempted differs from completed, or any timeout, truncation, error response, or exclusion exists.

**Compute and write in the trap ledger, per condition:** the failure share f by type (timeout, 429, 5xx, empty or invalid output, excluded), and f compared with 1 − q for each reported percentile.

If the computed number shows the trap does not apply, write nothing about it.

## Rules

- The evidence table says whether each percentile covers successes only or all attempts. A percentile over successes alone drops the slowest requests and understates the tail once failures appear. [`load-testing`, `copydesk` measurements]
- A failed or timed-out request counts as taking at least the timeout.
  - When f is below 1 − q, recompute the percentile over all attempts with failures at the timeout, or state the direction of the bias.
  - When f is at or above 1 − q, the percentile is censored: write "at least T", the timeout, with no point value.
- Synthetic example: 1 failure in 36 requests is 2.8%, above the 1% a p99 leaves, so that run's success-only p99 says nothing about its p99.
- Unequal failure rates between compared rows are a finding, placed beside the latency comparison. A configuration with lower success-only latency and more timeouts may be the worse one. [`evaluation-analysis`]
- In evals, a system that fails to answer hard items scores higher on the items it does answer. Report the items lost per system and where they fall. [`evaluation-analysis`]
- Budget exhaustion, such as turns, tokens, or wall time running out, is its own outcome and is counted. [`evaluation-design`]
- The client timeout bounds every observed latency and is reported with the results. [`load-testing`]

## Chart

Failures as a labelled band at the top of the latency axis, or an ECDF that ends below 1 at the failure share. Never drop failures silently from a latency chart.

See [sources](../sources.md).
