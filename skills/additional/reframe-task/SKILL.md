---
name: reframe-task
description: >
  Surface threshold concepts, cross-field analogies, raw primary materials, and verification checks before starting work in an unfamiliar or blind-spot domain—across research, engineering, writing, visualization, design, or game development. Use for "/reframe-task", "reframe with expert terms", "이 분야 전문 용어·개념부터 정리해줘", or "다른 분야에서는 이걸 어떻게 풀어?". NOT for project glossary conflicts (terminology), paper surveys (literature-research), or locking research hypotheses (research-framing).
disable-model-invocation: true
---

# Reframe Task

Before starting work in an unfamiliar field—or a familiar field where blind spots keep causing wasted loops—equip the user with the field's real conceptual vocabulary, failure modes, raw starting material, and objective verification checks, then rewrite the task with them.

Start directly from the user's raw inputs: files, code, drafts, screenshots, renders, clips, or plain-language felt symptoms (such as *"why does this look artificial?"* or *"why does this feel confusing?"*). Never require the user to know technical names upfront, and do not execute the rewritten task until the user confirms the frame.

## 0. Check local knowledge first and split ambiguous problems

Start by inspecting repository guidance (`AGENTS.md`, `CLAUDE.md`, `README.md`) and the actual directory tree (case-insensitively, while preserving exact on-disk casing) to locate any existing concept guide, field guide, glossary, or research log—never assume hardcoded paths like `docs/`. Separate **what is already documented or previously rejected** from **genuinely new gaps** so you build on the project's record instead of repeating discarded options.

If the user's description or symptom could point to two or three genuinely different problems, list each candidate before teaching vocabulary:

- the canonical field term that names it;
- the observable sign (in code, metrics, behavior, or the scene/artifact) that distinguishes it from the other candidates.

Select the most likely frame, state why in one line, and proceed under it so the user can redirect immediately if another candidate fits better.

## 1. Threshold concepts and failure modes (4–6)

Give **4 to 6 threshold concepts** ranked by how strongly each changes what gets designed, tested, built, or judged—never a flat 15-term encyclopedia. For each concept, provide:

1. **Plain meaning and term**: explain the intuition in one plain sentence in the user's language and pair it with the canonical field term (usually English).
2. **Maps to**: the exact piece of the user's artifact, workflow, or observed symptom it names.
3. **Failure mode without it**: the concrete mistake, regression, or visual/experiential flaw practitioners hit when they miss this concept.
4. **Verified primary anchor**: one real paper, standard, textbook, studio postmortem, or system that uses the term that way, with a verified link or exact citation.
5. **Levers and agent ask**: the concrete options and trade-offs it opens, plus one operational instruction the user can hand to an agent.

Place secondary background terms (at most 5–8) in a single compact keyword line at the end of this section so they stay searchable without crowding the core frame.

## 2. Cross-field structure mapping (2–3 neighboring fields)

Pick **2 or 3 neighboring fields** (engineering, science, architecture, cinematography, industrial design, acoustics, manufacturing QA, urbanism, psychology, etc.) that solved the same relational problem structure under different names. For each field, state:

- **What carries over**: the shared relational mechanism (not decorative metaphor);
- **Where the analogy breaks**: the boundary or negative analogy where importing the field's defaults causes cargo-cult failure;
- **Terms worth borrowing back**: 1–3 exact terms that transfer cleanly.

## 3. Top-practitioner lens

Deepen the task without making it bigger:

- **Rawest starting material**: the unfiltered artifact a top practitioner inspects first (raw logs, traces, reference photographs, unaltered renders, frame captures, or real user sessions) instead of pre-digested summaries.
- **Settled vs. contested**: separate established field consensus from active debate, open trade-offs, or dated heuristics so fluent terminology does not create false confidence (*epistemic trespassing*).
- **External oracle / grounding check**: one verification check outside both the user's gut feel and the model's opinion—either a **quantitative check** (reproducible test, benchmark, synthetic fault injection, frame/latency profile) or a **controlled observational check** (same-camera A/B comparison, static vs. moving check, blind unprompted user test, physical-scale/reference match).

## 4. Unmentioned blind spots (2–3)

Name 2 to 3 load-bearing constraints, confounders, or structural dependencies absent from the user's request that would quietly invalidate the work later.

## 5. Actionable handoff and automatic persistence

Always finish with a rewritten task prompt and one immediate first probe:

- **Rewritten prompt**: rewrite the user's task using the new vocabulary, raw starting material, and grounding check. Separate **reversible defaults** (ask the agent to prototype and recommend from observed results) from **hard-to-reverse commitments** (shared rules, data/save schemas, public interfaces, aesthetic/product direction—leave those choices for the user).
- **Immediate first probe**: end with **one concrete first check or probe** to run before reading any further, preventing analysis paralysis.

Decide automatically whether to persist a reusable one-page domain brief—do not make the user pick a mode flag:

- **Persist automatically** when the workspace is writable, the repository already has an unambiguous home for research notes or concepts (from `AGENTS.md`/`CLAUDE.md` or existing sibling files), and this session introduces a genuinely new domain, recurring failure area, or multi-session track worth reusing. Before writing, **mirror the repository's exact conventions**:
  - **Exact path & on-disk casing**: reuse existing directory names verbatim—never create a colliding casing variant (e.g., `docs/` beside `Docs/`, which silently diverges between case-insensitive macOS and case-sensitive Linux/Git).
  - **Hierarchy & filename pattern**: match sibling folder depth and naming style (`PascalCase.md`, `kebab-case.md`, `snake_case.md`, date prefixes like `YYYY-MM-DD-...`, or numbered files).
  - **Format, links & index**: match sibling headings/frontmatter and update the owning index (`README.md` or manifest) if siblings are registered there (or report the exact index line if repo rules restrict index edits). Report the exact saved path.
- **Stay in chat (read-only)** when the ask is a one-off unblock, runs in a read-only/non-project directory, or when target doc locations/conventions are missing or ambiguous. On a multi-session topic with no clear doc home yet, propose one concrete path matching the repo's casing and naming style instead of guessing.
- Respect any explicit user instruction to save to a named path or skip file writes.

See [worked examples and brief template](references/protocol-and-rubric.md) for both engineering and creative/interactive examples.

## Grounding and discipline

- Verify every link, system, paper, or studio reference you cite via live inspection or search before keeping it. Cut any citation you cannot verify; when offline, label memory-only references `[unverified]` explicitly rather than inventing links or claiming verification.
- Keep output crisp and free of filler, flattery, or boilerplate disclaimers.
- Respect neighboring boundaries: hand off disputed repository names to `terminology`, systematic paper/code sweeps to `literature-research`, hypothesis/threat/kill-criteria locking to `research-framing`, and broad requirement interviews to `interview`.

Read [sources](references/sources.md) when maintaining or attributing this package.
