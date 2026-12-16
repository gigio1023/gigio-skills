---
name: orchestrate-subagents
description: >
  Delegate independent work to subagents or separate sessions and integrate verified results. Use for "split this across agents", "keep planning and delegate execution", "write a bounded worker prompt", "병렬로 조사해줘", "계획과 판단만 하고 실작업은 하위 세션에 맡겨줘". NOT for transferring the conversation to a successor (session-handoff), keeping a standing coordinator role for the whole session (coordinator, when installed) or specifically launching an external Codex mission (codex-delegate, when installed).
---

# Orchestrate Subagents

Delegate when workers can own independent results or the user asks for that split. Each worker spends context and loses some detail in the handoff. Keep a short sequential task with the lead unless instructed otherwise.

Follow explicit choices about delegation, scope, workers, models, effort and budget within host limits. Otherwise use the host defaults and the smallest team that can advance independent work. A request for a prompt alone authorizes no dispatch. The lead keeps framing, conflict resolution, final judgment and user communication. A worker cannot grant consent to spend, publish, delete or widen the task.

## Choosing the Unit

- **Subagent** for a result needed this turn. Use a fresh context for independent judgment. Fork with history when the context is material and sharing it is allowed.
- **Separate session** for a whole task the user can steer or review independently. Confirm where to find its status and result. Resume the session that already has the relevant context for follow-ups.
- **Agent team** for peers that must communicate during execution. A script often handles many uniform items more reliably.

Check the active host for context inheritance, concurrency, nesting, available models, wait behavior and remote destinations. State requested settings before dispatch. Follow applicable user preferences, including provider limits, without translating effort labels across providers or changing saved configuration. Surface an unavailable required setting before substituting another.

Verify the checkout and starting revision each writer actually received, especially for unpushed or stacked changes. Assign disjoint paths in shared checkouts or use separate worktrees. Keep unrelated edits intact.

## Packets

Give each worker an objective, permitted sources, write scope, required output, verification and a way to observe progress. Include any limits on time, cost and nested delegation. For longer work, agree on an expected duration. Point to the current artifact and required instructions when available. Name a result location and ask for evidence or a concrete blocker.

## Bounded execution prompts

Only when specifically requested, turn a settled step into a prompt for an executor that needs explicit limits. Specify the starting revision, files or input, available tools, allowed operations in order, expected observations, retry limit and evidence to return. Distinguish inspecting from running a check and from editing. Require a stop on conflicting inputs, unexpected effects, exhausted retries or a decision outside the brief. Keep open design choices with the lead. Return the draft and any missing prerequisites without dispatching an incomplete prompt.

## Whole tasks in separate sessions

When the lead retains planning and judgment, give each child a complete result to own through verification. Use [whole tasks](references/whole-tasks.md) for start and resume checks, changes to model or permissions, and the report needed before acceptance. When the user asks this session to stay a coordinator for the rest of the session, use `coordinator` when installed.

## Dispatch Loop

Plan the run as a dependency map, not as waves. Each packet names what it needs before it can start: another packet's artifact, a lead decision, or nothing. A packet whose inputs exist is ready, so it never waits for an unrelated worker that happened to start beside it.

Keep a light ledger of live workers: packet, unit, write scope, start time, expected duration, progress artifact, and the packets waiting on it. Writing the expected duration down is what makes a stall visible.

On each event (a worker finishes, a check fires, the user writes): integrate results that unblock other packets, dispatch packets that became ready, check live workers for stalls, and advance a lead slice that overlaps no worker's write scope.

**Packet size.** The run ends when its slowest packet ends. Split one much longer than the rest by source, file, module, branch, or claim group.

**Sequential chains.** For stacked branches, ordered migrations, or a rebase series, keep only the chain's order serial and give it to one integrator. Pull every node that does not depend on that order into its own packet.

**Verification packets.** Size review by independently checkable units, such as one reviewer per branch or module, so the final phase does not turn serial.

**Liveness.** Many harnesses report a background worker only when it stops, so a stalled worker and a working one look the same.

- Check the progress artifact at about a third of the expected duration and again when it ends. A long fallback timer can hide a stall for an hour.
- Judge progress by changes in the worker's write scope and by its running processes. Transcript timestamps can lag behind an active worker.
- For a suspected stall, ask for the result or blocker. If the next check confirms a stall, preserve partial artifacts and transfer the remaining work when safe.
- If a worker is still progressing past its estimate, split off untouched work only after the worker acknowledges the narrower scope.

Before replacing a worker, confirm it has stopped writing. A slow or silent session may still be waiting on a tool. If its status is unclear, keep new work disjoint. Recheck actual scope after a user correction.

## Results

- Merge claims, not summaries: keep each claim with its source, whether it is direct evidence or inference, and its confidence. When workers disagree, check first whether they answered the same question, then prefer primary sources and executable evidence.
- A worker saying it is done is not proof. Check its artifact, diff, branch, cited source, or test before reporting progress.
- A result that announces its next step is unfinished. Resume the worker with the open items.
- After the user corrects the task, inspect active workers before redispatching. A sent correction does not prove the worker received it.
- Launch a follow-up wave only when a gap or conflict would change the answer.
- Release finished workers when supported. Preserve sessions, transcripts and artifacts. Ending a worker grants no authority to delete files, branches or worktrees.
