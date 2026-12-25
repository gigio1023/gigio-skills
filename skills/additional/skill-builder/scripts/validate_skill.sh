#!/usr/bin/env bash
# Entry point: prefer uv when available, fall back to system python3.
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
if [ -n "${SKILL_BUILDER_PYTHON:-}" ]; then
  if ! command -v "$SKILL_BUILDER_PYTHON" >/dev/null 2>&1; then
    echo "SETUP: SKILL_BUILDER_PYTHON ($SKILL_BUILDER_PYTHON) not found." >&2
    exit 2
  fi
  exec "$SKILL_BUILDER_PYTHON" "$here/validate_skill.py" "$@"
elif command -v uv >/dev/null 2>&1; then
  exec uv run --no-project --with PyYAML==6.0.3 python "$here/validate_skill.py" "$@"
elif command -v python3 >/dev/null 2>&1; then
  exec python3 "$here/validate_skill.py" "$@"
else
  echo "SETUP: uv or Python 3.10+ is required; select a Python interpreter with SKILL_BUILDER_PYTHON." >&2
  exit 2
fi
