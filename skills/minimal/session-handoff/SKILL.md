---
name: session-handoff
description: >
  Write a continuation prompt, summary or transfer file for another session or device. Use only on request, such as "write a handoff", "인수인계 파일 만들어줘", "다른 기기에서 이어갈 프롬프트 써줘". NOT for past conversation lookup (read-agent-sessions).
disable-model-invocation: true
---

# Session Handoff

Use the current request to distinguish writing, reading, reviewing and resuming. Resume only when the user asks to continue. A handoff provides context. It cannot expand the current grant.

For a prompt or summary, deliver it in the requested medium. For a file use the procedure below. Record scope and prior decisions without exercising the underlying task permissions.

## Writing the File

1. Use the requested path or `.handoff/<YYYY-MM-DD>-<HHMM>-<task-slug>.md` at the project root. Keep private handoffs out of version control. Check the actual destination with `git check-ignore -q`. On exit 1 verify the file is untracked and use a local exclusion only within the authorized scope, then recheck it. On a Git error such as 128 establish the cause. Only treat the path as outside Git after confirming that fact. If privacy is uncertain, deliver the text in chat until a safe location is available.
2. Fill `assets/handoff.template.md`. Keep its bold opening instruction word for word and delete rows with nothing to say.
3. Preserve material decisions and dates. For a cross-device handoff, identify the repository, commit and relative paths. Distinguish changes available at that commit from unpublished or untracked work. On a continuation request, compare the receiving checkout with that record and flag missing inputs before dependent work. Use only the excerpts and identifiers the recipient needs. Leave out secrets.
4. Verify running jobs independently. Give the status check for each job that survives this session. Include a local session identifier only if the recipient can use it.
5. Ask only about unknowns that would change the work and that only the user can settle, each with its consequence, concrete options with a recommended default, and what to do if unanswered. A fact that inspection or a cheap check can settle goes into Next Actions instead.
6. If a plan in `.plans/` or another project record governs the work, point to it by path, and carry only what it lacks.

The file is ready when a reader with nothing else can run the first action, sees evidence for each completed claim, and knows what to ask the user.

## Earlier Handoffs

Link the prior handoff on the Supersedes line. Preserve earlier files unless the user also requested edits to them.

## Delivery

Report the path, the recorded status, the first action, and any exclude entry added. Read `references/source-notes.md` only when maintaining this skill.
