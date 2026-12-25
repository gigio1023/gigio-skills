---
name: gpu-rental
description: >
  Reconcile GPU rental costs, ownership, host availability and API spend, or plan resource changes. Use only on request, such as "how much have I spent on GPUs", "내 GPU 자원 정리해줘", "하루에 얼마 나가", "어디서 돌릴까". NOT for evaluation restart control (spot-gpu-evaluation).
disable-model-invocation: true
---

# GPU Rental

Account for compute the user pays for or shares: rented VMs and pods, the disks, volumes, buckets, and addresses that keep billing around them, owned GPU hosts, and per-token inference APIs. The work ends in one of these results:

- **Ledger.** Every resource the user created, with how ownership was established, its state, its rate now, and its spend to date; totals for spend to date, burn per hour and per day, and a monthly projection; the time of the reading in the user's timezone; and a basis for every figure, either a billing read or an estimate with its formula. A provider that could not be read is named with the reason, never silently dropped.
- **Cleanup proposal.** Idle or orphaned resources with ids, what each costs per day, what stopping versus deleting changes, and the exact action for each. Nothing is stopped, deleted, or resized until the user approves that resource.
- **Placement answer.** Which owned host or rental runs a job, from current GPU use, the host's role, and price, with the laptop kept out of long or heavy work.
- **Start and stop record.** One event per create, start, stop, preemption, and delete, with time, reason, and the price read at that moment.

## Scope and authority

- Operating an evaluation on spot capacity, with its restarter and holds, belongs to `spot-gpu-evaluation` when installed; this skill keeps the account-level view across providers.
- Use authorized reads within the requested scope. For a single account, prefer the provider’s own billing and inventory tools.
- Creating, starting, resizing, stopping, deleting, raising limits, and changing access spend money or lose data. Do them only on the user's approval of that resource and action; a status or cost question approves none of them. A stop the user asked for in general terms ("stop what I'm not using") still needs the list approved first.
- On a shared account, act only on resources attributed to the user by the methods below. For anything else, the complete answer is the audit: what was checked, the ids, the cost, and the action for the owner to take.
- Shared reports and team pages carry neutral host names, GPU kinds and counts, and availability; account ids, addresses, keys, and the user's SSH aliases stay out of them.

## Coverage

Use the accounts and hosts in scope for this question. A provider-specific request covers only that provider. For a full inventory, distinguish authorized, unavailable and out-of-scope sources before contacting services. Use existing read access only. Do not expand the profile or initiate login as part of a status check.

## Local profile

Account identifiers, host aliases, contract prices, and the event log path live in `${XDG_CONFIG_HOME:-~/.config}/gpu-rental/profile.toml` (mode 0600), never in this package. Start from [profile.example.toml](profile.example.toml). Create or extend a profile only when asked. If a profile is missing, report any coverage gap and use authorized provider reads where available. Never infer accounts from shell history. `uv run --no-project python -I scripts/gpu_ledger.py profile --check` (or system `python3 -I` if `uv` is unavailable) prints the profile and checks the tools, key files, and SSH aliases it names.

## Who owns a resource

"Mine" is a claim about the creator, and each provider supports it differently. State the basis in the ledger.

| Provider | Basis for "created by me" | Gap |
| --- | --- | --- |
| Nebius | Audit CREATE events whose subject is the profile's `subject`; resource metadata has no creator | Events are per region; older resources may predate the retained window |
| Runpod, personal account | Everything on the account | None |
| Runpod, shared team account | The event log; otherwise a unique string from the pod's command or env (a run label, script hash, results path) found in the user's own work records or creation scripts | The audit log names the account, not the person; a pod with only generic template settings stays unattributed |
| SkyPilot | The USER column of `sky status -u` | Clusters launched outside the API server are invisible to it |
| Token Factory | Local records of calls made with the user's key | Teammates on the same organization bill to the same balance |

When attribution is impossible, list the resource as "unattributed" with its cost, and ask the user rather than guessing from names, SSH keys, or images.

## Spend and burn

Prefer the strongest source available and label it:

1. **Billing read**: the provider's billing records for the resource or account (Runpod billing reads, a Nebius billing export).
2. **Estimate from runtime**: billed hours from create, start, stop, and delete events, times the price for that shape (the Nebius calculator, the price recorded at start). `scripts/gpu_ledger.py runtime` does this from an event file.
3. **List price times hours**: last resort, labeled as such.

Rules that keep the numbers honest:

