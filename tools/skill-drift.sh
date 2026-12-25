#!/usr/bin/env bash
# Compare installed ~/.agents/skills/<name> Git tree IDs against .skill-lock.json.
# Exit 0 when every tracked skill matches its locked hash and no unmanaged copy sits in
# ~/.agents/skills or ~/.claude/skills; exit 1 on any drift or unmanaged skill.
set -euo pipefail

LOCK_FILE="${SKILL_LOCK_FILE:-$HOME/.agents/.skill-lock.json}"
SKILLS_ROOT="${SKILLS_ROOT:-$HOME/.agents/skills}"
CLAUDE_SKILLS_ROOT="${CLAUDE_SKILLS_ROOT:-$HOME/.claude/skills}"

if [[ ! -f "$LOCK_FILE" ]]; then
  echo "missing lock file: $LOCK_FILE" >&2
  exit 2
fi

status=0
scratch="$(mktemp -d)"
trap 'rm -rf "$scratch"' EXIT

git init -q --bare "$scratch/repo"
export GIT_DIR="$scratch/repo"
mkdir -p "$GIT_DIR/info"
printf '__pycache__/\n*.pyc\n.DS_Store\n' >"$GIT_DIR/info/exclude"

tree_id() (
  cd "$1"
  rm -f "$GIT_DIR/index"
  git --work-tree=. add -A .
  git write-tree
)

run_py() {
  if command -v uv >/dev/null 2>&1; then
    uv run --no-project python "$@"
  else
    python3 "$@"
  fi
}

while IFS=$'\t' read -r name want; do
  if [[ ! -d "$SKILLS_ROOT/$name" ]]; then
    echo "missing   $name"
    status=1
  else
    got="$(tree_id "$SKILLS_ROOT/$name")"
    if [[ "$got" != "$want" ]]; then
      echo "changed   $name (installed=$got lock=$want)"
      status=1
    fi
  fi
done < <(run_py - "$LOCK_FILE" <<'PY'
import json, sys
data = json.load(open(sys.argv[1], encoding="utf-8"))
for k, v in sorted(data.get("skills", {}).items()):
    h = v.get("skillFolderHash")
    if h:
        print(f"{k}\t{h}")
PY
)

while IFS= read -r name; do
  [[ -z "$name" ]] && continue
  if ! run_py - "$LOCK_FILE" "$name" <<'PY'
import json, sys
data = json.load(open(sys.argv[1], encoding="utf-8"))
sys.exit(0 if sys.argv[2] in data.get("skills", {}) else 1)
PY
  then
    echo "unmanaged $name"
    status=1
  fi
done < <(
  {
    [[ -d "$SKILLS_ROOT" ]] && ls -1 "$SKILLS_ROOT"
    [[ -d "$CLAUDE_SKILLS_ROOT" ]] && ls -1 "$CLAUDE_SKILLS_ROOT"
  } | sort -u
)

exit "$status"
