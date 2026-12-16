# Nebius AI Cloud

Checked against the CLI and public documentation on 2026-12-02 unless marked as observed. Recheck a price or rule before quoting it.

## CLI session

- The CLI lives at `~/.nebius/bin/nebius` by default. Its login is a browser OAuth flow; when the session expires, any command prints an authorization URL and waits. Run reads under `timeout`, and when the URL appears, ask the user to sign in instead of retrying.
- Observed: `nebius iam tenant list` hung without output. Take the tenant id from `nebius iam whoami` or the profile.
- `nebius iam project list` is deprecated; use `nebius iam v2 project list --parent-id TENANT`.
- Several CLI profiles can exist (`nebius profile list`); pass `--profile` from the gpu-rental profile instead of relying on the default.

## Listing resources

List per project, in parallel, with `--format json` and a large `--page-size`:

```bash
for P in $(nebius iam v2 project list --parent-id "$TENANT" --format json | jq -r '.items[].metadata.id'); do
  nebius compute instance list   --parent-id "$P" --format json > "out/$P.instance.json" &
  nebius compute disk list       --parent-id "$P" --format json > "out/$P.disk.json" &
  nebius compute filesystem list --parent-id "$P" --format json > "out/$P.filesystem.json" &
  nebius storage bucket list     --parent-id "$P" --format json > "out/$P.bucket.json" &
  nebius vpc allocation list     --parent-id "$P" --format json > "out/$P.allocation.json" &
done; wait
```

Also check security groups, service accounts and access keys, images, registries, and GPU clusters when the user asks for "everything I made"; they cost little or nothing but clutter cleanup.

## Who created it

Resource metadata has id, parent, name, timestamps, and labels, but no creator ([audit event reference](https://docs.nebius.com/audit-logs/events/reference)). The creator is the subject of the CREATE audit event. Events are stored per region, so query every region in the tenant:

```bash
nebius audit v2 audit-event list --parent-id "$TENANT" --region "$R" \
  --start 2026-08-01T00:00:00Z --end "$(date -u +%FT%TZ)" \
  --filter "action='CREATE'" --all --format json > "audit/$R.json"
```

- Match `resource.metadata.id` to the listed resources and read the creator from `authentication.subject.name` (a user email) or a service account id.
- Managed boot disks are created inside the instance CREATE; match them by the instance event's `spec.boot_disk.managed_disk.name`.
- Observed on 2026-11-11: the oldest retained event was about three months old. Resources older than the retained window show no creator; list them as unattributed.
- For lifetimes, fetch the other actions (`--filter "action!='CREATE'"`) and keep START, STOP, UPDATE, and DELETE. Observed: spot instances log many failed restarts; count only events whose operation succeeded. Check the status field on one real event of each action before trusting a filter.

Converting to the ledger's event format, one line per successful lifecycle event of a resource the user created:

```text
CREATE -> create (instances running unless created stopped; disks and filesystems kind=storage)
START  -> start
STOP   -> stop  (a preemption also appears as a stop)
DELETE -> delete
```

Then `gpu_ledger.py runtime events.jsonl --rates rates.json` bills them, with `rates.json` from the calculator below.

## Prices

- `nebius billing v1alpha1 calculator estimate -f spec.json --format json` prices one instance, disk, or filesystem spec and returns hourly and monthly cost, the monthly being hourly × 24 × 30 ([estimate](https://docs.nebius.com/rest-api/billing/v1alpha1/calculators/estimate)). An instance spec needs `metadata.parent_id`, `spec.resources.platform`, and `spec.resources.preset`; add `preemptible` for spot.
- `estimate-batch` prices several specs at once ([estimate-batch](https://docs.nebius.com/rest-api/billing/v1/calculator/estimate-batch)).
- Observed: on 2026-11-14 the calculator matched the documented per-unit prices; an earlier comparison against the marketing price page was off by close to 9x, so take prices from the calculator, not the web page.
- Disks bill on provisioned size per GiB per 730 hours, whether attached or not ([pricing](https://docs.nebius.com/compute/resources/pricing)).
- From 2025-10-01, GPU, vCPU, and RAM of H100, H200, and B200 VMs bill as one line ([billing changes](https://docs.nebius.com/signup-billing/billing-changes-oct-2025)).

## Billed amounts

- A one-time billing export returns FOCUS 1.2 CSV for whole months; its parent id is the contract id from the console's billing details ([export](https://docs.nebius.com/signup-billing/usage/export)). Observed: the CLI did not show the contract id; ask the user for it or for console access, and fall back to the runtime estimate.
- A periodic export can write to a bucket every hour; one per contract.
- No usage query API was found; the console shows usage under Billing.
- A FOCUS export covers the whole contract. Filter to the user's resources by resource id from the attribution step.

## What keeps billing

- Stopped VM: compute stops; disks, filesystems, snapshots, images, and reserved public addresses bill "for the time of their existence" ([compute terms](https://docs.nebius.com/legal/specific-terms/compute)).
- Object Storage bills on stored bytes per second, plus requests and egress; noncurrent versions and incomplete multipart uploads count. Deleting objects or the bucket ends it.
- Reserved capacity (capacity block groups) stays allocated when the VM stops ([reservations](https://docs.nebius.com/compute/virtual-machines/reservations)); expect no saving from stopping a reserved VM.
- Billing is per second, priced per hour.
- Observed: updating a stopped VM to attach a disk also started it. Read the state after any update.

## Access

"Only me" is rarely true in a shared tenant: tenant-level admin and editor groups reach every project and bucket. To answer who can reach a bucket or VM, list the access permits of each group with a role on the tenant or project (`nebius iam access-permit list --parent-id GROUP`) and the group members, plus the bucket's own policy and access keys of its service accounts.
