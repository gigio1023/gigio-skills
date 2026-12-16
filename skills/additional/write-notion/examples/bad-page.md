# [2026-10-14] Queue stuff, benchmark, and discussion

<!-- Synthetic bad example for write-notion. Illustrates repeat defects that the pre-publish checklist catches. -->

<table_of_contents/>

<callout icon="📝" color="blue_bg">
Overview of our queue evaluation

This page summarizes our recent benchmark runs and meeting discussion so the team can align on a background job queue for order notifications and share feedback.
</callout>

---

## 💡 Why we ran this benchmark and what the team felt during the meeting

During Tuesday's sync, <mention url="user://example-alex"/> and <mention url="user://example-sam"/> discussed how the order-notification worker currently drops retries when pods restart, and we spent two days running scripts from `bench/queue/run_v3.sh` in our local checkout (with the retry patch from PR #418 / commit `9a3f1c` applied) to see how `opt-pg`, `opt-rs`, and `opt-rmq` behave under load. First we cleaned up the meeting notes against Slack messages to make sure the names were right, and then we ran three five-minute staging runs at 1,000 orders per second with twelve workers and a 100 ms delivery timeout. In those runs `opt-pg` achieved a p99 dispatch latency of 42 ms (ranging from 39 ms to 45 ms across runs) with 0.00% duplicate deliveries and $0 in extra monthly hosting cost because it reuses our existing PG database, whereas `opt-rs` achieved 9 ms p99 (8 to 11 ms) with 0.02% duplicates during consumer rebalance at $480 per month for a managed cluster and `opt-rmq` achieved 16 ms p99 (14 to 19 ms) with 0.01% duplicates at $620 per month for a three-node cluster. Based on this discussion, we have finalized and decided to deploy `opt-pg` immediately, although as discussed above we should be very careful because staging traffic might differ from production and further testing may be required before drawing definitive conclusions.

---

## 📊 Comparison of options we tried

| ID | Details and notes | Cost and ops |
| --- | --- | --- |
| q1 (`opt-pg`) | Uses PG `SKIP LOCKED` on the existing primary database. In our staging test at 1,000 orders/s it reached 42 ms p99 (39–45 ms) with 0.00% duplicates, which is well under our 200 ms budget, though we still worry about table bloat if email sending stalls for hours. | $0 extra/mo. No new broker to run, though DBAs should monitor autovacuum closely. |
| q2 (`opt-rs`) | Uses Redis Streams on a new HA cluster. Fastest at 9 ms p99 (8–11 ms), but saw 0.02% duplicate deliveries during rebalance and needs a new managed cluster plus ops runbooks. | $480/mo plus new on-call alerts and failover drills. |
| q3 (`opt-rmq`) | Uses RMQ 3.13 across 3 nodes. 16 ms p99 (14–19 ms) with 0.01% duplicates and strong fan-out routing if more consumers subscribe later. | $620/mo plus cluster upgrades and queue monitoring. |

---

## 🔍 Follow-up items and misc details

<details>
<summary>More info</summary>

<toggle>Click here for open questions and actions

- **What**: Ask <mention url="user://example-alex"/> whether autovacuum keeps bloat under 20% during a 4-hour email outage (14M queued rows), test due 2026-10-21.
- **What**: Ask checkout team if multi-consumer fan-out is needed before Q2, before architecture sign-off on 2026-10-23.

</toggle>
</details>

---

## ⚠️ Evidence, Limitations, and Artifacts

- Note: This document was drafted from local benchmark logs and Slack messages; all numbers are subject to staging environment caveats and should not be interpreted as guaranteed production SLAs.
- Raw CSV output: `bench/queue/results-2026-10-14.csv` (see local branch `feat/queue-bench` for the chart PNG `charts/queue_p99.png`).
- Excerpt from meeting transcript: "Alex: yeah maybe PG is fine for now if bloat doesn't blow up, let's check next week — Sam: sounds reasonable if checkout doesn't need fan-out yet."
