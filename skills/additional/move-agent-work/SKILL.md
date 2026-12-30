---
name: move-agent-work
description: >
  Move coding-agent work between this computer and a server or cloud environment, in either direction and with any harness (Claude Code, Codex, Grok Build, Cursor, OpenCode, Copilot CLI, Antigravity, Droid, Amp), and leave one copy running with nothing lost. Use only on request, such as "continue this on the server", "bring the remote session's work back to my laptop", "run this agent in tmux on my box", "서버에 올려서 이어서 돌려줘", "서버 작업 로컬로 내려줘", "원격 세션으로 넘겨줘". NOT for only writing the handoff file (session-handoff), switching accounts on one host (move-claude-sessions-to-another-account), or handing a task to Codex on this machine (codex-delegate).
---

# Move Agent Work

The move is finished when the destination holds the files and the context the work needs, one agent is working on it there, the source has stopped, and the user knows how to reach it and how to bring it back.

Harness features in this area change monthly. Treat this package as a map: it names the concepts, the quick checks and the official pages. The installed version's `--help` and the current official page decide what is true.

## What "move" can mean

Work on a machine has five parts, and they move separately. Name the ones the request needs before choosing a method.

| Part | What it is | How it travels |
| --- | --- | --- |
| Files | Commits, uncommitted and untracked changes, ignored data | Git for code, `rsync` for ignored data |
| Conversation | What the agent has read, decided and been told | The harness's own transfer or export, or a handoff file |
| Running process | The agent, its commands and servers | It does not travel. Stop it at the source and start a new one that outlives the SSH connection |
| Environment | Tools, sign-ins, secrets, MCP servers, folder trust | It stays. Each machine has its own |
| Control | Where the user reads and steers from | Remote control or a browser link. Nothing else moves |

"Let me continue from my phone" asks only for control: leave the work where it is and turn on the harness's remote control. "Keep going after I close the laptop" needs the first three on another machine.

## Quick checks before searching the web

1. **Direction and latest copy.** Which machine has the newest files, and is an agent still working there? Look at `git status`, `git log -3` and the running sessions on both sides.
2. **Harness on each side.** Run `<harness> --version` and `<harness> --help` on both machines and look for `remote`, `cloud`, `resume`, `export`, `import`, `attach` and `serve`. A feature missing from the installed version is not available, whatever the documentation says.
3. **Host readiness.** `ssh <host> '$SHELL -lc "command -v git tmux <harness>"'`, then the harness's sign-in status and `df -h`. A plain `ssh <host> <command>` often has a shorter `PATH` than a login shell.
4. **Official page.** Open the harness's entry in the [harness documentation index](references/harness-docs.md) and read the one page for this direction. Search the web when that page is gone, does not cover the case, or contradicts the installed version. Prefer the vendor's documentation, release notes and repository over other sources.

## Choose the route

Take the first one that fits:

1. **The harness's own transfer**, when it covers this direction and destination. It is the only route that keeps the conversation itself. Check what it uploads, what it leaves out and whether the source continues as a separate copy.
2. **The harness's desktop app or client connected to the host over SSH**, when the user wants to work on the host from now on. Files still have to get there.
3. **Git, a handoff file and tmux**, which works with every harness and also when the two sides use different ones. The commands are in [moving files and starting a session](references/moving-files.md).

Tell the user which route you chose and what it does not carry.

## Up: this computer to the host

1. Bring the current agent to a stopping point. Two agents continuing the same task produce two histories to merge.
2. Save the work with `scripts/snapshot.sh`, read its file list, and push the snapshot to its own branch on the host. Data that git ignores needs a separate copy.
3. Put the context in a handoff file: goal, decisions, state, next action, how to check. Use `session-handoff` when installed.
4. Check it out in a new worktree on the host, so an existing checkout there stays as it is.
5. Start the harness in tmux, or in the harness's own background mode, with a short prompt that points to the handoff file.
6. Read the screen. A session that waits for sign-in, folder trust or a permission is not running yet. The user answers those.

## Down: the host to this computer

1. Find the session and its checkout on the host. Let a long command finish, or ask before interrupting it. Have the agent there write the handoff file while it still has the conversation.
2. Save the host's working tree with the same script, sent over SSH. Uncommitted work on a server is what a plain `git fetch` misses.
3. Fetch the snapshot into its own ref, look at what changed since the work went up, and apply that difference. If local files changed too and the patch is refused, open it in a separate worktree and merge there.
4. Copy ignored results, logs and data after an `rsync` dry run. Ask before copying anything large.
5. Confirm the result here with the project's own check, then ask whether to stop the host session and remove its worktree. A rented machine may keep billing after the agent stops.

## Authority

- Moving writes to another machine and may spend an account's quota. Do it on request, to the host the user named. A question about remote sessions is not a request to start one.
- Do not copy sign-in files, tokens or keys between machines. The user signs in on the host, usually with a device code. A credential does not go into a prompt, a command argument or tmux input.
- A cloud transfer uploads code, and often the conversation with every file it read, to that vendor. Say so before the first one for a repository.
- Start with the harness's normal permission mode. Turn off approvals or the sandbox only when the user asks for it on that host.
- Never overwrite or delete at the destination to make a transfer succeed. Stop sessions by exact name, and only when asked.
- Host names, accounts and server paths belong in `~/.ssh/config` and the user's own notes. Keep them out of commits, PR text and this package.

## Report

Give the route, what moved and what stayed, the branch or worktree on each side, the session's state as seen on its screen, the command or link to reach it, and the way back. Say which parts you did not verify.
