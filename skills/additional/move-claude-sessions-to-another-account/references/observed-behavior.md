# Observed Claude Code Behavior

Observed with Claude Code 2.1.358 on Linux. These are observations, not a documented contract. Test one session before relying on them with another version.

## Conversation IDs

- A background session keeps its first conversation ID in `sessionId` of `jobs/<ID>/state.json` after it has been moved or resumed. The current conversation is `resumeSessionId`. Resuming the first one brings back an old state of the conversation. The script compares the last records of both and takes the later one.
- The short ID may or may not change with a move. Session names keep working as message addresses. Old IDs and `uds:` socket addresses do not.

## The approval screen

- "This session belongs to another account" offers exit, a change of login, or a copy to the new account. tmux conversations always showed it. Background sessions showed it in some moves and not in others, and the condition is unknown, which is why the procedure starts with one trial.
- A background session at this screen has the status `waiting` with `dialog open`. It does not look finished or failed.
- Approval copies the conversation under a new ID and drops the session's name and Remote Control.

## Titles in the Claude app

- The app shows the name given when the connection is created: `--remote-control "<name>"`. Without a name the title is made from the first prompt, so every moved session would carry a title made from the notice.
- `/rename` changes the name on the host only. Text after `/remote-control` is sent to the conversation as a prompt.
- Reopening a tmux conversation without disconnecting first brings the old title back. The script opens the `/remote-control` panel and picks "Disconnect this session".

## What ends with the old process

- Subagents, background commands, `ScheduleWakeup`, `CronCreate` and `Monitor`. The notice asks each session to check before it starts them again.
- For tmux conversations only the `claude` process is killed. Programs that were detached with `setsid` go on, so a resumed session could start the same job twice.

## Shell details

- The tmux server has its own environment. Pass `CLAUDE_CONFIG_DIR` on the command itself with `env`, otherwise `claude attach` looks in the wrong account and the window closes.
- Use `~/.claude` without `CLAUDE_CONFIG_DIR`. Its `.claude.json` is in the home folder, while every other configuration folder holds its own.
- Give `claude` `</dev/null` and `ssh` `-n` inside loops, or they read the loop's input.
- `claude --bg` refuses a folder that the account does not trust yet.
- `claude attach` in a temporary tmux window is a way to type into a background session. Closing the window ends only the attached client. Text sent while the session works is queued and read at its next tool call.
