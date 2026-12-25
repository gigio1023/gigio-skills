# Owned Hosts and Placement

## Survey

`uv run --no-project python -I scripts/gpu_ledger.py hosts` (fallback: `python3 -I`) connects to every profile host with `BatchMode=yes` and runs `nvidia-smi` for GPUs and compute processes plus `who` for logged-in users. It prints GPU kind and count, how many are busy (more than 1 GiB used or more than 5% utilization), memory, process count, users, and any mismatch with the profile's expected count.

- Unified-memory parts such as GB10 report memory as `[N/A]`; the survey falls back to the process count. Check `free -g` on the host when memory matters.
- A busy flag is a snapshot. For a team table, write availability (usable, held by a service, unavailable) and the date, not a VRAM figure.
- `Permission denied (publickey,password)` means the user's key is not on that account; report it as "no access", not as down.
- Observed: some hosts are themselves containers without a Docker daemon or mount namespaces; a job that needs Docker cannot run there regardless of free GPUs.
- Observed: a host that powers off under sustained GPU load should be marked in the profile and kept out of evaluation placement.

## Placement

1. Keep long, heavy, or disk-filling work off the laptop: send it to a profile host whose role fits, and keep the laptop for editing and short checks.
2. Prefer owned and reserved capacity that is idle over new rentals; it is already paid for.
3. Check who else is logged in and what processes hold GPUs before taking a whole host; on a shared host, take the GPUs the job needs and leave the rest.
4. Rent only when owned capacity lacks the GPU type, memory, or count the job needs, or is busy past the deadline. Then follow "Before renting" in `SKILL.md`.
5. Put data next to the GPUs: a 700 GB checkpoint copied across a WAN can take longer than the job.

## Team table

A table for teammates lists each host by a neutral name, GPU kind and count, availability, who manages it, and how to request access. Credentials never go in the page; if an existing page holds passwords or keys, remove them and tell the user that the values remain in page history and must be rotated by their owners.
