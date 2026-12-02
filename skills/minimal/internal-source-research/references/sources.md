# Sources and Tools

Tool names below are the bare names exposed by the official Slack, Notion, and Linear MCP servers as of 2026-12. A host prefixes them differently (a plugin and a claude.ai connector for the same service can both be present), so match on the bare name. When a service's tools are not visible, search the host's deferred tool list (for example `ToolSearch` with "slack") before telling the user the service is unavailable; a connector that is still connecting or needs authentication is a different state from one that is absent, and the user will ask why it was not used.

## Slack

| Need | Tool | Note |
| --- | --- | --- |
| Thread with all replies | `slack_read_thread` | Needs `channel_id` and the parent's `message_ts` with a dot |
| Channel history | `slack_read_channel` | Newest first; bound it with `oldest` and `latest` around the thread's dates |
| Search | `slack_search_public_and_private`, `slack_search_public` | `keywords` are AND'd; people, channels, and dates go in `filters` (`in:<#C…>`, `from:<@U…>`, `after:YYYY-MM-DD`, `is:thread`, `has:file`); at most 20 results per page |
| File, canvas, screenshot | `slack_read_file` | File IDs come from thread or channel reads; images and PDFs return as base64; 10 MB limit |
| Who someone is | `slack_read_user_profile`, `slack_search_users` | Use role and team in the report, not the profile details |

A permalink looks like `…/archives/<channel_id>/p<16 digits>`; the ts is the digits with a dot before the last six. A `thread_ts` query parameter names the parent. Search results include a few context messages, not the thread: read the thread before quoting it. A search that finds nothing may have used words the author did not write; retry with the author's likely vocabulary, the person filter, or a date window before calling the subject absent.

## Notion

- `notion-fetch` reads a page, database, or view by URL or ID. Check `truncated` and `unknown_block_count` before treating the content as complete. Comments need `include_discussions: true` and then `notion-get-comments`. Meeting-note transcripts need `include_transcript: true`.
- `notion-search` finds pages across the workspace and connected sources; `notion-query-data-sources` filters a database's rows.
- `notion-query-meeting-notes` lists the user's AI meeting notes by date, title, or attendee.

## Linear

- `get_issue` returns state, assignee, labels, attachments, and, on request, `stateHistory` and `relations`. It does not return the discussion: read `list_comments` with the issue ID, which also returns files uploaded in comments.
- `list_issues` filters by team, project, assignee (`"me"` works), state, and label, with a `query` for keywords. Results are paged; follow the cursor while `hasNextPage` is true.
- Statuses and labels differ per team; read them with `list_issue_statuses` or `list_issue_labels` before filtering on them.

## Code and data

Use `gh` or the local checkout for PRs, commits, and files, and the hub or eval store for datasets and results. A merged PR shows the code changed, not that it was deployed; deployment needs the deploy record, the running version, or the environment's config.

## Empty results

An empty result covers only the query, scope, and dates that produced it. Before reporting that something does not exist, consider vocabulary, a renamed project, a channel the user is not in, retention, and paging. Report the search that came back empty, not "there is none".
