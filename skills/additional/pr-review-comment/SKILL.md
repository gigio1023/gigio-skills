---
name: pr-review-comment
description: >
  Validate proposed findings against a GitHub pull request and draft or post authorized inline comments or an approval on the exact diff. Use only on request, such as "review and comment", "approve this PR", "PR에 리뷰 코멘트 달아줘", "승인 코멘트 남겨줘". NOT for preparing a PR (draft-pr) or merging it.
disable-model-invocation: true
---

# PR Review Comment

## Outcome Contract

- Attach each supported finding to the correct diff side and commit. Drafting and validation are read-only.
- Permission to post review comments covers `COMMENT`. Each other action needs its own authorization, including `REQUEST_CHANGES`, `APPROVE`, dismissal, and replies.
- Honor explicit one-time and standing grants for every action they cover. Check the target, event, and any conditions on direct posting.
- After posting, read back the review and verify its URL, frozen head SHA, event, and accepted comment count against the authorized payload.

## Workflow

### 1. Identify And Freeze The Target

Resolve the target host, base repository owner and name, PR number, and local instructions. Use a connected GitHub tool when it supports the required fields and target host. For the CLI examples below, set `host`, `owner`, `repo`, and `number` from that target. Verify the PR identity before posting, especially when the checkout belongs to a fork.

Collect at least:

```json
{
  "host": "github.com",
  "owner": "example-org",
  "repo": "example",
  "number": 123,
  "author": "login",
  "base_ref": "main",
  "base_sha": "40-character SHA",
  "changed_files": 42,
  "head_ref": "feat/example",
  "head_sha": "40-character SHA"
}
```

Record `head_sha` as `expected_head_sha` and use that exact value for the top-level `commit_id`. This anchors the review to a commit. It does not prevent someone else from pushing a new head.

### 2. Collect The Complete Diff And Existing Threads

