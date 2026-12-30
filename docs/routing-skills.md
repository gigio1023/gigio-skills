# Delegation and model selection

[orchestrate-subagents](../skills/minimal/orchestrate-subagents/) helps the lead decide what to delegate and whether the returned evidence is sufficient. The host supplies model and effort defaults. The pack retired its model assignment table on [2026-12-12](migration.md#install-sets-and-merged-skills-on-2026-12-12).

## Responsibility by decision

| Decision | Owner |
| --- | --- |
| Which parts can proceed independently and which decisions stay with the lead? | `orchestrate-subagents` |
| What context, permissions, output, and verification does a worker need? | `orchestrate-subagents` |
| How does a lead session keep a standing coordinator role across many child sessions? | [coordinator](../skills/additional/coordinator/) when installed |
| Which models and effort settings are available? | Active host and its configuration |
| How does a separate Codex run start or resume? | [codex-delegate](../skills/additional/codex-delegate/) when installed |
| How does a separate Claude Code run on another account or provider start or resume? | [claude-delegate](../skills/additional/claude-delegate/) when installed |
| Which findings from independent reviews hold up? | [review-panel](../skills/additional/review-panel/) when installed |

## Explicit and inherited settings

Honor an explicit model or effort choice within the host's supported settings. If a required option is unavailable, report the constraint before substituting. Leave unspecified options unset so the host can resolve them. Do not change saved settings to launch one worker.

A request, a configured default, and an observed runtime value are different evidence. If the host only confirms that a worker started, record the launch and leave its actual model unconfirmed. Check the returned result against the original task and supporting artifacts regardless of the model used.

## Example

For a comparison of two evaluation methods, one worker can inspect the scoring code while another checks examples where the methods disagree. Give both the same revision and case identifiers. The lead checks whether they compared the same outputs, reconciles conflicting findings, and states which questions remain open.
