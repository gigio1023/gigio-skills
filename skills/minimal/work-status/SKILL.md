---
name: work-status
description: >
  Report where ongoing work stands against its goal: how far each track has come, where and why it is blocked, whether the direction still reaches the goal, and what comes next, read from live sources such as child sessions, background jobs, GPU runs and spend, PRs, issues, and commits. Use for "현황 알려줘", "현황 체크해줘", "어디까지 됐어", "어디서 막혀", "잘 돌고 있어?", "방향 맞아?", "몇 시에 끝나?", "what's the status", "where are we on this", "is this on track".
---

# Work Status

A status request asks whether the work will reach its goal. The answer measures each track against the goal's done criterion, names the stage where it stopped and the cause, judges the direction, and says what comes next. Everything in it is read now from live sources; a summary written earlier, including this session's own, is a claim to check.

The collection is read-only. Starting, stopping, or steering a run, sending a message, and posting anywhere are separate actions the user asks for after reading the report.

## Goal before state

Find the goal and its done criterion before collecting anything: the user's own words in this conversation, a goal or plan file, a README or project instruction, a tracker project, an external deadline such as a contest's submission rules. Quote the criterion in the user's terms ("a submittable pre-auth RCE", "eval finished on three runs per model"), with its deadline. When sources disagree or none states a criterion, write the goal you are measuring against as an assumption in the first line, so the user can correct it before reading further.

Split the work into tracks that end in their own result: one target, one experiment, one child session's task, one PR. For each track, define the stages between start and the done criterion in the goal's terms, such as found, reproduced, meets the submission rules, submitted. Progress is the last stage with evidence, never a share of steps or time spent.

## Collect from live sources

Check every source the work actually uses, and record each one with the time it was read. [Collecting sources](references/collect.md) lists commands and the questions each source answers; read it when a source is unfamiliar or a harness's tools changed.

- **Child sessions and subagents.** List them with their state, the model, effort, and permission mode they run on, and the time of their last event. Read the last message of each, then check what it claims against the artifact it names.
- **Background jobs and loops.** The process, its log tail, the last progress line and its time, the exit status. A loop with no log line for longer than its usual interval is stalled until shown otherwise.
- **Remote runs, GPUs, and spend.** What runs on each machine, utilization, and what has been billed or is billing now, by resource. A machine billing while idle or serving a track that can no longer reach the goal is a finding.
- **Repository and tracker.** Open PRs with checks and review state, commits since the last report, issues in the project and their state.
- **Plans and notes.** Goal files, run notes, and prior reports, read as the intended state, which the live sources confirm or contradict.

Model ID, provider, and effort come from the run's own record: the process arguments, the config the job loaded, the session metadata, the log header. A plan or a brief says what was meant to run. A child session that started on another model, or a job that fell back to another provider, is a finding.

## Judge each track

- **Stage and evidence.** The last stage reached, with the artifact or log line that shows it.
- **Blocked where and why.** The stage it cannot pass and the cause in the domain's standard terms: a missing primitive, a failing check, a rule the result does not meet, a quota or rate limit, a wait on the user. A cause the sources do not show is written as a hypothesis with what would confirm it.
- **Moving or stalled.** Time since the last real progress, and the expected finish when the run's own rate gives one.
- **Direction.** On track, at risk, or off track against the done criterion, with the reason in one line. A track that keeps producing output while it can no longer meet the criterion is off track, and the resources it holds are named with what they cost.

## Report

Lead with one or two sentences that stay true quoted alone: the goal, how far the work is from it, the time left to the deadline or the expected finish, and the decision the state calls for. Then:

1. A chart of every track's stage against the goal's stages, blocked stages marked. Use the host's inline chart tool when there is one, and a text chart otherwise; `gigio-figures`, when installed, sets the look.
2. A table with one row per track: stage, blocked at, cause, direction, next action. Cells hold a value or a short phrase; reasoning goes under the table.
3. Decisions the user needs to make, each with what it unblocks.
4. Next actions. Before proposing one, check the notes, logs, and earlier reports for attempts already made; propose a variant only with what differs from the failed attempt.
5. Sources checked with their read times, and sources not checked with the reason, below the rest or folded, so the next status request starts from what this one already read.

Keep the body to what changes the user's next action: a closed or paused track takes one line, and supporting detail goes below the table or folded.

The user's standing preferences, such as `~/.claude/rules/preferences.md`, already govern language, time zone, model naming in comparisons, chart rules, and how to ask for decisions; follow them rather than restating them in the report. A short follow-up such as "현황 다시" gets the changes since the previous report first, then the unchanged tracks in one line each.

## Gotchas

- **The child's summary as the state.** A child session's last message said the review was complete; the files it named were partly unread. Check the claim the outcome depends on against its artifact, as in `lead-delegate`'s judging step.
- **A log dump instead of a position.** Listing what ran since the last report answers "what happened". Restate each item as the stage it moved and what is left before the done criterion.
- **Live process, dead track.** A loop that still writes logs looks healthy while every attempt fails the same rule. Read the last several outcomes, not only whether the process is up.
- **Silent wait.** A session waiting on a rate limit, an approval card, or a user answer shows as idle. Read its last event and say what it waits on.
- **Hedged blockers.** "Not yet confirmed" without the check that would confirm it gives the user nothing to act on. Name the check, or run it if it is read-only and cheap.

Read [sources](references/sources.md) when maintaining this package.
