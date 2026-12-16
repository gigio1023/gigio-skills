# GitHub

```bash
gh pr list --repo <host>/<owner>/<repo> --head "<branch>" --state open \
  --json number,url,title,body,baseRefName,headRefName,headRepository,headRepositoryOwner,isDraft,assignees
gh pr create --repo <host>/<owner>/<repo> --draft --base "<base>" \
  --head "<head-owner>:<branch>" --title "<title>" --body-file "$body_file"
gh pr edit "$pr_ref" --repo <host>/<owner>/<repo> --body-file "$body_file"
gh pr edit "$pr_ref" --repo <host>/<owner>/<repo> --add-assignee "$login"
```

- `gh pr list --head` takes a bare branch name, not `owner:branch`; match `headRepositoryOwner`, `headRepository` and the base before treating a result as the current branch. Check for pagination. A failed or incomplete lookup never establishes that no PR exists.
- `gh pr create --dry-run` may still push Git changes. Do not use it as a no-write probe.
- `--head <user>:<branch>` does not accept an organization as head owner.
- For new PR assignment where allowed, resolve the authenticated login on the same host with `gh api --hostname <host> user --jq .login`.
- Keep the URL that `gh pr create` prints as the PR reference.
