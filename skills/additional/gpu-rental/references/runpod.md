# Runpod

Checked against the Runpod MCP tools and public documentation on 2026-12-02. The Runpod plugin skills own Runpod operations; use `runpod-cost-audit` for a whole-account spend audit, `runpod-pod-doctor` for a stop or terminate, and `runpod-pod-deploy` for a create. This page covers what the ledger needs on top of them.

## Reads

| Need | MCP tool | Note |
| --- | --- | --- |
| Account and mode | `get-account`, `get-balance` | Balance and PREPAID or POSTPAID |
| Live pods and rates | `list-pods` | `cost` is the pod's $/h rate; sum it only over `status` RUNNING |
| Spend by type | `list-billing` | Bucketed totals: pod GPU, pod disk, storage, serverless, clusters |
| Spend by pod | `list-pod-billing` | Per pod per bucket; `podId` narrows to one |
| Volumes | `list-network-volumes`, `list-network-volume-billing` | Bill whether or not a pod runs |
| Who did what | `list-audit-logs` | Actor is the account or organization member that acted |

Observed on 2026-12-02:

- `cost` on an EXITED pod still shows the rate it would resume at, not 0. Summing `cost` over every pod overstates burn; filter on `status` first.
- `list-pods` returns each pod's full environment whatever the limit, including inline scripts and sometimes keys. Never paste env into the ledger or a report. If env holds an API key, say so and suggest rotating it when the pod is deleted, without printing it.
- `list-pod-billing` and `list-network-volume-billing` reject `startTime` without `endTime`. Per-pod rows come sorted by pod id and paginate, so a full-account read takes several pages; join them to `list-pods` by id.
- The REST and MCP reads expose no GPU utilization for a pod. "Idle" on Runpod is unverified until someone checks `nvidia-smi` inside the pod or the job that owns it.

Observed: the Runpod MCP server's OAuth flow fails in the desktop app; it works with an API key in an `Authorization: Bearer` header.

## Shared team accounts

When a team uses one Runpod login, every pod and audit entry carries that account, and team SSH keys are injected into every pod. Neither identifies who started a pod. Attribute a pod to the user through the event log, or by matching a distinctive string in the pod's command, env, or image (a run label, a script checksum, a results path) to the user's own work records, such as a run directory's progress log or the script that created the pod. Read those strings in place and quote only the matching label, never the env itself. Observed: an H100 pod meant to be deleted after a two-hour run stayed up for 42 days after its run stopped midway, and only this match tied it to the run that created it; list everything else as unattributed with its rate and spend, and leave stop decisions to whoever owns it.

On a prepaid shared account, compute the hours left: balance ÷ the summed hourly rate of running pods. At zero balance Runpod stops pods that have a network volume and terminates the others ([billing](https://docs.runpod.io/accounts-billing/billing.md)), which can destroy a teammate's container disk.

## What bills when

- Pods bill per second while running ([pricing](https://docs.runpod.io/pods/pricing.md)).
- Container disk is not charged while stopped; volume disk costs twice as much stopped as running (0.20 versus 0.10 USD per GB-month at the time of checking). A pod stopped for weeks with a large volume disk is cheaper terminated if its data is copied out first.
- Network volumes bill hourly whether or not any pod uses them.
- An account-wide spend limit (default 80 USD per hour) caps how fast spend can grow; it is not a budget.

## Spend for one session or job

Take the pod ids from the event log, then `list-pod-billing` per pod over the window. Report the billing read rather than rate × hours, and note any difference: billing includes disk, and a pod's rate can change across restarts.
