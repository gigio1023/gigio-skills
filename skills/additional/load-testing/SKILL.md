---
name: load-testing
disable-model-invocation: true
description: >
  Design or interpret a service capacity benchmark, or run it only on explicit request for a system the user owns or operates, for "load test", "p95 under load", "부하 테스트" or "몇 QPS까지 버텨", NOT model quality evaluation (evaluation-design), bottleneck diagnosis (bug-diagnosis), or a report from existing results (results-report).
---

# Service capacity under load

Start with the project's benchmark and deployment record. Keep the scenario, workload assumptions, revision, thresholds, commands and results with that benchmark. A request for design or interpretation grants no permission to generate load. Quality evaluations alone cannot establish serving capacity.

## Scope and limits

Send load only on explicit request to systems the user owns or operates. For a shared or production environment, obtain the operator's authorization, rate or concurrency ceiling, duration, time window, abort conditions and notification plan. Stay within those limits and stop when a threshold is reached. Exclude third-party endpoints. Inspect existing records first and ask together about missing limits, data permissions and the result that will change a decision.

Define the latency percentile and threshold, error ceiling, minimum duration and relevant workload segments before interpreting results. Separate an agreement for the traffic mix from a requirement for each segment. For example, an overall p95 under 150 ms can coexist with a long-input p95 of 260 ms. Report both and apply each agreed threshold to its own population.

## Workload and environment

- Record the deployment and model revisions, serving engine, hardware and sharing, replica count, autoscaling state, quantization, batching, caches and gateway path. Change one setting at a time when comparing configurations.
- Derive a permitted traffic profile from request types, input and output lengths, arrival patterns and shared prefixes. Record cache hit rates. Replaying a small set can measure cache performance alone. Examine short and long inputs separately and within the mix.
- Match open arrivals to independent callers and closed concurrency to a fixed worker pool. With a closed pool, slower responses reduce the send rate. Always run the load generator from a dedicated remote host in the same network zone as the target—never generate load from a local laptop (client Wi-Fi/WAN jitter, socket exhaustion, and laptop CPU contention distort both offered rate and tail latency). Use [generator checks](references/load-generators.md) to identify skipped sends or omitted waits.
- Within the approved plan, step through rates or concurrency levels. Exclude warm-up and transitions. Identify stable windows with enough observations for every reported tail percentile: require nominal tail size `n * (1 - q) >= 10` (for example, `n >= 200` timed successes for p95 and `n >= 1,000` for p99); below ~10 tail observations, mark the percentile too sparse for a pass/fail verdict. Refine the range near a limit only within scope.

## Evidence per step

Record the window, target and actual send rates, successful throughput, **SLO goodput** (requests per second simultaneously meeting every latency, TTFT/ITL, and completion budget), sample count, queue depth, **KV-cache preemption/swap counts**, and resource use. For streaming LLM services, report TTFT, **ITL/TPOT p95 and p99**, and output tokens per second. Measure intended-to-actual send delay separately from response latency. Merge samples or compatible histograms across instances before calculating percentiles.

Keep **success-only latency percentiles** (`p50`, `p95`, `p99` over `n` timed successes, with nominal tail `n * (1 - q)`) strictly separate from the **all-attempt missed-deadline rate** (`k / A`, where `A` counts all eligible attempts and `k` counts timeouts, errors, rejected requests, invalid outputs, and late successes once each). Record retries as additional attempts. Preserve intended send time, actual send time, completion time, input length, output length and status under project retention rules. Never treat absent measurements as zero.

If the target is 100 requests per second and the generator sends 80, mark the target unverified even when every response meets its budget. Check generator lag, dropped iterations, network limits, gateway throttling and server queues before attributing a limit. A missed latency budget alone does not establish saturation.

## Result and limits

Match claim strength to replication (`results-report` rules): a single run (`K = 1`) supports only **"observed in one run"** (never "demonstrated" or sustained capacity), however many requests it holds; **"held in every run"** or **"demonstrated"** requires `K >= 3` independent runs across the target step. Any multi-replica capacity or replica count extrapolated from single-replica steps MUST be labelled **`derived`** under an explicit scaling assumption (such as linear scaling), never reported as measured.

Report the highest **achieved, stable** step meeting the latency and error budgets for each required workload, with its run count `K`, nominal tail size, and missed-deadline rate `k / A`. Separate that observation from any proposed planning margin. If the highest measured step passes, the upper limit may remain unknown. State uncovered pathways and the conditions that require a rerun. Keep the command, generator version, workload, thresholds and evidence in the project. See the [synthetic record](references/worked-example.md) for an example and [sources](references/sources.md) for background.
