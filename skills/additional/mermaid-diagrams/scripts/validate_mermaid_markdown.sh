#!/usr/bin/env bash
set -euo pipefail

if [[ $# -lt 1 ]]; then
  echo "Usage: $(basename "$0") <markdown-file>" >&2
  exit 2
fi

md_file="$1"
if [[ ! -f "$md_file" ]]; then
  echo "MERMAID_VALIDATE_FAIL reason=file_not_found path=$md_file" >&2
  exit 2
fi

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
tmp_dir="$(mktemp -d)"
trap 'rm -rf "$tmp_dir"' EXIT
awk -v dir="$tmp_dir" -f "$script_dir/mermaid_blocks.awk" < "$md_file" > "$tmp_dir/blocks"

block_count="$(awk 'END { print NR }' "$tmp_dir/blocks")"
if [[ $block_count -eq 0 ]]; then
  echo "MERMAID_VALIDATE_OK blocks=0 rendered=0 note=no_mermaid_block"
  exit 0
fi

if [[ -n ${MERMAID_CLI:-} ]]; then
  renderer=("$MERMAID_CLI")
else
  renderer=(npx -y "@mermaid-js/mermaid-cli@${MERMAID_CLI_VERSION:-12.0.0}")
fi
cli_version="$("${renderer[@]}" --version </dev/null)"
rendered=0
while read -r block line; do
  output="$tmp_dir/$block.svg"
  if ! "${renderer[@]}" -i "$tmp_dir/$block.mmd" -o "$output" -q </dev/null; then
    echo "MERMAID_VALIDATE_FAIL block=$block line=$line reason=renderer_error" >&2
  elif [[ ! -s "$output" ]] || ! grep -Eq '<svg[[:space:]>]' "$output"; then
    echo "MERMAID_VALIDATE_FAIL block=$block line=$line reason=missing_svg" >&2
  else
    rendered=$((rendered + 1))
  fi
done < "$tmp_dir/blocks"

if [[ $rendered -ne $block_count ]]; then
  echo "MERMAID_VALIDATE_FAIL blocks=$block_count rendered=$rendered cli=$cli_version" >&2
  exit 1
fi
echo "MERMAID_VALIDATE_OK blocks=$block_count rendered=$rendered cli=$cli_version"
