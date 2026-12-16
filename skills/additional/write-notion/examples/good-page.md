# Order-notification background job queue selection

<!-- Synthetic good example for write-notion. Same underlying facts as bad-page.md, structured for the Engineering Decisions database (Date: 2026-10-14, Status: Proposed, Owner: Platform Lead). -->

<callout icon="📌" color="gray_bg">Proposal: use PostgreSQL 16 (SKIP LOCKED) for phase 1 order notifications

- Meets the 200 ms p99 dispatch budget in all 3 staging runs (42 ms p99, 0.00% duplicates) with $0 extra infrastructure cost.
- Status: Proposed (not yet approved). Platform Lead runs the 4-hour backlog bloat test by 2026-10-21; architecture sign-off is set for 2026-10-23.
</callout>

PostgreSQL 16 stays well inside the 200 ms p99 latency budget at 1,000 orders/s while avoiding a new managed cluster.

![P99 dispatch latency by queue backend at 1,000 orders/s (3 runs, 5 min each, 12 workers).](file-upload://example-queue-latency-chart)

<table header-row="true" fit-page-width="true">
<colgroup>
<col width="220" />
<col width="140" />
<col width="140" />
<col width="180" />
<col width="120" />
</colgroup>
<tr>
<td>Queue backend</td>
<td>p99 dispatch latency</td>
<td>Duplicate delivery</td>
<td>New infrastructure</td>
<td>Monthly cost</td>
</tr>
<tr>
<td>PostgreSQL 16 (SKIP LOCKED)</td>
<td>42 ms (39–45 ms)</td>
<td>0.00%</td>
<td>None (existing primary)</td>
<td>$0</td>
</tr>
<tr>
<td>Redis 7.2 (Streams)</td>
<td>9 ms (8–11 ms)</td>
<td>0.02% (on rebalance)</td>
<td>Managed HA cluster</td>
<td>$480</td>
</tr>
<tr>
<td>RabbitMQ 3.13</td>
<td>16 ms (14–19 ms)</td>
<td>0.01%</td>
<td>3-node managed cluster</td>
<td>$620</td>
</tr>
</table>

## Why PostgreSQL fits phase 1

- Keeps notification queueing inside the existing PostgreSQL 16 primary database, avoiding a new broker to monitor and upgrade.
- Satisfies the 200 ms p99 dispatch target in all 3 staging runs at 1,000 orders/s, with zero duplicate deliveries observed.
- Reuses existing SQL transactions so order writes and notification enqueues commit atomically without outbox polling.

## What would change the choice

- Sustained throughput above 3,000 orders/s or fan-out to more than 5 downstream consumers favors RabbitMQ 3.13 despite its $620/month cost.
- Sub-15 ms dispatch latency requirements favor Redis 7.2 (Streams) once idempotent consumer handling absorbs its 0.02% rebalance duplicates.

## Open questions

- Does PostgreSQL autovacuum keep table bloat under 20% during a 4-hour email-provider outage (14M queued rows)? Owner: Platform Lead, due 2026-10-21.
- Does the Checkout Team require multi-consumer fan-out before Q2? Needed before architecture sign-off on 2026-10-23.

<toggle heading="h3">Staging benchmark setup and per-run results

- Workload: 1,000 orders/s steady load for 5 minutes per run (3 independent runs), 12 worker processes, 100 ms delivery timeout.
- Scope: Staging only, at 1,000 orders/s; sustained outage recovery is pending the 4-hour bloat test above.

| Queue backend | Run 1 p99 | Run 2 p99 | Run 3 p99 | Mean p99 |
| --- | --- | --- | --- | --- |
| PostgreSQL 16 (SKIP LOCKED) | 39 ms | 42 ms | 45 ms | 42 ms |
| Redis 7.2 (Streams) | 8 ms | 9 ms | 11 ms | 9 ms |
| RabbitMQ 3.13 | 14 ms | 16 ms | 19 ms | 16 ms |
</toggle>

<toggle heading="h3">Operational notes on non-selected options

- Redis 7.2 (Streams): lowest dispatch latency, but consumer-group rebalancing introduced 0.02% duplicate deliveries and requires a new managed HA cluster plus failover runbooks.
- RabbitMQ 3.13: strongest native routing for multi-consumer fan-out, but adds 3-node cluster operations and $620/month before any second consumer exists.
</toggle>
