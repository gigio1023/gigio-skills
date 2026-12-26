---
name: reframe-task
description: >
  Map a field's sub-branches, core concepts, terminology, theories, failure modes, and optional lateral disciplines when reframing a task, entering a blind-spot domain, or unpacking what to consider ("이 분야 개념·용어·이론부터 정리", "뭘 고려해야 할지 모르겠어", "reframe-task"). NOT for project glossary conflicts (terminology), paper sweeps (literature-research), or locking research hypotheses (research-framing).
---

# Reframe Task

Help the user see the real conceptual landscape of a task—whether they are starting something new, dictating a rough idea casually, or stuck mid-work because they lack the field's vocabulary, sub-disciplines, theories, or mental models.

This skill works naturally anywhere in a prompt (beginning, middle, or end) and does not require slash-command syntax. Start directly from the user's raw inputs: rambling thoughts, files, code, drafts, screenshots, renders, clips, or plain-language felt symptoms (*"why does this look artificial?"*, *"why does this keep failing?"*). Never expect technical terms upfront.

## 0. Check local knowledge first and split ambiguous problems

Inspect repository guidance (`AGENTS.md`, `CLAUDE.md`, `README.md`) and the actual directory tree (case-insensitively, preserving exact on-disk casing) to locate any existing concept guide, field guide, glossary, or research log—never assume hardcoded paths like `docs/`. Separate **what is already documented or previously rejected** from **genuinely new gaps** so you build on the project's record instead of repeating discarded options.

If the user's description or symptom could point to two or three genuinely different problems, list each candidate before unpacking vocabulary—giving its **canonical field term** and the **observable sign** that separates it from the others. Pick the most likely frame, state why in one line, and continue under it so the user can redirect immediately.

## 1. Map the primary field first (branches, concepts, theories, failure modes)

Most blind spots live **inside the primary field itself**, not outside it. Start here as the main event:

- **Sub-branch topology**: Map the relevant sub-disciplines, branches, or schools of thought *within* the primary field. Mark which branches are central to the task, which are commonly overlooked blind spots inside the field, and which can wait.
- **Core concepts, terminology, theories, and philosophies**: Unpack the load-bearing ideas from those branches—scaling depth to the request (tight and surgical for a mid-task unblock; comprehensive and grouped by branch for a deep domain entry; no rigid fixed count). For each key concept, cover:
  1. **Plain intuition and canonical term**: one plain sentence in the user's language paired with the standard field spelling (usually English).
  2. **Maps to**: the exact part of the user's task, artifact, or symptom it illuminates.
  3. **Failure mode without it**: the concrete mistake, blind spot, or flaw practitioners hit when they miss it.
  4. **Verified primary anchor**: a real paper, standard, textbook, studio postmortem, or system using the term that way (with a verified link or citation).
  5. **Levers and actionable direction**: the design/method options and trade-offs it unlocks.

Fold secondary background terms into a compact keyword index line so they stay searchable without drowning the core map.

## 2. Pull in lateral fields only when genuinely illuminating (optional)

Do **not** force cross-field analogies on every task. Ask first: *Does this problem involve a hidden dimension, actor, constraint, or mechanism that the primary field alone ignores?*

- **If no—or if an outside analogy feels stretched—omit this section completely.** Depth inside the primary field beats decorative metaphors.
- **If yes**: Do not settle for a one-line simile. Mine that connected discipline's real **terminology, theories, philosophies, and methods** with the same rigor as Section 1, and explicitly state:
  - **Why this field connects** (the shared structure or missing dimension, not surface wording);
  - **What transfers cleanly** (concepts, theories, and operational levers);
  - **Where the transfer breaks** (the boundary or negative analogy where blindly importing defaults backfires).

## 3. Top-practitioner lens and blind spots

Deepen the work without bloating its scope:

- **Rawest starting material**: the unfiltered artifact a top practitioner inspects first (raw logs, traces, reference photos, viewport buffers, real sessions) rather than summaries.
- **Settled vs. contested**: separate field consensus from active debate, open trade-offs, or dated heuristics so fluent vocabulary never creates false confidence (*epistemic trespassing*).
- **Verification check / external oracle**: an objective check outside both the user's gut feel and the model's opinion—either **quantitative** (reproducible test, benchmark, synthetic injection, profiler) or **controlled observational** (locked-camera A/B, static vs. moving check, blind unprompted user test, real-world reference match).
- **Unmentioned blind spots**: surface the load-bearing constraints, confounders, or structural dependencies absent from the prompt.

## 4. Handoff, flow control, and automatic persistence

Match the next move to what the user actually asked for:

- **Framing-only or ambiguous/high-cost start**: Finish with a sharpened brief (separating **reversible defaults** to prototype from **hard-to-reverse commitments** left to the user) plus **one immediate first probe** to run before reading further, and wait for confirmation before irreversible or expensive execution.
- **Embedded inside a broader execution ask**: When the user included reframing as part of a larger request (e.g., *"reframe the concepts first, then investigate/draft/build X"*), present the frame concisely and carry it straight into the requested work—pausing only if a genuinely ambiguous fork or costly commitment requires a user decision.

Decide automatically whether to persist a reusable brief (no mode flags needed):

- **Persist automatically** when the workspace is writable, the repository has an unambiguous home for research notes or concepts (from `AGENTS.md`/`CLAUDE.md` or existing siblings), and this session opens a genuinely new domain, recurring failure area, or multi-session track. Mirror the repository's exact conventions before writing:
  - **Exact path & on-disk casing**: reuse existing directory names verbatim—never create a casing collision (e.g., `docs/` beside `Docs/`).
  - **Hierarchy & filename pattern**: match sibling depth and naming style (`PascalCase.md`, `kebab-case.md`, `snake_case.md`, date or numeric prefixes).
  - **Format, language & index**: match sibling headings/frontmatter/language and update the owning index (`README.md` or manifest) when siblings are registered there (or report the exact index line if repo rules restrict index edits). Report the saved path.
- **Stay in chat (read-only)** for one-off unblocks, read-only/non-project workspaces, or when doc locations/conventions are missing or ambiguous (propose one convention-matched path on a multi-session topic instead of guessing). Respect explicit user save/no-write instructions.

See [worked examples and brief template](references/protocol-and-rubric.md) for both primary-field-only and genuine-lateral-field examples.

## Grounding and discipline

- Verify every link, system, paper, or studio reference via live inspection or search before keeping it. Cut unverified citations; when offline, label memory-only references `[unverified]` explicitly instead of inventing links.
- Keep prose crisp and free of filler, flattery, or boilerplate.
- Respect neighboring boundaries: hand off disputed repository names to `terminology`, systematic paper/code sweeps to `literature-research`, hypothesis/threat/kill-criteria locking to `research-framing`, and broad requirement interviews to `interview`.

Read [sources](references/sources.md) when maintaining or attributing this package.
