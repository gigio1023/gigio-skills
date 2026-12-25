# Worked Example: Text-Classification Service

The service, numbers, and environment below are synthetic. They show the shape of a result record and which conclusions its step table supports.

## Question

An HTTP service assigns each incoming document to one of 40 categories before the document is indexed for retrieval. The team needs the replica count for an expected peak of 520 requests per second. Budget: p95 end-to-end latency at the service of at most 150 ms, with errors below 0.1%.

An earlier evaluation run logged 38 requests per second for the same classifier on the same hardware. That harness sent requests at a fixed concurrency of 4 to score accuracy, so the figure is not a capacity measurement and the record does not use it.

## Record

- **Environment:** staging cluster; one replica on one dedicated 24 GB GPU, 8 vCPU, 32 GB RAM; inference server 2.4.1 with dynamic batching (max batch 32, max queue delay 5 ms); 350M-parameter encoder classifier in FP16 at model revision `a1b2c3d`; service revision `4e5f6a7`; no response cache.
- **Workload:** 120,000 inputs sampled from one week of request logs, used under the service's data-handling rules. Input length median 180 tokens, p90 900 tokens, truncated at 2,048; 12% of inputs exceed 512 tokens. Each step draws a fresh random sample from the pool. Open-loop arrivals at a fixed rate, because callers are independent upstream services.
- **Not represented:** the API gateway and its authentication (requests went to the internal endpoint), client retries, cold starts, autoscaling, more than one replica, and the year-end mix, in which long documents are about twice as common.
- **Method:** k6 `constant-arrival-rate` executor, one scenario per step, from a dedicated remote generator host in the same network zone (never from a local laptop). Single run (`K = 1`) per step; steps of 50 to 300 requests per second, plus 225 added around the bend. Each step held 5 minutes with the first 60 seconds discarded (240 s steady window: `n >= 12,000` timed successes per step, giving nominal p99 tail `n * (1 - 0.99) >= 120 >= 10`). Client timeout 5 s, retries off.

## Step table (logged mix, `K = 1` run per step)

| Target (req/s) | Sent (req/s) | Successful (req/s) | SLO goodput (req/s) | Success-only p50 / p95 / p99 (ms) | Errors | Missed 150 ms deadline (`k / A`) | GPU util | Queue depth p95 |
|---:|---:|---:|---:|---|---:|---:|---:|---:|
| 50 | 50 | 50.0 | 49.9 | 21 / 48 / 71 | 0.00% | 18 / 12,000 (0.15%) | 18% | 1 |
| 100 | 100 | 100.0 | 99.8 | 23 / 55 / 84 | 0.00% | 48 / 24,000 (0.20%) | 35% | 2 |
| 150 | 150 | 150.0 | 149.3 | 27 / 68 / 105 | 0.00% | 162 / 36,000 (0.45%) | 54% | 4 |
| 200 | 200 | 200.0 | 198.1 | 34 / 96 / 148 | 0.01% | 456 / 48,000 (0.95%) | 72% | 9 |
| 225 | 225 | 225.0 | 216.9 | 41 / 138 / 260 | 0.02% | 1,944 / 54,000 (3.60%) | 81% | 17 |
| 250 | 250 | 249.9 | 223.0 | 61 / 212 / 410 | 0.05% | 6,480 / 60,000 (10.80%) | 91% | 38 |
| 300 | 300 | 293.1 | 48.0 | 840 / 2,900 / 4,700 | 2.30% | 60,480 / 72,000 (84.00%) | 97% | 220 |

Each row follows the requests sent during the 240 s steady window to completion or timeout (`n * (1 - 0.99) >= 120 >= 10` at every step). Success-only percentiles cover timed successes (`n`) only and are reported separately from the all-attempt missed-deadline rate `k / A` (counting timeouts, errors, and late successes > 150 ms once each against all `A` eligible attempts). SLO goodput counts requests per second succeeding within the 150 ms budget. For a streaming LLM endpoint, add TTFT, ITL/TPOT p95/p99, and KV-cache preemption counts alongside queue depth. At 300 req/s the errors are timeouts and success-only percentiles omit those timed-out requests, while `k / A` captures both timeouts and late completions.

Generator checks: `dropped_iterations` was 0 at every step, generator CPU peaked at 22%, and the round trip to the service was 0.4 ms. GPU utilization and queue depth climb alongside latency. This suggests a server-side limit, but the measurements do not isolate a cause.

## Input length split

Separate runs used short and long inputs from the same source. The step ranges were adjusted for each workload while the latency and error budgets stayed fixed.

| Workload | Highest rate meeting budget (req/s) | Budget crossing (req/s) |
|---|---:|---:|
| Short only, up to 256 tokens | 400 | 400 to 450 |
| Logged mix, 12% above 512 tokens | 225 | 225 to 250 |
| Long only, 1,024 to 2,048 tokens | 60 | 60 to 80 |

## Conclusion

**Observed in one run (`K = 1`):** one replica in this staging environment stayed under p95 150 ms with errors below 0.1% up to 225 requests per second of the logged mix (missed 150 ms deadline 3.60%, SLO goodput 216.9 req/s). Latency bends between 225 and 250 requests per second while the remote generator and network stay well below their limits. Because each step ran once (`K = 1`), this single run cannot demonstrate sustained capacity; establishing **"held in every run"** requires repeating the target step across `K >= 3` independent runs.

**Derived estimate (not measured):** planning at 200 requests per second per replica leaves headroom above the mean rate, giving a **`derived`** estimate of three replicas for a 520 requests per second peak under an unmeasured linear-scaling assumption behind the load balancer.

Linear scaling, multi-run stability (`K >= 3`), gateway latency and capacity under the year-end mix remain unmeasured. The split runs show that long inputs cost several times more than short ones, so a mix with twice the long share needs its own run rather than an estimate from this table.

## Next tests

- Repeat the 200 and 225 req/s single-replica steps for `K >= 3` independent runs to verify run-to-run stability.
- Three replicas behind the load balancer, stepping from 450 to 700 requests per second with the same workload, to replace the `derived` scaling estimate with measured multi-replica capacity.
- The year-end mix, built from last year's logs for that period.
- A comparison of max batch 32 and 64 under this workload, changing nothing else, if the team wants more per-replica headroom.

Why p99 grows faster than p95 from 200 requests per second onward is a diagnosis question for `bug-diagnosis`, which receives this table and the 225 step as the reproducing condition.

## Artifacts

The run directory holds the k6 script, the exact command line for each step, the per-request results, and the server metrics export for the same time window.
