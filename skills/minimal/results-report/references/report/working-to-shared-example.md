# Worked Example: Working Evaluation Report → Shared Team Page

This synthetic example demonstrates how to distill an 8-part **working evaluation report** (used by the owner to steer research and audit every number) into a 1-screen **shared team page** (used by busy teammates to align and decide in under 60 seconds) without dropping caveats or inventing unsupported causes. Every number below derives from one internally consistent dataset.

---

## 1. Source: Full Working Evaluation Report (Owner View)

```markdown
# Retrieval Router v2 vs v1 Latency & Accuracy Evaluation (Working Report)

## 1. Conclusion and cause
Router v2 reduced 2.5 s deadline misses from 14/60 (23.3%) to 2/60 (3.3%) across 3 matched runs (20 queries × 3 repeats) and cut median timed latency from 2.4 s to 1.3 s. Instrumented cache counters recorded 18 duplicate origin rebuilds on hot misses in v1 versus 0 in v2 after replacing per-request rebuilds with a single-flight lock; all 3 v1 timeouts (10 s) disappeared on Query #14. Latency improvement held in every run. On verified gold accuracy, v2's overall edge (+3/60 = +5.0 pp: 52/60 vs 49/60) comes entirely from eliminating v1's 3 Query #14 timeouts—on the 19 matched queries that completed on both routers (57 attempts each), accuracy was identical (49/57 = 86.0% on both).

Evidence line: Denominator funnel: 60 eligible attempts per system -> v1 had 3 infra timeouts at 10 s (1 per run, all on Query #14 cold multi-shard join) excluded from success-only latency -> 57 timed successes (19/run) for v1 vs 60 timed successes (20/run) for v2. All 60 attempts count in the 2.5 s deadline miss rate and overall accuracy; conditional accuracy uses the 57 matched non-timeout attempts.

## 2. Construction and main chart
Same 20 production-sampled queries replayed 3 times each under identical 4-worker concurrency on staging cluster `eu-eval-2`. Only the cache-miss lock changed between v1 (per-request fetch) and v2 (single-flight lock).
[Figure 1: router_v2_runs.png — Editorial title: "Router v2 cuts 2.5 s misses from 14/60 to 2/60 across all 3 runs"]

## 3. Evidence table
Shared conditions: 20 matched queries × 3 runs (60 attempts/system), staging cluster eu-eval-2, 2.5 s SLA.

| System | Deadline misses (k/A) | Timed successes (n) | Duplicate rebuilds | Median latency | Run p95s (R1 / R2 / R3) | Overall accuracy (60) | Matched-completed accuracy (57) |
| --- | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| Router v1 (baseline) | 14/60 (23.3%) | 57 (19/run) | 18 | 2.4 s | 3.8 / 4.1 / 3.6 s | 49/60 (81.7%) | 49/57 (86.0%) |
| Router v2 (single-flight) | 2/60 (3.3%) | 60 (20/run) | 0 | 1.3 s | 2.3 / 1.9 / 2.2 s | 52/60 (86.7%) | 49/57 (86.0%) |

## 4. Limits on the claim
- Three v1 attempts timed out at 10 s (1 per run on Query #14) and are excluded from v1's success-only median and p95 (57 timed successes); they remain counted in the 14/60 deadline miss rate and 49/60 overall accuracy.
- Nominal p95 tail per run is 19 × 0.05 = 0.95 queries for v1 and 20 × 0.05 = 1.00 query for v2 (both below 10), so per-run p95 values are descriptive only and do not establish SLA compliance on their own.
- On the 19 non-timeout queries (57 completed attempts), both systems scored 49/57 (86.0%); v2 did not improve answer quality beyond preventing Query #14 timeouts.

## 5. Secondary views
Per-run 2.5 s deadline misses: v1 [5, 5, 4] of 20 (each run includes 1 Query #14 timeout); v2 [1, 0, 1] of 20 (0 timeouts; consistent with per-run p95s 2.3 / 1.9 / 2.2 s all below 2.5 s).

## 6. Not measured
- Sustained 10x peak load over 30 minutes (tests lock contention and head-of-line waiter buildup; requires load-generator soak run).
- Multi-region failover traffic (tests lock state recovery during region cutover; requires staging chaos test).

## 7. Open questions
- Should we wait for the 30-minute soak test before enabling a 10% canary flag, or run the soak in parallel with a guarded 10% canary?

## 8. Statistical methods and reproduction
Scripts: `eval/replay_router.py --seed 42 --repeats 3`, commit `a1b2c3d`, dataset `queries_v4.jsonl` (SHA256 `9f8e...`). No Wilson CI reported because 3 repeats share the same 20 queries.
```

---

## 2. Target: Shared Team Page (Notion / Team Readout)

