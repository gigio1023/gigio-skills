---
name: zcode-cli
description: >
  Find the installed ZCode CLI and run or resume an explicitly requested task with verified session settings for "use ZCode", "resume my ZCode session", "ZCode로 실행해줘" or "같은 ZCode 세션에서 이어서 해줘", NOT for general delegation with orchestrate-subagents, codex-delegate or cursor-cli-delegation.
---

# ZCode CLI

Only a request to use ZCode authorizes a run. Discussing its capabilities or configuration does not authorize sending a prompt, starting a paid job, changing defaults or signing in. Check the [installed command and mode](references/cli-contract.md) first.

For a continuation, inspect the requested session in its original workspace before considering the current defaults. A default can change while an older session retains its selection. For a new task, use the host selection unless the user specifies a model or effort. Check requested values against the enabled catalog, then read the actual session selection after any change. If a requested value is unavailable, report the mismatch. A newly listed model is a comparison candidate, never a reason to change defaults.

Select permissions explicitly for each run. Do not accept unattended defaults on a read-only task or escalate automatically after denial. Keep unrelated sessions independent and avoid concurrent continuations. After interruption, inspect existing work and any active process before sending a second request.

Verify the outcome against the user's task and report the settings actually observed, distinguishing configuration from a completed model response. Keep session identifiers private and preserve the exact returned ID for related follow-ups. State which settings the runtime did not expose.
