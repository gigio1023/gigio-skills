# ZCode runtime selection

## Command discovery

Inspect the resolved command first. On macOS a Desktop bundle may provide a Node entry point without adding a command to PATH. This Bash example checks only local help.

```bash
if binary="$(type -P zcode)"; then
  zcode_cmd=("$binary")
elif test -f /Applications/ZCode.app/Contents/Resources/glm/zcode.cjs && command -v node >/dev/null; then
  zcode_cmd=(node /Applications/ZCode.app/Contents/Resources/glm/zcode.cjs)
else
  echo 'ZCode CLI not found' >&2
  exit 1
fi
"${zcode_cmd[@]}" --help
```

Match the identity, options and defaults to the installed build. If packaging or setup fails, consult [ZCode's official repository](https://github.com/zai-org/ZCode) for that release. For usage limits check the [provider's plan overview](https://docs.z.ai/devpack/overview) and the applicable account plan. Do not copy local provider profiles or credentials into commands, shared diagnostics or prompts.

## Session and permission checks

- Confirm the intended workspace, session, provider, model ID and supported reasoning options through the installed UI or protocol. If changing the model, verify the effort again afterward. Distinguish a catalog listing from a session readback.
- For a build whose help exposes `--mode plan`, verify that its permitted tools satisfy the request before using it for inspection. The mode is a permission setting, independent of reasoning effort. Use a restricted host boundary when necessary. If a read-only run cannot be enforced, stop.
- A headless prompt can have broader default permissions than interactive use. Pass an explicit mode. Use an interactive channel when edits require approval. A prompt containing a slash command may be interpreted as ordinary text.
- When the build supports `--resume`, supply the saved session ID with the original workspace. Verify the ID and selection on return. Avoid a shortcut that picks the latest session.
- Report a successful call only after the expected response arrives. For an edit, inspect the affected files and verify behavior. If resumption failed, do not turn the follow-up into an independent model call without authorization.
