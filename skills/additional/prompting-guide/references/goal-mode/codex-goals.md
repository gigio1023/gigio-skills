# Codex goals

Check the active host for its goal controls and supported limits. For a draft, return an objective that includes the end state, constraints, decisive check and legitimate stop conditions. Keep details in an accessible file only when needed.

```text
Deliver <result>. Preserve <constraints>. Verify <condition> using <check> and report <observed signal>. Pause if <approval boundary, resource limit or unresolved choice>.
```

When translating from Claude Code, retain the requested evidence in the final report and keep all approval and resource limits. A host action or usage budget must be supported explicitly. Never infer a numeric budget from a phrase like “keep working.”

Only an explicit activation request authorizes a change. Inspect the active objective first. If changing it would replace unrelated work, resolve that conflict before acting. Use the supported goal controls and read back the resulting objective and state. If no control is available, return the draft and state that activation remains unconfirmed.
