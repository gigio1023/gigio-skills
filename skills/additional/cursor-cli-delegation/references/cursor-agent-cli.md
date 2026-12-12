# Cursor command selection and continuity

## Executable identity

Another product can own `agent`. Inspect the resolved executable and prefer the dedicated command. The following Bash function requires a Cursor-specific help banner. A version string alone says nothing about identity. If the banner has changed, verify the installed package before adapting the check.

```bash
resolve_cursor_cli() {
  local name binary help_text
  for name in cursor-agent agent; do
    binary="$(type -P "$name")" || continue
    help_text="$("$binary" --help 2>/dev/null)" || continue
    case "$help_text" in
      *"Start the Cursor Agent"*) printf '%s\n' "$binary"; return 0 ;;
    esac
  done
  return 1
}
cursor_cli="$(resolve_cursor_cli)" || { echo 'Cursor CLI not verified' >&2; exit 1; }
"$cursor_cli" --version
```

Check the installed help for each required option. Stop when the requested model, authentication or capability is missing. Installation, sign-in and model substitution each need their own grant.

## Read-only request

For a build whose help lists `ask` as read-only and `plan` as read-only planning, use the appropriate mode explicitly. In the intended workspace, a review can use the following invocation. Check the caller's constraints on file access, tools and network separately.

```bash
"$cursor_cli" --print --mode ask --output-format json "$task"
```

Capture the process exit, returned session ID and terminal result privately. Check that the tool reported the expected mode and workspace when available, and compare the workspace with its pre-run state. A session ID or process exit alone cannot establish completion.

## Follow-up

Verify that the saved ID is a nonempty string belonging to this workspace and task. Confirm no other continuation is active. For a related read-only follow-up, reapply the mode and any verified user-specified model. Require the returned ID to match and investigate a mismatch before acting on the answer.

```bash
"$cursor_cli" --print --mode ask --output-format json --resume "$session_id" "$follow_up"
```

Never substitute the latest session when an ID is missing. Start a new session only for independent work or an authorized restart.
