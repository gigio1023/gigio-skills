#!/usr/bin/env bash
# Run local validator regression tests and validate this package.
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
export PYTHONDONTWRITEBYTECODE=1
if [ -n "${SKILL_BUILDER_PYTHON:-}" ]; then
  "$SKILL_BUILDER_PYTHON" "$here/test_validate_skill.py"
elif command -v uv >/dev/null 2>&1; then
  uv run --no-project --with PyYAML==6.0.3 python "$here/test_validate_skill.py"
elif command -v python3 >/dev/null 2>&1; then
  python3 "$here/test_validate_skill.py"
else
  echo "SETUP: uv or Python 3.10+ is required; select a Python interpreter with SKILL_BUILDER_PYTHON." >&2
  exit 2
fi
bash "$here/validate_skill.sh" "$(cd "$here/.." && pwd)"
