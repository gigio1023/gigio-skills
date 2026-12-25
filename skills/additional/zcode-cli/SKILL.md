---
name: zcode-cli
description: >
  Run a task with the official ZCode Agent CLI or resume its exact session, verify the selected model and check the result for "use ZCode", "resume my ZCode session", "ZCode로 실행해줘" or "같은 ZCode 세션에서 이어서 해줘", NOT for reading another agent's history with read-agent-sessions or choosing a delegate with orchestrate-subagents.
disable-model-invocation: true
---

# ZCode CLI

Use the official ZCode Agent CLI through the user's configured `zcode` command. Run a task when the user has requested or authorized ZCode execution. A request for advice, an audit or a ready-to-paste prompt alone does not start a model job. Keep an existing session with its original client. Never pass another client's session ID to ZCode.

Read the [CLI contract](references/cli-contract.md) for command discovery, model checks, automation and recovery. Check the actual executable and its local help. A configured entry point can add options that the bundled Node CLI does not parse. Use the local guide named by the command, when present, for provider selection and current limits. Honor the user's model and effort choices. Do not switch models, accounts or providers when a request fails.

## Full-access workflow

Use **`--mode yolo` for every ordinary task** in the full-access workflow, including analysis, review and edits. The user's configured local guide can establish that preference for future calls. Do not ask again for each task. Do not switch to another permission mode based on the task type. Do not add a tool denylist by default. An explicit mode or restriction in the current request takes precedence. Keep the task within the authorized workspace and scope. Full access allows file changes and shell commands without an approval prompt.

For a single authorized task in that workflow, pass one quoted prompt and the intended workspace. `TASK` contains the user's task, and `WORKSPACE` is its absolute directory.

```bash
zcode --cwd "${WORKSPACE:?}" --mode yolo --output-format json -p "${TASK:?}"
```

## Model and effort

Follow the local guide. When it specifies GLM-5.4 only, require the selected provider's exact GLM-5.4 model ID. Use `max` for ordinary work, including design, implementation, debugging and review. Reserve `high` for a narrow task with an immediate check, such as a format conversion. Use `--effort high` only if the configured command supports it. A rate limit is never a reason to lower effort or change the model. On other hosts, keep their configured defaults.

When the command offers `--check`, verify the active provider, model, effort and mode. A local configuration check does not prove a live response.

## Capacity and completion

When available, use `zcode --limits` before dispatching multiple tasks. The command's own admission decision is authoritative. Submit only work that fits. When the configured command reports a busy slot before launch, keep running work intact and return a single ready-to-paste prompt with the workspace, provider, expected result and verification criteria. Do not enqueue retries, start a parallel copy or silently change the billing route. Spell out whether a task was sent.

For a follow-up, use the original workspace, provider, storage and exact returned session ID. Verify the saved model and effort, then resume once. Never turn a failed resume into a new task. Keep session IDs private.

Check the final response and actual result, including any requested files and tests. A tool can fail even when the CLI exits successfully. Separate verified changes from outstanding work, and report any runtime selection the CLI could not confirm.
