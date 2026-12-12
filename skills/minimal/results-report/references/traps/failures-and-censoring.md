# Failures and Censoring

**Applies when:** attempted differs from completed, or any timeout, truncation, error response, or exclusion exists.

**Compute and write in the trap ledger, per condition:** the eligible attempt count, outcomes by type, and exclusions with reasons. Keep exclusions outside both counts of the eligible failure rate.

If the computed number shows the trap does not apply, write nothing about it.

## Rules

- For time to a successful response, label percentiles computed over timed successes. Record errors and timeouts separately. If any successes lack timing, report coverage and avoid generalizing to all successes.
- A 500 response in 10 ms has 10 ms of observed error latency. A timeout after 30 s records 30 s of client waiting. If the request was still pending when observation stopped, only a lower bound on completion time is known. Do not assign the timeout duration to every failure.
- For success within a deadline, count each failed attempt as one miss even if it failed quickly. For example, 101 timeouts and 23 late successes among 2,500 eligible attempts give 124 / 2,500 = 4.96% misses. The 2,399 successes form a separate latency sample when all have timing.
- If the requested percentile covers all attempts, define the event and censoring rule first. If the observations cannot identify it, give a justified bound or mark it unknown. Label any assigned failure penalty explicitly.
- Unequal failure rates between compared rows are a finding, placed beside the latency comparison. A configuration with lower success-only latency and more timeouts may be the worse one. [`evaluation-analysis`]
- In evals, a system that fails to answer hard items scores higher on the items it does answer. Report the items lost per system and where they fall. [`evaluation-analysis`]
- Budget exhaustion, such as turns, tokens, or wall time running out, is its own outcome and is counted. [`evaluation-design`]
- Report the client timeout and any variation across attempts. [`load-testing`]

## Chart

Show the success-only latency distribution beside failure shares, with separate labels for errors and timeouts. A curve of cumulative successes divided by all eligible attempts ends at the success fraction.

See [sources](../sources.md).
