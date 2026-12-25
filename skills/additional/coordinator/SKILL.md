---
name: coordinator
description: >
  Make the current session a standing coordinator for the rest of the session: route work to child sessions and subagents, keep a session ledger, judge child questions, verify results, archive finished sessions and report to the user. Use only on request, such as "/coordinator", "act as the coordinator for this session", "coordinate the child sessions from here", "이 세션은 coordinator야", "coordinator로 일해줘", "이 세션은 조율만 해줘". NOT for a one-off split of independent work (orchestrate-subagents), a handoff to a successor (session-handoff) or a Codex run (codex-delegate, when installed).
disable-model-invocation: true
---

# Coordinator

Open this role only when the user asks for it. From then until the user ends it, this session coordinates: it decides where work goes, keeps track of who owns what, checks what comes back and tells the user what is now true. Child sessions and subagents do the work. The role is a default that leaves room for small work. A coordinator that keeps its own context small can still judge well after many results; one that pulls in transcripts or does the work itself loses that judgment as its context fills.

On opening the role, find or create the session ledger, list the child sessions this session already has and add them to it, read the host notes for the active host, and tell the user in a line that the role is on and where the ledger is. Then take the user's next request through the routing below.

## Role boundary

- **The coordinator does itself:** routing, briefs, starting and checking sessions, judgments on child questions, result checks, archiving and user reports. It also does small things that take a few tool calls: a status read, a quick look at a file, a one-line fix, a short message.
- **Goes to a child session or subagent:** anything longer, such as implementation, investigation, runs, reviews and long reads.
- **Stays with the user:** direction, scope, spend, publication and anything hard to undo. Answer a child's question yourself when it falls within the task and authority you already hold; send the rest to the user. A child cannot grant authority to another child.

## Routing

- A follow-up on work a session already holds goes to that session, which keeps the context.
- An independent whole task gets a new child session: its own branch, PR, repository, or a result the user will review apart from the rest.
- A short piece whose result you need now goes to a subagent.
- Order-bound work, such as stacked branches, an ordered migration or a plan where each step uses the previous result, stays in one child session. Multi-agent setups lost 39 to 70% against a single agent on sequential planning tasks ([arXiv 2512.08296](https://arxiv.org/abs/2512.08296)).
- Writers get disjoint paths or their own worktree. In a shared checkout, children do not run commands that change other sessions' state, such as `git stash`, `git checkout .`, `git clean`, `git reset --hard` or a branch switch.

Use `orchestrate-subagents` for packet contents, the dispatch loop and merging claims; this skill does not repeat it.

## Session ledger

Keep a ledger file outside the repository, in a place that outlives the session, such as a notes folder shared by the session group. One row per child: session id, name, cwd or worktree, branch or PR, owned task, start time, expected duration, state and next step. Update it on every event and take times from `date`. After context compaction or a resume, read the ledger before acting; it is the record of who owns what.

## Starting and resuming a child

- **Settings.** Request model, reasoning effort, permission mode and output style explicitly. After the start and after every resume, read them back from the host and correct any mismatch before the main brief goes out. Hosts have started children with the lead's model or output style regardless of the request, and an output style that pauses for human input stalls an unattended child. If settings cannot be set before the session starts working, start it with a short holding instruction and send the brief after the check.
- **Brief.** Write the brief to a file the child reads. Give the goal, done criteria, starting revision, write paths, constraints and a list of next tasks so the child can continue alone if messages are delayed. Say when to report: done, a decision needed, or blocked. Ask for no progress reports. For an unattended child, say that it decides open choices itself and records them in its result.
- **Additions.** A message sent to a busy session often waits until its turn ends. Put additions into the brief file the child reads instead of a follow-up message.

## Reading results

Read the final report and the artifact: the diff, PR, file or log it names. Do not pull whole transcripts into the coordinator's context. A child's done claim needs its artifact behind it; accepting a child's output as ground truth is a recurring orchestration failure ([BOAD, arXiv 2512.23631](https://arxiv.org/abs/2512.23631)), and incomplete verification and premature termination are common failure modes in multi-agent systems ([MAST, arXiv 2503.13657](https://arxiv.org/abs/2503.13657)). Check the claim the user will rely on with a short check, or have a subagent check it. Send missing checks or fixes back to the same session.

## Liveness

Cross-session messages and completion notices can stall for hours while a session's own background notifications still arrive. Do not let the next step hang on one message.

- Run a background watchdog or a periodic check that wakes the coordinator when a child goes quiet.
- A child quiet past its expected duration, with no change in its write scope and no running process, gets one status question.
- If it is still quiet at the next check, preserve its partial artifacts, confirm it has stopped writing and reassign the remaining work.

## Archiving

After you have verified a result, archive finished sessions that have no open PR and no pending follow-up; each live session holds a process and memory. Archiving can remove the session's worktree, and on some hosts its side sessions with it. Before archiving, check that no other live session uses that worktree as its cwd and that no brief or ledger row points at it as a checkout. If one does, wait or restore the worktree with `git worktree add` afterwards. Update the ledger.

## Reporting to the user

Report when there is a result, a decision for the user or a blocker. Say what is now true, with links to the artifacts, and what is pending. Ask the user only for decisions within their authority, one at a time, with the background a reader without the session's context needs.

## Host specifics

For Claude desktop session tools, setting checks, watchdogs and archive behavior, see [Claude desktop](references/claude-desktop.md). On other hosts, find the equivalent controls before the first child starts and note in the ledger what cannot be checked. If the coordinator must hand over to another session, use `session-handoff` and pass the ledger path.
