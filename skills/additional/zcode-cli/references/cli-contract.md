# ZCode runtime selection

## Command discovery

Use the configured command first. The [official Agent CLI](https://github.com/zai-org/ZCode/tree/main/apps/zcode-cli) is available as part of the Desktop runtime or a standalone distribution. The top-level distribution also provides a Web entry point. An Agent bundle can lack that feature.

```bash
if binary="$(type -P zcode)" || binary="$(type -P zcode-glm)"; then
  zcode_cmd=("$binary")
elif test -x "$HOME/.local/bin/zcode"; then
  zcode_cmd=("$HOME/.local/bin/zcode")
elif test -x "$HOME/.local/bin/zcode-glm"; then
  zcode_cmd=("$HOME/.local/bin/zcode-glm")
else
  resources=/Applications/ZCode.app/Contents/Resources
  entry="$resources/glm/zcode.cjs"
  catalog="$resources/config/provider/zcode-builtin.json"
  if ! test -r "$entry" || ! test -r "$catalog" || ! command -v node >/dev/null; then
    echo 'ZCode CLI or Desktop bundle unavailable' >&2
    exit 1
  fi
  zcode_cmd=(env "ZCODE_BUILTIN_PROVIDER_CONFIG_FILE=$catalog" node "$entry")
fi
"${zcode_cmd[@]}" --help
"${zcode_cmd[@]}" doctor --json
```

These checks inspect the packaging. Before sending work, identify the configured provider and working directory. Do not run a raw bundle to skip a busy slot or a profile error. The bundled CLI may need the built-in catalog and a separate personal profile. The active shell and a background process can resolve different paths. [Packaging guide](https://github.com/zai-org/ZCode/blob/main/apps/zcode-cli/docs/usage/01-quickstart.md)

## Supplied API keys

A Coding Plan key, a standard API key and account sign-in can use different quotas. When setup is requested, use the selected [provider connection](https://zcode.z.ai/en/docs/configuration). Prefer a configured credential source or the supported local UI. Keep credentials, full profiles and authentication headers out of commands, prompts and shared diagnostics.

For the Node bundle, the personal profile and built-in catalog are separate. `ZCODE_PERSONAL_PROVIDER_CONFIG_FILE` can override the Desktop selection. Both Anthropic Messages and OpenAI Chat Completions are supported. Confirm the provider's exact model ID, API format and supported levels in the [configuration guide](https://github.com/zai-org/ZCode/blob/main/apps/zcode-cli/docs/usage/03-config.md). The same model may have a different ID on each service. Never copy a session across services to escape a quota.

## Model selection

Check the active profile's `defaultModelSelection` fields `providerId`, `modelId` and `options.reasoningLevel` against the enabled catalog. Prefer the runtime's resolved selection. The catalog can change independently of the executable. Distinguish its context window from the output allowance, minute rate limits and the billing quota.

Only use `--check`, `--limits`, `--effort` and `--provider` if documented by the selected command. They can be local extensions. A saved session can retain an older selection. A smoke test that sends a request requires an authorized account and consumes usage.

## Permissions and results

The [permission mode](https://github.com/zai-org/ZCode/blob/main/apps/zcode-cli/docs/usage/05-permissions.md) and the model's reasoning level are independent. Follow the user's full-access preference with `--mode yolo` throughout a trusted workflow. Other native modes remain available when the user requests them. Preserve explicit restrictions. For a strictly read-only request, establish an appropriate host boundary. The CLI alone does not guarantee isolation.

- Use `-p` for one assignment and `--target` only for a requested ongoing goal. They are mutually exclusive. A background task can keep the CLI running. Check the process and observed work before considering another launch.
- For automation, use `--output-format json` or `--output-format stream-json` when supported. Check the exit code, nonempty `response`, returned `sessionId` and final `result` in a stream. Inspect the tool results and artifacts independently. A denied write can coexist with a normal final response and exit code zero. Read an existing file before editing it.
- Use `--resume` with an exact ID in the same directory and data store. When the launcher supports a local check, verify the saved selection before sending a follow-up. Compare the returned ID as well. Avoid shortcuts that choose the most recent session when tasks overlap.
- A busy response before admission means no work was sent. A later timeout or API error may follow partial work. Preserve the current output, report the last confirmed action and wait for a suitable slot before an authorized continuation. A token reminder is informational. Do not implement another automatic queue or guess a provider's TPM from its context window.

[CLI options](https://github.com/zai-org/ZCode/blob/main/apps/zcode-cli/docs/usage/02-cli-reference.md) and [automation behavior](https://github.com/zai-org/ZCode/blob/main/apps/zcode-cli/docs/usage/13-automation.md) describe upstream behavior. Check the installed build before relying on a flag.