- Compute bills while running. Disks, volumes, snapshots, reserved addresses, and buckets keep billing while the instance is stopped; count them from create to delete.
- Count only events that succeeded. Spot restarts produce many failed starts, and a start that never reached RUNNING did not bill.
- Spot prices move during a run. Record the price read at each start, and give spend as a range when only the lowest and highest readings are known.
- Reserved capacity bills whether or not the VM runs, so stopping it saves nothing; say so instead of proposing a stop.
- Give the monthly projection as burn × 730 hours, and also the 30-day figure when the provider quotes that way (the Nebius calculator's monthly cost is hourly × 24 × 30).
- On a prepaid account, put the hours left (balance ÷ burn) at the top of the ledger with the time it runs out; at zero balance a provider may stop or terminate everything on the account.
- Reconcile an estimate against a billing read when both exist, and report the difference instead of choosing the nicer number.

## Start and stop records

Every create, start, stop, preemption, and delete gets an event with time, reason, and the price read at start, written as it happens:

```bash
# Prefer uv; fall back to system python3 -I when uv is unavailable
uv run --no-project python -I scripts/gpu_ledger.py log start --provider runpod --resource POD_ID --name eval-h100 \
  --usd-per-hour 2.99 --reason "rerun failed shard" --by "session or person"
uv run --no-project python -I scripts/gpu_ledger.py log stop --provider runpod --resource POD_ID --reason "run finished"
uv run --no-project python -I scripts/gpu_ledger.py runtime        # spend to date and burn from the log
```

Match each resource by provider, account and resource ID. Reconcile SkyPilot with the underlying provider ID and count the VM once. If a match is uncertain, report the overlap separately.

The log is also the attribution record for shared accounts. With no log yet, build the ledger from the audit and billing reads alone, mark shared-account resources unattributed, and turn an unattributed resource that looks idle into a question for its team rather than a stop proposal. When a job hands a GPU to automation with a planned end, log the planned end in the reason and check it at the next ledger run: a pod built for a 75-minute check that is still running weeks later is the most expensive kind of idle.

Stop GPUs whenever they are not serving or running work, including while waiting for a decision or review. For spot nodes with a restarter, place the holds described in `spot-gpu-evaluation` (when installed) before stopping; otherwise the restarter starts the node again.

## Before renting

Before any create, read and tell the user: stock in the region and shape, the hourly price (and spot behavior if relevant), the storage that will keep billing after stop, who else can reach the resource (tenant admins, project roles, team SSH keys baked into a template), and how it ends (autostop, planned stop time, budget). Create only after the user's go on that shape and price, then log the create.

## Owned hosts and placement

`uv run --no-project python -I scripts/gpu_ledger.py hosts` (fallback: `python3 -I`) runs `nvidia-smi` on every profile host in parallel and prints GPU kind and count, how many are busy, memory, process count, and logged-in users. Read [owned hosts](references/owned-hosts.md) for placement rules, reading the result, and the gotchas of unified-memory and container hosts.

- Long, heavy, or disk-hungry work runs on a remote host, not the laptop. Pick by role in the profile, current use, and data locality.
- A team table states availability (usable, in use by a service, unavailable) instead of a momentary VRAM reading, which is stale within the hour.
- An unreachable host is reported as unreachable with the SSH error; retry a transient key-exchange failure once before calling it down.

## Inference API spend

Read [token factory](references/token-factory.md) for the Nebius Token Factory: there is no usage API, so spend is local token records priced with the catalog from `GET /v1/models`, which `scripts/gpu_ledger.py tokens` does. Cached-input tokens dominate agent workloads, so a model with a high cached-input price can cost more than one with higher input and output prices. Calls routed through another gateway, such as OpenRouter with a Nebius provider, bill to that gateway; keep them out of the Token Factory total.

## Provider references

| Read | When |
| --- | --- |
| [Nebius](references/nebius.md) | Listing resources, audit attribution, calculator prices, billing export, and CLI failure modes |
| [Runpod](references/runpod.md) | Pods, volumes, billing reads, shared accounts, and stop versus terminate costs |
| [SkyPilot](references/skypilot.md) | Clusters across users, cost report limits, stop versus down |
| [Token Factory](references/token-factory.md) | Usage estimates, prices, rate limits, model choice |
| [Owned hosts](references/owned-hosts.md) | Host survey and placement |
| [Sources](references/sources.md) | Maintaining this package |

Provider plugins own their own operations: for Runpod use the Runpod plugin skills (`runpod-cost-audit`, `runpod-pod-doctor`, `runpod-pod-deploy`) and for SkyPilot the `skypilot` skill when installed. This skill combines their reads into one ledger and adds attribution and the event log.

## Script

`scripts/gpu_ledger.py` needs Python 3.11 or newer and only the standard library. The runtime calculation is offline. `hosts` uses SSH, `tokens` can fetch a price catalog, and `log` appends to the profile’s event file.

| Subcommand | Does |
| --- | --- |
| `profile [--check]` | Print the profile; check tools, key files, SSH aliases |
| `log ACTION --provider --resource [--usd-per-hour --reason --by --time]` | Append one event |
| `events [FILES] [--since --provider]` | Print events in local time |
| `runtime [FILES] [--rates FILE --now TIME --json]` | Hours and cost per resource, spend to date, burn per hour, day, 30 days, 730 hours |
| `hosts [--only NAMES --json]` | GPU use on profile hosts over SSH |
| `tokens USAGE... --models FILE [--by-source]` | Price token records; USAGE `-` reads stdin |

For multiple accounts on the same provider, use distinct local aliases such as `cloud-a` and `cloud-b` in `--provider` on every event, or run separate ledgers. Keep account identifiers private. When IDs overlap, record rates on opening events instead of using a shared rates file. Imported events with conflicting `account` or `account_id` values for the same provider and resource require disambiguation before billing.

Event files are JSONL with `time` (ISO with offset), `resource`, `action` (create, start, stop, preempt, delete, hold, release), and optional `provider`, `name`, `kind` (compute or storage), `usd_per_hour`, `reason`, `by`, and `ok` (false for a failed operation). Provider audit events can be converted into this shape; [Nebius](references/nebius.md) shows the mapping.
