# Local commits

Check for a merge, rebase or cherry-pick in progress. Preserve its state and proceed only with an in-scope continuation. Read repository rules, recent commit style, current branch, status, staged and unstaged diffs, and relevant untracked files. Use the repository's publish path if it layers another VCS over Git. For PR work, resolve the intended head and base before making commits. Create a topic branch first when starting on the default branch.

Keep each independently revertible unit together with its related tests. Stage explicit paths or selected hunks. Inspect the full staged diff before committing. A plain commit includes earlier staged work. For unrelated staged paths, commit only the intended paths if their entire working copies belong to this change. If a path mixes changes, isolate the intended hunks while preserving the user's index or hold that unit. Never stash unrelated edits automatically.

Run focused checks against the intended change. Reuse checks on unchanged content and rerun affected ones after edits or conflict resolution. Follow repository commit style, falling back to `<type>(<scope>): <imperative subject>`. Explain non-obvious consequences in the body. Leave out agent branding, branch prefixes and author trailers unless instructed. Fix in-scope hook failures and retry without bypassing hooks. Verify each commit's actual diff and the remaining index and worktree.

For an explicitly requested direct commit to the default branch, include the rationale and verification in the body so a reader can evaluate the change without a PR.
