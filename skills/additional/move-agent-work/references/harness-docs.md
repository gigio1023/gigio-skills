# Harness documentation index

Start here to find the official page for a harness, then trust that page over the notes. The notes were read from the linked pages on 2026-12-30 and say what to look for. "Not found" means that day's pages did not describe it, so check again before telling the user it is impossible.

Most of these sites publish an `llms.txt` list of pages and serve a page as Markdown when `.md` is added to its address. Fetch the list, search it for `remote`, `cloud`, `session`, `ssh` and `handoff`, then read one page.

## Overview

| Harness | Page list | Moves a conversation up | Moves it back down | Steer from another device |
| --- | --- | --- | --- | --- |
| Claude Code | [llms.txt](https://code.claude.com/docs/llms.txt) | Desktop app to its cloud, as a summary | Cloud to terminal | Yes |
| Codex | [llms.txt](https://learn.chatgpt.com/docs/llms.txt) | Desktop app to an SSH or other connected host | Same feature | Yes |
| Grok Build, formerly also Cursor CLI | [llms.txt](https://docs.grok.com/llms.txt) | Terminal to its cloud | Not found. Fetch the branch | Yes |
| OpenCode | [llms.txt](https://opencode.ai/docs/llms.txt) | Session export and import | Same commands | Yes |
| GitHub Copilot CLI | [llms.txt](https://docs.github.com/llms.txt) | Hands a task to the cloud agent, which opens a PR | Not found. Check out the PR branch | Yes |
| Antigravity | [llms.txt](https://antigravity.google/llms.txt) | Not found | Not found | Yes |
| Droid | [llms.txt](https://docs.factory.com/llms.txt) | Not found | Not found | Yes |
| Amp | [llms.txt](https://ampcode.com/llms.txt) | Threads are stored on the service | `amp sync` brings the files | Yes |

## Claude Code

- [Use Claude Code in the cloud](https://code.claude.com/docs/en/claude-code-on-the-web): `claude --cloud "<task>"` starts a new cloud session from the pushed branch. `claude --teleport` brings a cloud session and its branch into a terminal and needs a clean checkout of the same repository. The CLI cannot push an existing terminal session up.
- [Continue in another surface](https://code.claude.com/docs/en/desktop#continue-in-another-surface): the desktop app's **Continue in cloud** carries a local conversation up as a summary.
- [SSH sessions in Claude Desktop](https://code.claude.com/docs/en/desktop-ssh): work on your own host from the app. Read "Leave a task running" for what stops it.
- [Remote Control](https://code.claude.com/docs/en/remote-control): steer from a browser or phone. It needs a claude.ai subscription sign-in and does not accept API keys. On a remote machine, start `claude` inside tmux or screen.
- [Agent view](https://code.claude.com/docs/en/agent-view): `claude --bg` sessions outlive the terminal but stop when the machine shuts down.
- [Manage sessions](https://code.claude.com/docs/en/sessions): where transcripts are stored, and `claude --resume <transcript-path>` for a transcript at an absolute path.

## Codex

- [Remote connections](https://learn.chatgpt.com/docs/remote-connections): SSH hosts, phone access, and **Hand off a chat between hosts**, which moves a chat and its Git state in both directions through the desktop app. The destination needs a saved project for the same repository. Handoff to Codex Cloud is not supported.
- [Set up a dev box](https://learn.chatgpt.com/docs/environments/dev-box): a persistent Linux host, including sign-in without a browser.
- [Command line options](https://learn.chatgpt.com/docs/developer-commands?surface=cli): `codex remote-control`, `codex app-server`, `--remote`, `resume` and `fork`. Some are marked experimental.
- [Codex Cloud](https://learn.chatgpt.com/docs/cloud): tasks that start in the cloud.
- [Authentication](https://learn.chatgpt.com/docs/auth): `codex login --device-auth` for a host without a browser.

## Grok Build and Cursor

Cursor's CLI documentation addresses now lead to Grok Build, and an older `cursor-agent` command may still be installed. Check which one the host has before following a page.

- [Cloud send](https://docs.grok.com/build/features/cloud-send): `&` in the terminal, or `grok cloud send`, sends the conversation and pushes local changes, untracked files included, to a temporary branch on `origin`. The page lists the credential files it skips.
- [Sessions](https://docs.grok.com/build/features/sessions): resume, fork and export.
- [Remote control](https://docs.grok.com/build/features/remote-control): from a phone to a computer, not from one computer to another.
- [My machines](https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/my-machines): the agent loop runs in the vendor's cloud while commands and edits run on your host.
- [What changed from the older CLIs](https://docs.grok.com/build/whats-new).

## OpenCode

- [CLI commands](https://opencode.ai/docs/cli/commands/): `opencode session export <id>` and `opencode session import <file> --directory <dir>`, plus `serve`, `pair` and `service`. An export holds the full conversation unless `--sanitize` is given.
- [Web](https://opencode.ai/docs/cli/web/): reach a server from another device. `pair --remote` exposes it to the internet through a relay, so ask first.

## GitHub Copilot CLI

- [Delegating tasks](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/delegate-tasks-to-cca): `/delegate` hands a task to the cloud agent, which creates a branch and a draft pull request.
- [Steering from another device](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/steer-remotely): `/remote on`. Session syncing is separate and gives a view-only copy.
- [Session data](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/session-data): what is stored on the machine and what is uploaded by default.

## Antigravity and Gemini CLI

- [Connect over SSH](https://antigravity.google/docs/ssh/): the app on a remote Linux host, with a comparison of SSH, `agy --hub`, Remote Control and Remote Agents.
- [Remote Control](https://antigravity.google/docs/remote-control/) and [Remote Agents](https://antigravity.google/docs/remote-agents/): your own machine against the vendor's cloud. Remote Agents run commands without asking by default.
- [Gemini CLI sessions](https://geminicli.com/docs/cli/session-management/): the site says Antigravity CLI replaced Gemini CLI for the unpaid tier and Google One users on 2026-06-18.

## Droid

- [Remote Control](https://docs.factory.com/remote-control): `droid daemon --remote-control` makes a computer you manage reachable through the vendor's relay.
- [Droid Computers](https://docs.factory.com/droid-computers/overview): hosted machines that keep their state.
- [CLI reference](https://docs.factory.com/droid-cli/cli-reference): `droid computer ssh`, `--resume` and `--fork`.

## Amp

- [Threads](https://ampcode.com/docs/threads): a thread opens on any device. Where it runs is a separate choice.
- [Runners](https://ampcode.com/docs/cli/runners): `amp --no-tui` lets a host run threads started elsewhere.
- [Orbs](https://ampcode.com/docs/orbs#sync-changes-to-your-computer): `amp sync <thread>` mirrors a cloud thread's files into a clean local checkout and resets that checkout when it stops. `--apply` keeps the result.

## Changing harness during the move

- Codex can import recent Claude Code and Cursor chats: [Import from another agent](https://learn.chatgpt.com/docs/import).
- Grok Build has `grok import` for Claude Code sessions: [CLI reference](https://docs.grok.com/build/cli/reference).
- For any other pair, a handoff file is the common format.

## A harness that is not listed

Find its official documentation, look for an `llms.txt`, and answer five questions: how it signs in without a browser, where it stores sessions, whether it can export or resume one elsewhere, whether it has a background or server mode, and how it asks for folder trust and permissions. If it runs in a terminal, the Git, handoff file and tmux route works.
