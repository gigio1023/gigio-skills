# Code navigation

For read-only research, scripted inspection or an edit, start with the relevant entry point or changed paths. Locate definitions and call sites with project search. When `ast-grep outline --help` confirms support, inspect exports with `ast-grep outline --items exports -- path/to/package` or declarations and direct members with `ast-grep outline --items all --json -- path/to/file.py`. Fall back to the editor's symbol index or source search without installing a dependency.

From the checkout root, this Bash example covers tracked changes against HEAD. Select a different base or index comparison when appropriate. Inspect untracked files separately only within scope.

```bash
set -o pipefail
git diff --name-only -z --diff-filter=d HEAD -- |
  while IFS= read -r -d '' path; do
    [[ -f "$path" && ! -L "$path" ]] || continue
    ast-grep outline --items all --json -- "$path" || exit 1
  done
```

Each file produces its own JSON value. Empty input runs no outline command. Read the matching source ranges and check imports, aliases, registry entries and runtime configuration before connecting names across modules. A missing static caller alone cannot establish that a path is unused.