Read `base.sha`, `head.sha`, and `changed_files` from the same PR response. Compare the count of distinct file paths across all pages with `changed_files`. The [files endpoint](https://docs.github.com/en/rest/pulls/pulls#list-pull-requests-files) returns at most 3,000 files, even with pagination.

```bash
pr_path="repos/${owner}/${repo}/pulls/${number}"
gh api --hostname "$host" "$pr_path"
gh api --hostname "$host" --paginate "$pr_path/files?per_page=100"
```

If the total exceeds 3,000, the counts disagree, or a needed `patch` is missing or truncated, compare the recorded commits locally with `git diff "$base_sha...$expected_head_sha"` or obtain an equivalent complete diff for those commits. Confirm coverage before claiming a complete review. If any gaps remain, report them and exclude unverified hunks from inline comments.

Collect what reviewers already posted, so the new review does not repeat it:

```bash
gh api --hostname "$host" --paginate "$pr_path/comments?per_page=100"
gh api --hostname "$host" --paginate "$pr_path/reviews?per_page=100"
```

### 3. Obtain Candidate Findings

Use the findings the user supplied or the review source they named; otherwise review the diff yourself. Supplied review text is candidate evidence, not an accepted verdict, and goes through the same validation.

### 4. Validate Findings

Check each candidate's claim against the changed code, its callers, tests, and repo rules, and keep only what the code supports, trimming a partly supported finding to its supported part. Merge findings with the same cause, and drop any point an existing review thread already makes on the same code. Style is not a finding unless it breaks a repo rule or carries a real correctness, security, or maintenance cost.

### 5. Resolve Exact Diff Targets

Each inline draft uses this closed schema:

```json
{
  "path": "src/example.py",
  "side": "RIGHT",
  "line": 42,
  "start_side": "RIGHT",
  "start_line": 40,
  "body": "review comment",
  "expected_head_sha": "40-character SHA"
}
```

- `expected_head_sha` is local to the draft: it records the head each target was resolved against. Strip it from every comment when building the payload in phase 7.
- Added or current lines use `RIGHT`; deleted lines use `LEFT`.
- Omit `start_line` and `start_side` for a single-line comment.
- Every target must exist in the collected diff. Never guess a line number: a finding without a verified diff target goes to the review body when it materially affects the PR; otherwise discard or file separately.
- Write every comment and the review body in the [review voice](#review-voice). Drafts from another review procedure, such as labeled findings with evidence headers, are rewritten into that voice, never pasted.
- The [Create Review API](https://docs.github.com/en/rest/pulls/reviews#create-a-review-for-a-pull-request) requires a top-level `body` for `COMMENT` and `REQUEST_CHANGES`. Give a short verdict even when all findings are inline. Reserve details for merge triage, findings without an inline target, and PR-wide questions.
- Code links use the full 40-character SHA: `https://{host}/{owner}/{repo}/blob/{sha}/{path}#L{start}-L{end}`.

### 6. Preview And Approve

If no supported, new finding remains, report that result and finish. Do not invent a comment, submit an empty review, or switch to `APPROVE` merely to produce an external action. An explicitly requested overall review event is a separate outcome and must still have the corresponding authorization.

For your own PR, use `COMMENT` only if authorized. GitHub does not allow self-approval or requesting changes on your own PR.

If the user has already authorized direct posting for this target and event or approved the unchanged payload, proceed to phase 7. Otherwise, present one packet and wait for approval before posting. Continue read-only validation in the meantime.

- host, owner/repo, PR number, title, author, expected head SHA, and matching top-level review `commit_id`
- event: `COMMENT`, `REQUEST_CHANGES`, or `APPROVE`
- every inline path, side, line range, and final body
- final review body, including why any finding is not inline
- discarded and already-raised candidates with reasons

### 7. Recheck, Post, And Read Back

Immediately before posting, recheck the target, base SHA, and head SHA. If either SHA changed, repeat the diff and target checks and apply phase 6 to the revised packet. Keep the authorized head SHA in the top-level `commit_id` only. Strip `expected_head_sha` from each comment. The fields marked `?` apply only to multi-line comments.

```text
{commit_id, event, body, comments: [{path, side, line, start_side?, start_line?, body}]}
```

Verify the event, required review body, inline targets, and top-level `commit_id` against the authorized packet. Map these fields to the active tool schema and post once. For `gh api`, write the authorized JSON to a temporary file first.

```bash
gh api --hostname "$host" "$pr_path/reviews" \
  --method POST --input "${PAYLOAD_FILE}"
```

Read the created review and comments back from the same host. Verify the returned review's `commit_id` equals the frozen `expected_head_sha`; a mismatch is a failed post even if GitHub accepted the request. Report the review URL, event, commit ID, posted count, and any rejected target. Partial posting is a failure that must remain visible.

## Review Voice

Review like a maintainer of a well-run open-source project, such as Go, Rust, Kubernetes, or the Linux kernel: someone who traced the code path, sees what the author missed, and hands over the fix. A comment reads as one engineer talking to another, and the author should learn something from it.

- **Open with the concrete case.** Name the input, sequence, or merge that breaks and trace it through the code, without a label in front: "If the request is cancelled after `acquire()` returns, this early `return` skips `release()`, so each cancelled request leaks one pool slot until the pool is exhausted."
- **Give the insight.** Add the one sentence that explains why this was easy to miss: git does not flag two new files with different names, the test suite never cancels a request, two branches bumping a constant to the same value merge silently. This sentence is what makes the comment worth reading.
- **Say the consequence** for a user, operator, or the next change, when it is not already obvious.
- **End with the fix**: the file, function, or value to change, or a `suggestion` block for a small line-level replacement. When the intent is unclear, ask a real question instead of asserting ("Should a soft-deleted record still appear in this audit history?").
- **Keep it short.** One to three sentences, or two to three bullets when the chain has several steps. No essays, no restating the diff.
- **Tone.** Direct and collegial in the repository's review language. Before writing in Korean, read [Korean review voice](references/korean-review-voice.md). First person is fine ("I traced…", "제가 본 범위에서는"). When the author's stated reason holds, accept it; when you were wrong earlier, retract plainly.
- **Severity by convention only.** An unprefixed comment is a must-fix; prefix optional ones with the repository's marker, such as `non-blocking:` or `nit:`. No bold severity labels, `Evidence:` headers, decoration tables, internal IDs, scores, or narration of the review method (subagents, verification passes, filtering).
- **Cite in running text.** Link the doc section or code at the claim, SHA-pinned.
- **Review body.** Open with one sentence that carries the verdict and the count of must-fix items ("Two things to fix before merge; the rest is optional."). Then numbered must-fix items that cannot be inline, then optional ones. Do not repeat inline comments or list what was checked and found fine; a single line is allowed when it answers the author's own question or gives the reader confidence in a risky area ("The permission checks on the new routes look right to me.").
- **Approval body.** One line: the verdict, then only what the author has to know next, such as a commit you pushed to their branch or a follow-up, then thanks. Leave out the checks you ran, test counts, and a summary of the PR.

Example inline comments:

```markdown
The default branch already has `0012_add_index.sql`, so merging this adds a second `0012`. Git won't flag it because the file names differ, and CI only runs migrations on the branch, so it first shows up when the migrator refuses to start after merge. Could you move this to the next free number and update the doc that cites it?
```

```markdown
non-blocking: `retries` is read once at startup, so changing it in the config file has no effect until restart. If live reload is intended, reading it inside `send()` would do it; otherwise a note in the config docs would save someone an hour.
```

## Replying To A Thread

A reply is a separate action. Verify the target comment URL and reply text. If direct posting is not already authorized for this reply, preview both and obtain approval. Read the reply back after posting.

## Gotchas

- Never post supplied reviewer output `as-is`. Validate its claim and target.
- Missing REST `patch` content does not mean unchanged code. Fetch the complete diff or keep the finding out of inline targets.
- A valid finding can still produce HTTP 422 when `side`, line, or head SHA is stale. Use the exact target schema, final head check, and frozen top-level `commit_id`.
- Submitted reviews and comments are externally visible and may persist. Approval of a specific packet covers that exact payload. Direct posting authority applies only within the scope the user granted.
- Do not combine `-f` fields with `--input`; post one JSON document.
