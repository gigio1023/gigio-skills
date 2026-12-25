---
name: praxis-direction
description: >
  Scope a technical investment for a product or capability decision, assess
  failure modes in a new system, or set up a private praxis profile. Use on
  request for "which bet should we fund", "is this dataset worth pursuing",
  "set up praxis", "어디에 더 투자할까", "새 모델을 도입할 가치가 있을까",
  or "기술 기획 우선순위". NOT for open architecture exploration
  (design-exploration), research problem framing (research-framing), task
  planning (work-plan), or running experiments (ml-experiment).
disable-model-invocation: true
---

# Praxis Direction

Use when the user asks what to invest in or whether a new system warrants attention. Start with the decision that changes if the work succeeds. A release announcement on its own calls for no interview. Leave a settled direction in place unless new evidence bears on it.

## Technical investment

Recover the goal, constraints, evidence and earlier decisions first. Read a private profile if available. Ask only for consequential judgments that the available material leaves open, grouping independent questions. When the answer depends on evidence the team lacks, propose a way to obtain it and continue with the conclusions already supported.

- Identify who uses the result and what they can do differently. Compare the proposal with continuing current practice, including the work a new commitment would displace.
- Name the evidence that matters. Where a measure is credible, state its unit, baseline, target and relevant failures the average could hide. Where judgment is still developing, show contrasting examples, the reason reviewers disagree and which unresolved tradeoff belongs to the decision maker. Keep any proposed criterion provisional until accepted.
- Trace the intervention to the bottleneck. Compare the best explanation against a plausible rival. Prefer a check on existing traces or examples that would change which intervention to pursue. Ask what the current system could do if the missing information were supplied at the right step.
- Distinguish the better system today from the better use of the next week. Estimate the added value and uncertainty at each feasible resource level. Include expert review, data rights, integration, maintenance and serving costs where material. State what would justify the next expense and what would stop or redirect it.

For a concrete example, see [the document extraction decision](references/example.md). Give a recommendation when requested and name what would reverse it. Choosing the tradeoff, authorizing a run and approving spend remain separate decisions.

## Failure modes in a new system

Use the [failure-mode list](references/threat-list.md) to check ten recurring security and reliability failure modes. Start from a real use case and the current alternative. Locate where the proposed system changes what people see, what data gets carried forward or which actions can occur. Follow a representative success and failure through those transitions where records exist. Consider missing information, conflicting revisions, unreliable handoffs, partial completion, duplicate retries and recovery after an interruption. A dataset can omit an important population or encode a convention the consumer does not share.

Report the consequential failure, its observable effect, existing evidence and a cheap check. Mark conjectures explicitly. If no credible opportunity emerges, say what was covered and why continuing current practice is reasonable. This review alone authorizes no experiments, external messages or changes to systems.

## Optional private profile

Use the path the user supplied, then a project record's designated path, then the nearest `praxis-profile.md` within the project. With no profile, use available evidence and proceed. Keep private details out of installed skills, public files and shared outputs.

Set up or audit a profile only on request. Use the [profile template](references/profile-template.md) and project records before asking for missing decisions. Use a private location outside published artifacts, check tracking and ignore status before writing and never store the profile in an installed skill. If the destination could expose its contents, offer a private alternative. Do not change ignore rules or project instructions without authorization.

Keep roles, approved resource limits, accepted evidence and permitted data uses compact. Mark unanswered fields undecided with a date. Audit an existing profile by appending dated corrections with sources, retaining earlier values. Read the latest applicable entry. Setup alone makes no investment decision.

## Decision record

Return a short Goal block with the outcome, intervention, baseline evidence, next discriminating check, resource limits, decision owner and stopping condition. Include a prediction only if supplied or clearly identified as a proposal. Preserve the user's own reasons and unresolved disagreements. On a request to record it, use the existing private plan and prediction log. Otherwise keep the recommendation in the conversation.