```markdown
**Review:** Sign-off requested (Platform lead · Thu 14:00) · **Rollback:** Reversible via feature flag (auto-off if >=1 ten-second timeout or >10% 2.5 s misses in a 5-min window) · **Default:** Wait for explicit approval (no silent rollout)

> Replacing per-request cache rebuilds with a single-flight lock cut 2.5 s deadline misses from 14/60 (23.3%) to **2/60 (3.3%)** across 3 matched staging runs, eliminated all 18 duplicate origin rebuilds and 3 Query #14 timeouts, and lowered median timed latency from 2.4 s to 1.3 s (held in every run). On the 19 queries that completed without timeout on both routers, verified gold accuracy was identical (49/57 = 86.0%). Sustained 10x peak load and multi-region failover remain unmeasured.

![Router v2 cuts 2.5 s misses from 14/60 to 2/60 across all 3 runs; 20 matched staging queries x 3 repeats, 2.5 s SLA](router_v2_runs.png)

Same 20 production-sampled queries replayed 3 times on staging (60 eligible attempts per router; only the cache-miss lock changed). Funnel: v1 60 attempts → 3 timeouts excluded from timed latency → 57 timed successes; v2 60 → 0 → 60. Full evidence and logs: [Working Evaluation Report](link-to-working-report).

## Comparison (all tested systems)

| Metric | Router v1 (baseline) | Router v2 (single-flight) | Change & interpretation |
| --- | ---: | ---: | --- |
| 2.5 s deadline misses (all 60) | 14/60 (23.3%; 3 timeouts, 11 late) | 2/60 (3.3%; 0 timeouts, 2 late) | -12/60 (-20.0 pp); held in every run ([5,5,4] vs [1,0,1]) |
| Duplicate origin rebuilds | 18 | 0 | -18; instrumented cache-miss counter |
| Median timed latency | 2.4 s (n=57) | 1.3 s (n=60) | -1.1 s (-45.8%); v1 excludes 3 timeouts at 10 s |
| Verified accuracy (all 60) | 49/60 (81.7%) | 52/60 (86.7%) | +3/60 (+5.0 pp); entirely from v1's 3 Query #14 timeouts |
| Verified accuracy (matched 57) | 49/57 (86.0%) | 49/57 (86.0%) | 0 pp; no regression on completed queries |

## Key takeaways
- Latency and timeouts dropped in every run because single-flight locking reduced duplicate origin rebuilds from 18 to 0, removing all 3 ten-second timeouts on Query #14.
- Answer quality did not regress, and did not improve independently of timeouts: once Query #14's 3 timed-out attempts are separated, both routers scored 49/57 (86.0%).
- Two production risks remain unmeasured: 30-minute 10x peak soak load (lock contention / waiter buildup) and multi-region failover.

## Decision options (Platform lead · Thu 14:00)

| Option | Rollout sequence | Trade-off |
| --- | --- | --- |
| Option A (recommended) | Run 30-min 10x soak in staging first, then enable 10% canary flag | Adds ~1 hour pre-work; catches lock contention before touching prod traffic |
| Option B (parallel) | Enable guarded 10% canary now with automated 5-min rollback while running soak | Faster prod traffic signal; exposes 10% traffic before soak completes |
| Option C (hold) | Complete both soak and multi-region failover chaos test before 10% canary | Lowest risk; delays verified latency/timeout gains longest |

<toggle heading="h3">Setup parameters and per-run breakdown
- Cluster and revision: staging `eu-eval-2`, 4 workers, `queries_v4.jsonl` (20 queries × 3 runs), seed 42, commit `a1b2c3d`.
- Per-run p95 (descriptive only; nominal tail 0.95 queries/run for v1 n=19, 1.00 query/run for v2 n=20): v1 3.8 / 4.1 / 3.6 s, v2 2.3 / 1.9 / 2.2 s.
- Per-run 2.5 s deadline misses (of 20): v1 [5, 5, 4], v2 [1, 0, 1].
</toggle>
```

---

## 3. Cut vs. Kept Audit (Why Nothing Important Was Lost)

| Working Report Item | Shared Team Page Handling | Why |
| --- | --- | --- |
| 8-section scaffold | Collapsed into Header + Callout + Figure + 5-row Metrics Table + 3 Takeaways + Decision Options | Teammates align and decide from Screen 1; depth stays 1 click away |
| Timeout confounding in accuracy | Shown side by side (`all 60` vs `matched 57`) | Prevents attributing Query #14 infrastructure timeouts to model answer quality |
| Per-run p95 & nominal tail (`0.95` / `1.00`) | Moved inside 1-level toggle with exact per-arm `n` | Keeps small-tail descriptive numbers accurate without cluttering Screen 1 |
| Explicit sign-off default | Waits for approval (`no silent rollout`) | Never turns silence into approval when asking for explicit sign-off |
| Seeds, commit SHAs, scripts | Kept once inside the collapsed setup toggle + linked working report | Preserves full reproducibility without repeating metadata across three sections |
