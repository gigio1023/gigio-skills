---
name: move-claude-sessions-to-another-account
description: >
  Move running Claude Code background sessions and tmux conversations on a Linux host to another account the user is signed in to, resume each one from its latest conversation with its name, model and Remote Control, and check that nothing was lost or started twice. Use only on request, such as "move my Claude sessions to the other account", "record the sessions before I switch accounts", "계정 바꿔서 세션 다 이어줘", "다른 계정으로 세션 옮겨줘", "전환 전에 세션 상태 정리해줘". NOT for a handoff about one task (session-handoff) or finding an old conversation (read-agent-sessions).
disable-model-invocation: true
---

# Move Claude Sessions To Another Account

The move is finished when every session to be moved works under the new account with its own name, no session is left on the old account, and the user has the list of sessions that wait for them.

`scripts/move_sessions.py` does each step on the host where the sessions run. It needs Linux, Python 3.10 or newer, tmux for tmux conversations, and Claude Code with background sessions (`claude --bg`, `claude agents`). Run it with `--help` for all commands. Work from a session that is not being moved: from another machine over SSH, copy this package to the host first.

An account is a Claude Code configuration folder. The script finds `~/.claude`, `~/.claude-*`, `~/.claude-accounts/*` and [Orca](https://github.com/stablyai/orca) profiles, and `CLAUDE_PROFILES` sets other locations. Host names, accounts and the sessions that matter most belong in the user's own notes. Read `${XDG_CONFIG_HOME:-~/.config}/move-claude-sessions/notes.md` when it exists, and keep such details out of this package.

## Authority

- Move sessions only when the user asks. It stops each old process and spends the new account's quota.
- Use only accounts the user named. Signing in is the user's step, and so is the approval screen that copies a conversation to another account: it shares the conversation and every file Claude read in it. Never press it for them.
- Whether an account may be used for this work is the user's decision under its plan and their organization's rules. Ask when a work conversation would go to a personal account or the reverse.

## Before the switch: a state file

When the user wants the state recorded ahead of time, run only `snapshot` and stop. It reads the sessions and changes none of them.

```bash
# Prefer uv; fall back to system python3 when uv is unavailable
uv run --no-project python scripts/move_sessions.py snapshot --from <account> --note "<why, and when the old account is available again>"
```

Give the user the path of `handoff.md`. It lists each session's status, what it waits for, its long-running commands and the order of work. When the user later returns with that file, take a new snapshot before moving, because sessions may have started or ended since.

## The move

1. **Accounts.** `profiles` lists the signed-in accounts. If the new one is missing, give the user the sign-in command and wait.
2. **Record and prepare.** `snapshot --from <old>`, then `prep --to <new>`. Add `--remote-control` to `snapshot` to turn Remote Control on for every session instead of only those that had it. `prep` copies `settings.json` and folder trust, links missing skills, rules, agents, commands, hooks and plugins, and backs up what it changes. The last line is the new account's answer to a test prompt. If that is a limit or sign-in message, tell the user and stop.
3. **Long-running commands.** `move --all` prints `HELD` for a session whose command has run for ten minutes or more and leaves it alone. Wait for an evaluation or build. A command that only waits for something can stop: move that session by ID.
4. **One trial.** Move one unimportant session by ID and run `check`. This also shows whether background sessions ask for approval on this host.
5. **The rest.** `move --all`, then `chats`. Both accept `--dry-run`. Run long steps in the background and watch their output.
6. **Approval.** Start `approve` in the background and give the user `tmux attach -t approve`. The cursor is already on the copy line, so Enter approves one screen and the next one appears.
7. **Names and notice.** Run `title` as soon as the approvals are done. A copied session has lost its name and Remote Control. `title` reopens it with both, and gives tmux conversations the notice to continue.
8. **Check.** `check` prints one line per problem. `messages` lists messages between sessions that nobody received: ask the sender to send them again by name. If the script reports that Orca still starts new sessions under the old account, offer the user the command it prints.
9. **Tell the coordinating sessions.** Give any session that directs others the path of `mapping.md`, with `say` or a message.
10. **Report.** Counts of moved and remaining sessions, sessions that are idle or wait for an answer, and links from `links.md` for the sessions the user wants to pin. Give links only after step 7, because reopening a session changes its link.

## Judgment

- Leave sessions that had already stopped where they are, unless they have work left. If a live session has the same name, it took the work over.
- `claude -p` runs and conversations outside tmux cannot be moved. Start them again from where they were launched.
- After an `ERROR`, fix the cause and run the same command again. Sessions already moved are skipped.
- Do not interrupt a working session only to correct its title in the app.
- When a screen or a state looks unfamiliar, read [observed behavior](references/observed-behavior.md) before trying keys. Claude Code changes these screens between versions.
