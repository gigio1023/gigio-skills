---
name: git-worktree-setup
description: >
  Check or create an isolated Git worktree at the requested starting commit. Use only on request, such as "set up a worktree", "워크트리 만들어줘", "이미 분리된 작업 폴더야?". NOT for preparing a pull request (draft-pr) or cleaning up checkouts.
disable-model-invocation: true
---

# Git Worktree Setup

Start work in an isolated workspace without taking over a worktree the user or harness already manages.

## Detect existing isolation

Resolve both paths rather than comparing Git's sometimes-relative output:

```bash
git_dir=$(cd "$(git rev-parse --git-dir)" 2>/dev/null && pwd -P)
git_common=$(cd "$(git rev-parse --git-common-dir)" 2>/dev/null && pwd -P)
superproject=$(git rev-parse --show-superproject-working-tree 2>/dev/null)
branch=$(git branch --show-current)
```

A non-empty `superproject` identifies a submodule. Check its parent checkout separately. Otherwise, different `git_dir` and `git_common` paths identify a linked worktree. Reuse that checkout and avoid nested worktrees. An empty `branch` indicates detached HEAD, which is valid in a harness-managed workspace. Report it.

## Create one

- Detecting is read-only. Creating a branch and worktree needs an explicit request or an already granted mission; do not ask again for the same scope.
- Follow the active harness instructions for creation, location, handoff, and lifecycle first. Honor the user's choice within those constraints. A harness may require a Git-created worktree under its managed root and a separate step to attach it to the current chat.
- When no location is specified, use the harness default for native worktrees. For manual Git creation, follow project policy or use the repository's existing `worktrees/` directory or `.worktrees/` as a fallback.
- Only for a manual checkout inside the repository, check the destination with `git check-ignore`. If necessary, exclude that path locally using the file reported by `git rev-parse --git-path info/exclude`. Leave tracked ignore rules untouched.
- Check `git worktree list --porcelain` and branch refs first. Reuse a matching worktree; never force, delete, or overwrite one. A branch checked out elsewhere cannot be checked out again.
- Resolve the requested start point with `git rev-parse --verify "<start-point>^{commit}"` before creating a checkout. Preserve the resolved SHA even if the local branch is ahead of its upstream.
- For manual creation, use `git worktree add -b <branch> <path> <resolved-sha>` for a new branch or `git worktree add <path> <branch>` for an existing branch. Do not invent a fetch, rebase, or branch rewrite.
- If creation is blocked, report the failure. Work in place only when the user accepts losing isolation.

## Afterward

Verify the actual path and compare `git rev-parse HEAD` in the new checkout with the resolved SHA. Report a mismatch before editing. Leave any reused checkout at its existing revision. If the harness requires linking the checkout to the chat, use its attachment tool and confirm the result. Report a failed attachment separately so a retry can reuse the checkout.

Use the repository's documented setup and package manager; dependency setup can modify lockfiles, so check status afterward. Creating a worktree does not authorize commits, pushes, rebases, tracked config edits, or cleanup, and unrelated dirty state stays untouched. Report the absolute path, branch or detached state, whether the worktree was reused, native-created, or Git-created, and the start point.

The upstream adaptation and license are in [source notes](references/source-notes.md).
