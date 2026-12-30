#!/bin/sh
# Save the working tree, uncommitted and untracked files included, as one commit at
# refs/handoff/<name>. The branch, the index and the files stay as they are.
# Run it inside the repository, on either machine:
#   sh snapshot.sh <name>
#   ssh <host> 'cd <repo> && sh -s -- <name>' < snapshot.sh
set -eu
name=${1:?usage: snapshot.sh <name>}
ref=refs/handoff/$name
git check-ref-format "$ref" || { echo "not a valid name: $name" >&2; exit 2; }
cd "$(git rev-parse --show-toplevel)"
if git rev-parse -q --verify "$ref" >/dev/null; then echo "$ref already exists; choose another name" >&2; exit 1; fi
if [ -n "$(git ls-files -u)" ]; then echo "unresolved merge conflicts; finish or abort the merge first" >&2; exit 1; fi

index=$(git rev-parse --git-path index)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
# -p keeps the index timestamp, which Git needs to notice files changed in the same second.
[ ! -f "$index" ] || cp -p "$index" "$tmp/index"
export GIT_INDEX_FILE="$tmp/index"
[ -n "$(git config user.email || true)" ] || export GIT_AUTHOR_NAME=handoff GIT_AUTHOR_EMAIL=handoff@localhost GIT_COMMITTER_NAME=handoff GIT_COMMITTER_EMAIL=handoff@localhost

# Changes to files named like credentials stay on this machine. The committed version, if any, still travels.
set -- '**/.env*' '**/*.pem' '**/*.key' '**/id_rsa*' '**/id_ed25519*' '**/.npmrc' '**/.netrc' '**/*.tfvars' '**/.ssh/**' '**/.aws/**'
for p in "$@"; do shift; set -- "$@" ":(exclude,glob)$p"; done
git add -A -- . "$@"
for p in "$@"; do shift; set -- "$@" ":(glob)${p#*)}"; done
staged=$(git diff --cached --name-only HEAD -- "$@")
git reset -q HEAD -- "$@"

commit=$(git commit-tree "$(git write-tree)" -p HEAD -m "handoff: $name")
git update-ref "$ref" "$commit" ""
echo "saved $ref $commit"
echo "changes on top of $(git rev-parse --short HEAD):"
git diff --name-status HEAD "$commit"
left=$({ printf '%s\n' "$staged"; git diff --name-only; git ls-files --others --exclude-standard; } | sed '/^$/d' | sort -u)
[ -z "$left" ] || printf 'left on this machine:\n%s\n' "$left"
