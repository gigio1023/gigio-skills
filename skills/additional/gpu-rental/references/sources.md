# Sources and Scope

Written 2026-12-02. Provider facts were checked against the linked documentation that day; recheck before quoting a price, retention period, or billing rule.

## Public sources

- Nebius AI Cloud documentation: compute pricing, VM lifecycle, compute terms, reservations and capacity block groups, audit events and their reference, billing export and FOCUS conformance, billing calculator, and the October 2025 billing change. Used for what bills when, attribution through audit events, and price lookup. Links are beside each claim in [Nebius](nebius.md).
- Nebius Token Factory documentation: billing pages, cached tokens, list models, and rate limits. Used for the usage estimate and limits in [Token Factory](token-factory.md).
- Runpod documentation: billing, pod pricing, and the v2 billing API (aggregated, per pod, per serverless endpoint, balance). Used in [Runpod](runpod.md).
- SkyPilot documentation: CLI reference, autostop, and API server. Used in [SkyPilot](skypilot.md).
- FinOps Foundation framework: phases (Inform, Optimize, Operate) and the allocation, anomaly management, and unit economics capabilities (https://www.finops.org/framework/phases/). The ledger is the Inform step for one person: allocation by attributed owner, a burn figure that makes an anomaly visible, and cost per completed job.
- FOCUS, the FinOps Open Cost and Usage Specification (https://focus.finops.org/focus-specification/). Nebius exports FOCUS 1.2; a ledger that reads exports should key on resource id and charge period from that schema.
- AWS Well-Architected cost pillar, COST04-BP01 "Track resources over their lifetime" (https://docs.aws.amazon.com/wellarchitected/latest/framework/cost_decomissioning_resources_track.html), and Google Cloud idle-resource recommendations (https://docs.cloud.google.com/compute/docs/viewing-and-applying-idle-resources-recommendations). Basis for recording a planned end with every resource and for treating detached disks and unattached addresses as cleanup candidates.
- J.R. Storment and Mike Fuller, Cloud FinOps, 2nd ed., O'Reilly, 2023. Background for showback, allocation, and the practice of naming an owner for every resource.
- Y. Gao et al., "An Empirical Study on Low GPU Utilization of Deep Learning Jobs," ICSE 2024 (DOI 10.1145/3597503.3639232). Background that allocated GPUs often sit underused inside running jobs; it does not measure forgotten rentals.
- Z. Mao et al., "SkyServe: Serving AI Models across Regions and Clouds with Spot Instances," EuroSys 2025 (arXiv:2411.01438), and Z. Li et al., "SkyNomad: On Using Multi-Region Spot Instances to Minimize AI Batch Job Cost," arXiv:2601.06520, 2026. Background for spot versus on-demand economics; placement on spot belongs to `spot-gpu-evaluation`.

No peer-reviewed study of idle or orphaned rented GPUs was found; the rules about forgotten resources come from local practice below.

## Local material

The procedures, gotchas, and examples come from the maintainer's own requests and corrections over four weeks of GPU work: inventories of their own cloud resources, spend-to-date and daily-burn questions, per-session rental spend, bucket access checks, team GPU tables, choosing owned hosts over the laptop, and Token Factory spend estimates. Every account id, host, address, and price that identified that work is kept in the user's local profile, not here.

`scripts/gpu_ledger.py` was run on fixed event, usage, and catalog files whose expected totals were computed by hand, and `hosts` on the maintainer's hosts. These runs establish that the script computes what it states; they do not establish that a provider still behaves as described.
