# Codex Sessions

Verified on the author's macOS machine against codex-cli 0.153–0.154 (2026-09-12) and rechecked on 2026-10-07 against codex-cli 0.159.3; Codex Desktop sessions from that day record `cli_version` 0.160.1. The CLI and the Codex desktop app share one store, so a single lookup route covers both; a session's `session_meta.originator` says which surface created it (`"Codex Desktop"` or a CLI value).

## Storage

- Transcripts: `~/.codex/sessions/YYYY/MM/DD/rollout-<ISO-timestamp-with-dashes>-<session-uuid>.jsonl`, one JSON object per line. The filename timestamp is local time; record timestamps inside are UTC ISO 8601.
- Title index: `~/.codex/session_index.jsonl`, one line per update: `{"id":"<uuid>","thread_name":"<title>","updated_at":"<iso>"}`. Multiple lines per id are normal — the latest line wins. Titles are often derived from the first user message, including non-English text verbatim.
- Prompt history: `~/.codex/history.jsonl` with `{"session_id","ts","text"}` per user prompt — useful for mapping a remembered prompt fragment to a session id.
- Archived transcripts: `codex archive` moves a rollout to `~/.codex/archived_sessions/` with the same file-name scheme, and `codex unarchive` moves it back. A lookup by id must search both directories.
- Thread-history store: Codex 0.154.0 also keeps `~/.codex/thread_history_1.sqlite` and ships `codex migrate-rollouts`, which moves legacy sessions into that paginated store. On 2026-10-07 new rollouts still landed in `sessions/`; if they stop appearing there, recheck this reference before relying on the JSONL route.
- Store-changing commands: `codex archive` and `codex unarchive` move a rollout, and `codex delete` (0.159.3) permanently deletes a saved session by id or name. This skill only reads, so it never runs them. `codex agents` browses sessions on the shared local app-server daemon in the terminal UI; it can help a person find a session but does not print a transcript.
- `~/Library/Application Support/Codex/` (macOS path) holds the app's Chromium profile and artifact runtime, not transcripts. Ignore it for reading conversations.

Session id is a UUIDv7; it equals the trailing UUID of the filename and the `payload.id` of the first `session_meta` line. Subagent sessions are separate rollout files whose `session_meta` carries `parent_thread_id` (and `source` spawn info); follow them when delegated work matters.

## Resolving an identifier

- Session id or prefix: `find ~/.codex/sessions ~/.codex/archived_sessions -name "*<id-prefix>*.jsonl"`
- Title: `grep '"thread_name":"<title>"' ~/.codex/session_index.jsonl` — collect candidate IDs, check each latest title and confirm the project and actual turns.
- Prompt fragment: `grep -F "<fragment>" ~/.codex/history.jsonl` for the session id, or grep the `thread_name` values in the index. For a reply fragment, search the extracted assistant messages in candidate rollouts, including relevant children.

## Record schema

Every line: `{"timestamp","ordinal","type","payload"}`. Relevant `type` values:

- `session_meta` (line 1): session id, `parent_thread_id`, `cwd`, `originator`, `cli_version`, model provider, base instructions, spawn info.
- `response_item` — the authoritative transcript. `payload.type`:
  - `message` with `role`: `user` (real human turns), `developer` (injected context such as plugin lists — exclude), `assistant` (model output). Content is an array of `{"type":"input_text"|"output_text","text":...}`.
  - `reasoning` (reasoning summaries; some are `encrypted_content` and unreadable locally).
  - `custom_tool_call` / `custom_tool_call_output` — tool activity.
  - `agent_message` — inter-agent communication, often encrypted.
- `event_msg` — UI/streaming events (`item_completed`, `token_count`, ...). These duplicate `response_item` content; do not use them for the transcript.
- `turn_context`, `world_state`, `token_usage_record` — auxiliary.

## Extraction

```bash
jq -r 'select(.type=="response_item" and .payload.type=="message"
              and (.payload.role=="user" or .payload.role=="assistant"))
       | .timestamp + " " + .payload.role + ": " +
         (.payload.content | map(.text // empty) | join(""))' "$F"
```

Match the clue in either role. Exclude injected context from user turns before quoting. Inspect tool records separately only when their details matter to the request.

## Caveats

- Older Codex versions wrote the same directory layout but without `session_index.jsonl` and with fewer payload types; title lookup by index fails there — search actual user and assistant turns in the relevant time range.
- Assistant reasoning and inter-agent messages may be encrypted and unreadable; note the gap instead of inferring their content.
