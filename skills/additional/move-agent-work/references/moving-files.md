# Moving files and starting a session

Read this for the route that works with every harness. The commands were run on 2026-12-30 between two checkouts over a local OpenSSH server, on macOS with Git, openrsync and tmux 3.8a. Set the names first:

```bash
host=<ssh-alias>        # an entry in ~/.ssh/config
repo=<path-on-host>     # the checkout on the host, such as git/app
name=<short-name>       # one name per move, such as fix-login
skill=<path-to-this-package>
```

## Up

Save the working tree. The script leaves the branch, the index and the files alone, keeps changes to credential-named files on this machine, and prints both lists. Read them before pushing, because a secret in an ordinary file name is included.

```bash
sh "$skill/scripts/snapshot.sh" "$name-sent"
git push "$host:$repo" "refs/handoff/$name-sent:refs/heads/handoff/$name"
ssh "$host" "cd $repo && git worktree add ../$(basename "$repo")-$name handoff/$name"
```

This needs no GitHub access on the host. When the host has no checkout yet, clone the repository there first, or run `git init` in an empty folder on the host and push to it.

Copy the handoff file into the new worktree and keep it out of commits:

```bash
work=$(dirname "$repo")/$(basename "$repo")-$name
ssh "$host" "cd $work && mkdir -p .handoff && echo '.handoff/' >> \"\$(git rev-parse --git-path info/exclude)\""
scp <handoff-file> "$host:$work/.handoff/$name.md"
```

## Start a session that outlives SSH

```bash
ssh "$host" "\$SHELL -lc 'tmux new-session -d -s $name -c $work'"
ssh "$host" "\$SHELL -lc 'tmux send-keys -t \"=$name:\" \"<harness command> \\\"Read .handoff/$name.md and continue from its next actions.\\\"\" Enter'"
ssh "$host" "\$SHELL -lc 'tmux capture-pane -p -t \"=$name:\"'"
ssh -t "$host" "\$SHELL -lc 'tmux attach -t \"=$name\"'"      # for the user, in their own terminal
```

- Keep long instructions in the handoff file. The prompt then stays one plain line, which avoids quoting through two shells.
- The login shell matters: over plain `ssh <host> <command>`, tools installed by Homebrew, npm or a version manager are often not found.
- `=name` asks tmux for an exact match. Quote it, because zsh reads an unquoted `=name` as a command lookup and fails. A pane target also needs the trailing colon, as in `"=name:"`.
- Read the screen after a few seconds. In a folder they had not seen, Claude Code, Codex and Copilot CLI each stopped at a trust question, and Codex and Claude Code asked about the main repository, not only the worktree. The Cursor CLI waited for sign-in.
- tmux survives a lost connection and not a reboot. On Linux, systemd may also end user processes at logout. See `KillUserProcesses` and lingering in the pages below.

## Down

Save the host's working tree with the same script, then fetch it:

```bash
ssh "$host" "cd $work && sh -s -- $name-back" < "$skill/scripts/snapshot.sh"
git fetch "$host:$repo" "refs/handoff/$name-back:refs/handoff/$name-back"
git log --oneline "refs/handoff/$name-sent..refs/handoff/$name-back"
git diff --stat "refs/handoff/$name-sent" "refs/handoff/$name-back"
```

Apply only what the host changed, on top of the local files as they are now:

```bash
patch=$(mktemp)
git diff --binary "refs/handoff/$name-sent" "refs/handoff/$name-back" > "$patch"
git apply --check "$patch" && git apply "$patch"
```

`--check` refuses the whole patch when local files changed in the same place, and nothing is modified. Use a worktree then, and also for work that began on the host and has no `-sent` snapshot. It keeps the host's commits too:

```bash
git worktree add -b "handoff/$name" "../$(basename "$PWD")-$name" "refs/handoff/$name-back"
```

## Data that git ignores

Always look at a dry run first, in either direction. `>f+++++++` is a new file. Any other `>f` line replaces a file that already exists at the destination.

```bash
rsync -an --itemize-changes "$host:$work/results/" results/
rsync -a --ignore-existing "$host:$work/results/" results/                      # only new files
rsync -a --backup --suffix=.before-pull "$host:$work/results/" results/         # replace, keep the old copy
```

`--update` picks the newer timestamp, so when both sides changed a file it drops one version without a warning. Leave `--delete` out.

## Cleaning up

After the user confirms the work arrived, remove the worktree and the handoff refs on both sides with `git worktree remove <path>`, `git branch -D handoff/<name>` and `git update-ref -d refs/handoff/<name>-sent`. Git refuses to remove a worktree that still has changes. Look at them instead of adding `--force`.

## Official pages for the tools

| Question | Page |
| --- | --- |
| Host aliases, jump hosts, one shared connection, keepalive | [ssh_config](https://man.openbsd.org/ssh_config) |
| Using the laptop's Git key on the host without copying it | [SSH agent forwarding](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/using-ssh-agent-forwarding), for trusted hosts only |
| SSH between machines without open ports | [Tailscale SSH](https://tailscale.com/docs/features/tailscale-ssh) |
| Sessions, windows, targets, keys | [tmux getting started](https://github.com/tmux/tmux/wiki/Getting-Started), [tmux manual](https://man.openbsd.org/tmux) |
| Processes ended at logout on Linux | [logind.conf](https://www.freedesktop.org/software/systemd/man/latest/logind.conf.html), [loginctl enable-linger](https://www.freedesktop.org/software/systemd/man/latest/loginctl.html) |
| Several checkouts of one repository | [git worktree](https://git-scm.com/docs/git-worktree) |
| Moving a repository as one file when SSH is not possible | [git bundle](https://git-scm.com/docs/git-bundle) |
| Copy options and what the dry-run letters mean | [rsync manual](https://download.samba.org/pub/rsync/rsync.1) |
| Keeping two folders in sync continuously | [Mutagen](https://mutagen.io/documentation/synchronization) |
| An unstable or roaming connection | [Mosh](https://mosh.org/) |
| Editing on the host from an editor | [VS Code Remote SSH](https://code.visualstudio.com/docs/remote/ssh) |
| The same tools on both machines | [Development Containers](https://containers.dev/) |
