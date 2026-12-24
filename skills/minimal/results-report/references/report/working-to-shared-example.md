# Worked Example: Working Evaluation Report → Shared Team Page

This synthetic example demonstrates how to distill an 8-part **working evaluation report** (used by the owner to steer research and audit every number) into a 1-screen **shared team page** (used by busy teammates to align and decide in under 60 seconds) without losing any decision-changing caveat.

---

## 1. Source: Full Working Evaluation Report (Owner View)

```markdown
# Retrieval Router v2 vs v1 Latency & Accuracy Evaluation (Working Report)

## 1. Conclusion and cause
Router v2 reduced deadline misses from 14/60 to 2/60 across 3 matched runs (20 queries × 3 repeats) and cut median latency from 2.4 s to 1.3 s because single-flight key locking eliminated duplicate upstream rebuilds on hot misses. Held in every run for latency; accuracy on the 60-attempt set is measured (+5 pp) and borderline (flip count = 2 queries).

Evidence line: Denominator funnel: 60 eligible attempts per system -> 3 infra timeouts excluded from success-only latency (v1: 3, v2: 0) -> 57 timed successes (v1) / 60 (v2). All 60 attempts count in the 2.5 s deadline rate. Evidence tier: verified execution checks + human gold labels.

## 2. Construction and main chart
Same 20 production-sampled queries replayed 3 times each under identical 4-worker concurrency on staging cluster `eu-eval-2`. Only the cache-miss lock changed between v1 (per-request fetch) and v2 (single-flight lock).
[Figure 1: router_v2_runs.png — Editorial title: "Router v2 misses 2/60 attempts vs v1's 14/60 across all 3 runs"]

## 3. Evidence table
Shared conditions: 20 matched queries × 3 runs (60 attempts/system), staging cluster eu-eval-2, 2.5 s SLA.

| System | Deadline misses (k/A) | Timed successes (n) | Median latency | Run p95s (R1 / R2 / R3) | Accuracy (verified) |
| --- | ---: | ---: | ---: | --- | --- |
| Router v1 (baseline) | 14 / 60 (23.3%) | 57 | 2.4 s | 3.8 s / 4.1 s / 3.6 s | 49 / 60 (81.7%) |
| Router v2 (single-flight) | 2 / 60 (3.3%) | 60 | 1.3 s | 2.3 s / 1.9 s / 2.2 s | 52 / 60 (86.7%) |

## 4. Limits on the claim
- Three v1 attempts timed out at 10 s and are excluded from v1's success-only median/p95; they remain counted in the 14/60 deadline miss rate.
- Accuracy gain (+3/60 = +5.0 pp) is borderline: flipping 2 paired query outcomes eliminates the edge.
- Nominal p95 tail per run is only 20 × 0.05 = 1.0 query, so per-run p95 values are descriptive, not SLA proof.

## 5. Secondary views
Per-query win/loss breakdown: v2 won 5 paired queries, v1 won 2, 13 tied. All 3 v1 timeouts occurred on Query #14 (cold multi-shard join).

## 6. Not measured
- Multi-region failover traffic (requires staging chaos test, ~2 hours).
- Sustained 10x peak load over 30 minutes (requires load-generator soak run).

## 7. Open questions
- Should we ship v2 behind a 10% canary flag now (Type 2 reversible) before running the 30-minute soak test?

## 8. Statistical methods and reproduction
Scripts: `eval/replay_router.py --seed 42 --repeats 3`, commit `a1b2c3d`, dataset `queries_v4.jsonl` (SHA256 `9f8e...`). No Wilson CI reported because 3 repeats share the same 20 queries.
```

---

## 2. Target: Shared Team Page (Notion / Team Readout)

```markdown
**Review:** Sign-off requested (Platform lead · Thu 14:00) · **Rollback:** Reversible via feature flag (auto-off on any 10 s timeout or >10% SLA misses) · **Default:** Enable 10% canary Thursday 14:00 unless blocked

> Router v2 cuts 2.5 s deadline misses from 14/60 to 2/60 across 3 matched runs by replacing per-request cache rebuilds with a single-flight lock (held in every run for latency; accuracy gain of +5 pp is borderline—2 flipped queries erase the margin).

![Router v2 deadline misses across 3 runs](router_v2_runs.png)

*Construction:* Same 20 production-sampled queries × 3 repeats on staging (`eu-eval-2`); only the cache-miss lock changed. Funnel: 60 eligible attempts/system (3 v1 timeouts counted as deadline misses and excluded from success-only latency).

## Key takeaways
- Latency improved consistently: v2 stayed under 2.5 s in **58/60 attempts** (median 1.3 s vs. v1's 2.4 s) because duplicate upstream rebuilds on hot misses disappeared.
- Accuracy did not regress, but is not yet decisive: v2 scored 52/60 vs. 49/60 (verified gold labels); 2 flipped queries would erase the margin.
- Remaining gap before 100% rollout: sustained 10x peak load and multi-region failover are not measured yet.

## Comparison (all tested systems)

| System | 2.5 s deadline misses | Median latency | Verified accuracy |
| --- | ---: | ---: | ---: |
| Router v1 (baseline) | 14 / 60 (incl. 3 timeouts) | 2.4 s | 49 / 60 (82%) |
| Router v2 (single-flight) | 2 / 60 (0 timeouts) | 1.3 s | 52 / 60 (87%) |

## Next actions
- Platform lead sign-off: approve 10% canary flag rollout on Thursday while we run the 30-minute soak test.
- Full evidence, per-run tables & reproduction: [Working Evaluation Report →](link-to-working-report)

<toggle heading="h3">Setup parameters and per-run breakdown
- Staging cluster `eu-eval-2`, 4 workers, `queries_v4.jsonl` (20 queries × 3 runs), seed 42.
- Per-run p95 (descriptive only; nominal tail = 1.0 query/run): v1 `3.8 / 4.1 / 3.6 s`, v2 `2.3 / 1.9 / 2.2 s`.
- Paired win/loss on accuracy: v2 +5 / v1 +2 / 13 tied.
</toggle>
```

---

## 3. Cut vs. Kept Audit (Why Nothing Important Was Lost)

| Working Report Item | Shared Team Page Handling | Why |
| --- | --- | --- |
| 8-section scaffold | Collapsed into Header + Callout + Figure + 3 Takeaways + 2-row Table + Next Actions | Teammates decide from the first screen; depth moves behind one link and one toggle |
| Standalone `Limits` section | Folded directly into claim strength (`borderline, flip count = 2`) and table (`incl. 3 timeouts`) | Prevents readers from skipping a detached caveat dump at the bottom |
| Per-run p95 & nominal tail (`1.0`) | Moved inside 1-level toggle | Keeps descriptive small-tail numbers accurate without cluttering the first screen |
| Figure title prose repetition | Kept inside the editorial PNG only; surrounding prose explains *construction*, not the chart title again | Eliminates double-reading the exact same sentence above and inside the image |
| Scripts, SHAs, statistical rationale | Linked via `[Working Evaluation Report]` | Reproducibility stays 1 click away for auditors without slowing down team alignment |
