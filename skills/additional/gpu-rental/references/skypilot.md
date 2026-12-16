# SkyPilot

Checked against the SkyPilot CLI documentation on 2026-12-02. The `skypilot` skill owns launching, jobs, and serving; this page covers what the ledger reads.

- **API server login.** With a remote API server, `sky api info` shows the server and the user. Observed status `NEEDS_AUTH` means the CLI session expired; ask the user to run `sky api login` rather than looping on other commands.
- **Whose clusters.** `sky status -u -o json` lists every user's clusters with an owner; filter to the profile's `skypilot.user`. Without `-u`, only the caller's clusters appear. Add `-r` to refresh from the cloud when a cluster may have been stopped or deleted outside SkyPilot ([CLI](https://docs.skypilot.ai/en/latest/reference/cli.html)).
- **Managed jobs.** `sky jobs queue -o json` shows managed jobs; their controller is itself a cluster that bills.
- **Cost report.** `sky cost-report` is experimental: it estimates from the local cache of cluster status at list price and can be wrong for autostop, spot, and clusters changed from the cloud console. Use it to find clusters and durations, and take spend from the underlying provider's billing when that is readable. Kubernetes clusters show 0 unless pricing is configured.
- **Stop versus down.** `sky stop` ends instance billing but keeps disks billing; spot clusters cannot be stopped. `sky down` deletes the resources. Autostop (`-i MINUTES`, `--down`) is the way to make a cluster end itself ([autostop](https://docs.skypilot.ai/en/latest/reference/auto-stop.html)).
- **On-prem nodes.** An on-prem pool registered in SkyPilot reports the GPU type it was configured with. Observed: a host with two GPU models was counted as four of one model; trust `nvidia-smi` on the host over the SkyPilot count.
