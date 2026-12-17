---
name: draft-pr
description: >
  Commit changes, push a branch or publish, update or merge a pull request only as explicitly requested. Use for "commit only", "split commits", "push", "open a PR", "squash merge this PR", "커밋만 해줘", "분할 커밋", "푸시해줘", "PR 올려줘". NOT for reviewing a change (review-panel), posting review comments (pr-review-comment) or editing prose alone (clear-writing).
---

# Draft PR

Match the write to the request.

- **Commit only** means local commits and verification. Stop there. Do not fetch, rebase, push or open a PR.
- **Push only** publishes existing commits on the selected branch. Leave the worktree and index untouched. A request for both commit and push authorizes both.
- **Open a PR** includes the necessary topic branch, scoped commits and push. A request to edit an existing PR's text covers only the named fields and preserves assignment. Drafting copy in chat grants no writes.
- **Merge** requires explicit intent for the resolved PR. No action here implies comments, unrelated edits, releases, tags or branch deletion.

## Local commits

Before any write, inspect repository rules, in-progress Git operations, status and both staged and unstaged changes. Resolve the intended branch before committing. Follow [local commits](references/commits.md) for splitting changes, preserving unrelated staging, checking hooks and verifying each commit. Report hashes, subjects, checks and remaining changes even when no push follows.

## Branch publication

Resolve the remote, destination ref and full outgoing range. Review outgoing content, history, metadata and PR text for private details before publication. Hold affected writes if any would leak. Fetch the selected upstream and check for divergence. For a push-only request, stop on divergence that needs history changes. When authorized to reconcile local commits, preserve unrelated changes, resolve only clear conflicts and rerun affected checks. Never rewrite shared history without explicit approval. Use `--force-with-lease` only for an authorized rewrite on a clearly owned topic branch.

Verify the destination ref against the intended commit on the remote. Report commit hashes and subjects, check results, residual changes, any pushed ref and material blockers. A successful push ends a branch-only request.

## Publishing a PR

- Pick the forge from the publication remote's host, not from the name `origin` or whichever CLI is installed. In a fork workflow, resolve the head and target repositories separately.
- Before creating a PR, complete the lookup for an existing PR against the intended base and exact head repository, owner and branch. An error, ambiguous result or incomplete listing leaves existence unresolved. Retry or report the blocker without creating a duplicate.
- Confirm an authenticated connector or CLI can reach the exact host and target repository before pushing for a PR. For CLI workflows use `gh` for GitHub or GitHub Enterprise and `fj` for Forgejo. Leave CLI installation and authentication to the user.
- New PRs default to draft. A request to create and merge includes marking the PR ready for the required checks and reviews.
- For new PRs assign the authenticated user when permitted by the publication policy. Preserve existing assignees on updates. Assign someone else only when the user says so.
- Preserve meaningful existing body content such as screenshots, issue links, and reviewer context, and keep an existing title unless asked to rewrite it or it is a generated placeholder.
- Check the title and body against the final diff. For CLI workflows, preserve multiline Markdown with a temporary file and `--body-file` when supported.
- Verify the remote PR fields after every write and report the URL, draft state, base and head, and assignees.

Follow the user's language choice, then repository policy, then recent PRs. Ask only if still unclear. English is the fallback. Use the repository template when present.

For [GitHub](references/github.md), check the installed client against the example commands. Check the installed `fj` help for draft state, body input and merge behavior before writing. See [references/forgejo-and-merge.md](references/forgejo-and-merge.md) for the Forgejo commands, token setup, and the squash-merge gates on both forges.

## Merging

Merge only on an explicit merge request for the resolved PR; create, update, or ready requests do not authorize it. Squash after the PR is open, non-draft, mergeable, and its required checks and reviews pass. Never switch merge methods, use `--admin`, remove a work-in-progress prefix, or delete the head branch merely to make a merge succeed; do those only when the user asks. Claim a merge only when the forge shows it merged.
