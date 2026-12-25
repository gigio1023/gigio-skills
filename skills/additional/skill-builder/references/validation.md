# Validator Contract

Run the helper; do not load it as model instructions. It requires `uv` (preferred, running an isolated `--no-project --with PyYAML==6.0.3` environment) or system Python 3.10+ with PyYAML (verified with 6.0.3). The Bash command delegates to the Python entry point via `uv` when available and falls back to `python3`.

From this skill's directory:

```bash
bash scripts/validate_skill.sh <path-to-target-package>
# Or invoke directly with uv (PEP 723 inline metadata):
uv run --no-project scripts/validate_skill.py <path-to-target-package>
```

`bash scripts/smoke_test.sh` tests the validator itself and then validates skill-builder; it does not check the target package.

Use `SKILL_BUILDER_PYTHON` to override interpreter selection and pin an existing Python environment. Both entry points take a package directory and an optional `--target` flag.

## Target profiles

- `portable` defaults to the [Agent Skills metadata rules](https://agentskills.io/specification) and compares implicit invocation across Claude Code and Codex.
- `claude-code` checks a [local Claude Code skill](https://code.claude.com/docs/en/skills#frontmatter-reference). Frontmatter is optional. The directory can supply the name and the body can supply discovery text. Tool lists and free-form metadata mappings are accepted. The folders `synced` and `anthropic-skills` are reserved outside plugins.
- `claude-api` applies the portable metadata checks plus [Claude API name and tag restrictions](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) and rejects [nonstandard upload fields](https://code.claude.com/docs/en/skills#using-skill-frontmatter-outside-claude-code).
- `codex` uses the portable checks, including [Codex invocation policy](https://learn.chatgpt.com/docs/build-skills#optional-metadata). It checks only `policy.allow_implicit_invocation` in `agents/openai.yaml`. The file and policy are optional.

Claude Code defaults `disable-model-invocation` to false. Codex defaults `allow_implicit_invocation` to true. To require explicit invocation on both hosts, set the former to true and the latter to false. A mismatch is advisory because hosts may intentionally differ. Confirm that the installed hosts can actually find the package before attributing a missed selection to the description.

## Errors

- Missing/unreadable SKILL.md, malformed UTF-8 or YAML, duplicate metadata keys.
- Invalid required field types, documented lengths, name syntax or directory identity; malformed standard optional metadata.
- Broken direct Markdown links from SKILL.md, or packaged links escaping the package. Parent-relative links inside the package are valid.
- Packaged symlinks that are broken or resolve outside the package.
- Invalid invocation flags or malformed Codex policy mappings in profiles that check them.

Errors return 1. Missing dependencies or invalid CLI use return 2. Otherwise return 0, even if advisories are printed.

## Advisories

- A SKILL.md file over 500 lines, a long reference without a contents map, native/unknown metadata, and experimental allowed-tools.
- Unfinished-looking markers or machine-specific paths in SKILL.md prose.
- Private-reasoning terminology in SKILL.md requiring human review; prohibitions also match.
- Missing code-span resources or links inside supporting Markdown: these may describe generated outputs, optional downloads, or a vendored source's layout. Inspect the context and fix actual execution defects; do not silently dismiss the warning or require every optional dependency just to validate a package.

There is no 8KB warning, token estimate, required Gotchas section, or rejection of intentional reference cross-links. Optional metadata is not itself an error.

## Coverage Limits

YAML uses PyYAML's safe loader and YAML 1.1 scalar resolution; quote values such as on/off or numeric-looking names when they must remain strings. Duplicate mapping keys are rejected as a local ambiguity check. YAML aliases are not executed. The checks cover the selected fields above. They do not emulate host discovery, plugin names, command aliases, or permission handling. Malformed YAML fails even if a particular host would ignore it.

The link checker inspects all packaged Markdown files outside fenced code and inline code spans. It recognizes ordinary inline links, reference definitions, and code-span paths beginning references/, scripts/, or assets/. Escaped paths, nested-parenthesis destinations, dynamic paths, other Markdown extensions, and links inside code examples need manual review. It does not check anchors or fetch external URLs. Empty directories and unreferenced assets are allowed.

No package script, template, hook, or downloaded content is executed by linting. Link existence does not prove resource quality or safe execution. Inspect commands, effects, dependencies, and target behavior separately.

The smoke suite checks that a Python-object YAML tag is rejected rather than constructed, then validates this package. It is ordinary software testing, not a model benchmark.
