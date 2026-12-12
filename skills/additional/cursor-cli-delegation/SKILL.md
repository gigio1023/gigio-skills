---
name: cursor-cli-delegation
description: >
  Run an explicitly requested Cursor CLI delegation or resume its session for "ask Cursor to review", "run this with Cursor", "Cursor로 검토해줘" or "같은 Cursor 세션에서 이어서 해줘", NOT for model mentions, codex-delegate, zcode-cli or general orchestration with orchestrate-subagents.
---

# Cursor CLI delegation

Launch only when the user requests delegation to Cursor. A question about Cursor, installation or this skill grants no model run. Keep existing workspace boundaries, tool restrictions, costs and approval rules in force. Use the [native command reference](references/cursor-agent-cli.md) for executable selection, review and resumption.

Give the worker the outcome, relevant sources, permitted actions and required evidence. Omit `--model` unless the user supplied a model, in which case verify its exact ID against the active catalog. Planning and review run read-only. For authorized edits keep ordinary approvals and the configured sandbox. If a required approval cannot be obtained headlessly, use an authorized interactive channel or report the blocker. Editing does not grant blanket command approval, publication or deployment.

Check the actual files, source passages or observable results before accepting the answer. If the command stops, inspect the existing session and any partial writes before retrying. Return the result with relevant evidence and enough private session context for a follow-up. Do not include account data or session IDs in shared artifacts.

The direct CLI takes the returned session ID. An existing [acpx](https://github.com/openclaw/acpx) integration can queue related turns in a named session. A queue is useful when another turn is still active, but a shared name can route an unrelated task to the wrong context. For a requested comparison, check the adapter’s session scope and permission settings independently. Check whether the adapter actually selects Cursor, keeps read-only mode and resumes the intended session after interruption. Record which of these was observed. Keep the direct CLI path when switching would break any requirement or require unapproved setup.
