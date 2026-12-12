# Collecting sources

Checked 2026-12-02. Every command here reads; none starts, stops, or changes anything. Tool names change between harness versions, so trust the tool list in front of you over this file.

## Child sessions and subagents

| Harness | List and state | Model, effort, permission | Last message |
| --- | --- | --- | --- |
| Claude Code desktop app | `list_sessions` with `{"linked": true}` | `get_session`: `model`, `effort`, `permissionMode` | `list_events` on the session; the last message sits a few entries before the end, so ask for more than two |
| Claude Code CLI | `ListAgents`, or `claude agents` | The session's start flags | `SendMessage` reaches it but wakes it; prefer reading its transcript |
| Codex | `codex-delegate` status for its runs, when installed | The run's config and the session file header | The session file; `read-agent-sessions`, when installed, finds and reads it |

Nested sessions count: a child that started its own sessions or subagents reports their models too, or the report says they were not checked. Check the model recorded for the run in the host’s session details. A requested model alone does not establish which model ran.

A session that shows idle may be waiting on a rate limit, an approval card, or a question to the user. Its last event says which.

## Background jobs and loops

```bash
ps -eo pid,etime,args | grep -E '<job pattern>' | grep -v grep
tmux ls 2>/dev/null
tail -n 40 <log>
stat -f '%Sm' <log>        # macOS; Linux: stat -c '%y' <log>
```

Read the last several outcomes in the log, not only the last line: a loop can be alive and fail the same check on every attempt. For an agent loop, count attempts, distinct approaches, and the result of each since the last report.

## Remote machines and GPUs

```bash
ssh <host> 'nvidia-smi --query-gpu=index,name,utilization.gpu,memory.used,memory.total --format=csv,noheader'
ssh <host> 'ps -eo pid,etime,args --sort=-etime | head -20; df -h / | tail -1'
```

Use the provider's own list and billing reads for instances and spend: the cloud CLI's instance list, a GPU provider's MCP list and billing tools, an API key's usage endpoint. State spend per resource with the period it covers. Do not open a new connection type, install a monitoring agent, or change a machine to read it.

## Repository and tracker

```bash
git worktree list
git log --since='<previous report time>' --format='%ci %h %s' --all
gh pr list --author @me --state open --json number,title,url,isDraft,reviewDecision,statusCheckRollup
gh run list --limit 10
```

For Linear or another tracker, list the project's issues updated since the previous report, with state and assignee. An issue whose state disagrees with the PR or run it tracks is a finding.

## Model, provider, and effort

Read them where the run records them: the process arguments in `ps`, the config file the job loaded, environment variables the launcher set, the session metadata, or the first lines of the log. For a route such as a gateway or a token factory, the provider is the one the request actually went to, which the gateway's usage log or response headers show.

## Times

Convert every time to the user's time zone before it reaches the report; keep raw values in the notes.

```bash
TZ=Asia/Seoul date -r <epoch>                     # macOS
TZ=Asia/Seoul date -d '2026-12-02T03:15:00Z'      # Linux
```
