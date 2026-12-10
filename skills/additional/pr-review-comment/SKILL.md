---
name: pr-review-comment
description: >
  Validate code review findings against a GitHub Pull Request diff and post them
  as inline review comments on the exact commit and lines, written the way an
  experienced open-source maintainer reviews a colleague's PR. Posts after the
  user approves the payload, or directly under the user's standing
  authorization. Works with github.com and GitHub Enterprise through the gh CLI.
  Use for "review and comment", "PR review comment", "post review", or "PR에
  리뷰 코멘트 달아줘".
---

# PR Review Comment

## Outcome Contract

- Outcome: material, code-supported findings attached to the correct diff side and commit, with a review body only when it helps the author act.
- Authorization: collecting and drafting are read-only. Posting, replying, requesting changes, approving, or dismissing reviews are separate external mutations and require the user's explicit approval for that action.
- Standing authorization: when the user has said to post review comments directly whenever a review is warranted, a `COMMENT` or `REQUEST_CHANGES` review that passes phase 4 is posted without waiting at phase 6; report what was posted afterward. `APPROVE`, dismissing a review, and replies to someone else's thread still need a request for that action.
- Done: posted review is read back from the target host and its URL, frozen head SHA, event, and accepted comment count match the approved payload.

## Workflow

### 1. Identify And Freeze The Target

Resolve host, owner, repo, PR number, and repo-local instructions. Take the host from the user's request or the repository's `origin` remote. For a GitHub Enterprise host, prefix every `gh` call with `GH_HOST=<host>`.

Collect at least:

```json
{
  "host": "github.com",
  "owner": "example-org",
  "repo": "example",
  "number": 123,
  "author": "login",
  "base_ref": "main",
  "head_ref": "feat/example",
  "head_sha": "40-character SHA"
}
```

The `head_sha` is the optimistic lock for every later phase. Freeze it as `expected_head_sha`; after approval, use that exact value as the Create Review API's top-level `commit_id`. Do not rely on GitHub's default, which can select a newer PR head.

### 2. Collect The Complete Diff And Existing Threads

Use pagination for the files endpoint. Do not treat the first page as the whole PR.

```bash
gh api --paginate "repos/{owner}/{repo}/pulls/{number}/files?per_page=100"
```

The REST `patch` field may be absent or truncated. When any changed file lacks the needed hunk, obtain the complete diff with `gh pr diff` or a local merge-base diff. If a complete target hunk still cannot be obtained, mark the finding unverified and do not create an inline target.

Collect what reviewers already posted, so the new review does not repeat it:

```bash
gh api --paginate "repos/{owner}/{repo}/pulls/{number}/comments?per_page=100"
gh api --paginate "repos/{owner}/{repo}/pulls/{number}/reviews?per_page=100"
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
- Use the review body only for merge triage, a material finding that cannot be inline, or a PR-scope question; otherwise leave it empty rather than summarizing the inline comments.
- Code links use the full 40-character SHA: `https://{host}/{owner}/{repo}/blob/{sha}/{path}#L{start}-L{end}`.

### 6. Preview And Approve

If no supported, new finding remains, report that result and finish. Do not invent a comment, submit an empty review, or switch to `APPROVE` merely to produce an external action. An explicitly requested overall review event is a separate outcome and must still have the corresponding authorization.

Show one approval packet:

- host, owner/repo, PR number, title, author, expected head SHA, and matching top-level review `commit_id`
- event: `COMMENT`, `REQUEST_CHANGES`, or `APPROVE`
- every inline path, side, line range, and final body
- final review body, including why any finding is not inline
- discarded and already-raised candidates with reasons

Do not post until the user approves this exact packet. GitHub refuses both `REQUEST_CHANGES` and `APPROVE` on the reviewer's own PR; use `COMMENT` there.

An unchanged packet already approved in this session needs no second approval. If permission is still missing, identify this exact-payload rule and present the completed packet; continue read-only validation while awaiting the answer.

### 7. Recheck, Post, And Read Back

Immediately before posting, fetch the current head SHA. If it differs from `expected_head_sha`, stop, recollect the diff, and revalidate every target. If it matches, preserve the freeze by setting the approved payload's top-level `commit_id` to exactly `expected_head_sha`. `commit_id` is not a field inside an individual inline comment, and `expected_head_sha` does not appear in the payload at all. The final payload has this shape (`?` marks fields present only for multi-line comments):

```text
{commit_id, event, body, comments: [{path, side, line, start_side?, start_line?, body}]}
```

Write the approved JSON to a temporary file with the harness file-edit mechanism. Before posting, verify that the serialized top-level `commit_id` still equals `expected_head_sha`, then post in one call:

```bash
gh api "repos/{owner}/{repo}/pulls/{number}/reviews" \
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
- **Tone.** Direct and collegial in the repository's review language. In Korean, plain polite endings (`~해 주세요`, `~것 같습니다`, `~인가요?`). First person is fine ("I traced…", "제가 본 범위에서는"). When the author's stated reason holds, accept it; when you were wrong earlier, retract plainly.
- **Severity by convention only.** An unprefixed comment is a must-fix; prefix optional ones with the repository's marker, such as `non-blocking:` or `nit:`. No bold severity labels, `Evidence:` headers, decoration tables, internal IDs, scores, or narration of the review method (subagents, verification passes, filtering).
- **Cite in running text.** Link the doc section or code at the claim, SHA-pinned.
- **Review body.** Open with one sentence that carries the verdict and the count of must-fix items ("Two things to fix before merge; the rest is optional."). Then numbered must-fix items that cannot be inline, then optional ones. Do not repeat inline comments or list what was checked and found fine; a single line is allowed when it answers the author's own question or gives the reader confidence in a risky area ("The permission checks on the new routes look right to me.").

Example inline comments:

```markdown
The default branch already has `0012_add_index.sql`, so merging this adds a second `0012`. Git won't flag it because the file names differ, and CI only runs migrations on the branch, so it first shows up when the migrator refuses to start after merge. Could you move this to the next free number and update the doc that cites it?
```

```markdown
non-blocking: `retries` is read once at startup, so changing it in the config file has no effect until restart. If live reload is intended, reading it inside `send()` would do it; otherwise a note in the config docs would save someone an hour.
```

The same comment in a Korean-language repository:

```markdown
기본 branch에 이미 `0012_add_index.sql`이 있어서 이 PR을 합치면 `0012`가 둘이 됩니다. 파일 이름이 달라 git은 충돌로 알리지 않고, CI는 branch 안에서만 migration을 돌려서 merge 뒤 migrator가 시작을 거부할 때 처음 드러납니다. 다음 빈 번호로 옮기고 이 번호를 적은 문서도 함께 고쳐 주세요.
```

## Replying To A Thread

A reply is a separate mutation. Preview the target comment URL and reply text, obtain approval, post, and read back the reply URL.

## Gotchas

- Never post supplied reviewer output `as-is`. Validate its claim and target.
- Missing REST `patch` content does not mean unchanged code. Fetch the complete diff or keep the finding out of inline targets.
- A valid finding can still produce HTTP 422 when `side`, line, or head SHA is stale. Use the exact target schema, final head check, and frozen top-level `commit_id`.
- Submitted reviews and comments are externally visible and not reliably deletable. Approval applies to the exact payload, not a paraphrased summary.
- Do not combine `-f` fields with `--input`; post one JSON document.
