# Claude desktop

Tool names below are from the Claude desktop app's Code tab as observed in December 2026. Tool sets change between app versions, so confirm a tool exists before relying on it, and load deferred tools with the host's tool search first.

## Starting a child

- `start_session` starts a child. `initiation` says whose task it is, `context` chooses `fresh` or `fork`, and `use_worktree` chooses a new worktree or this session's folder. Give a writer its own worktree unless it shares a folder on purpose with disjoint paths.
- The app refuses a start on a turn that another session's message began. Propose the session instead, or start it on the user's own turn.
- Children report back through a note when they end a turn. The note quotes the child's wrap-up and final message, which makes the final message the report: ask for it in the brief.

## Checking settings

- Read `model`, `effort`, `permissionMode` and `outputStyle` with `get_session` after every start and every resume.
- Correct them with `set_session_model`, `set_session_effort`, `set_session_permission_mode` and `set_session_output_style`, then read them back again.
- Children have started on the lead's model even when `start_session` named another, and have inherited the lead's output style while model, effort and permission arguments were applied. A learning-style output that asks the human to write code stops an unattended child; set the style to the default and say in the brief that no human input will come.
- When settings must be corrected before work starts, start the child with an instruction to wait, check and correct, and only then send the brief.

## Messages

- `SendMessage` with the child's `local_…` id sends a message. A message to a session mid-turn is queued until that turn ends, so additions go into the brief file.
- Messages between sessions have stalled for hours while each session's own background-task notifications kept arriving. A `delivered` result does not show that the other session has read it.

## Watchdog

A background shell command that exits re-invokes the session that started it. Use that as the watchdog: run it with `run_in_background` and let its exit wake the coordinator. This one exits when nothing outside `.git` under the child's worktree has changed for 15 minutes, checking every two minutes:

```bash
DIR=/path/to/child/worktree
while find "$DIR" -mmin -15 -not -path '*/.git/*' -type f -print -quit | grep -q .; do sleep 120; done
```

On wake, check the child's state with `get_session` and its running processes before asking it for status. A child that writes outside its worktree, such as to a remote host, needs a watchdog on that output instead.

## Sessions and archiving

- `list_sessions` with `{"linked": true}` lists this session family with state, cwd and branch. Use it, not a search across all sessions, to find children.
- `archive_session` removes the session's worktree and archives its finished side sessions with it. A child started with `use_worktree: false` runs in its parent's or sibling's worktree, so archiving that owner can delete a live child's working folder. Before archiving, compare `cwd` across live sessions in the list and search the briefs and the ledger for the worktree path.
- If a shared worktree was removed, `git worktree add <path> <branch>` restores it from the branch; uncommitted files in it are lost, so have children commit before an archive.
