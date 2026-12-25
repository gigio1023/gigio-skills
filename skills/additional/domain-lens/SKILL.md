---
name: domain-lens
description: >
  Surface threshold concepts, cross-field analogies, raw primary materials, and external oracles before starting work in an unfamiliar or blind-spot domain. Use for "/domain-lens", "reframe with expert terms", "이 분야 전문 용어·개념부터 정리해줘", or "다른 분야에서는 이걸 어떻게 풀어?". NOT for project glossary conflicts (terminology), paper surveys (literature-research), or locking research hypotheses (research-framing).
disable-model-invocation: true
---

# Domain Lens

Before starting work in an unfamiliar field—or a familiar field where blind spots keep causing wasted loops—equip the user with the field's real conceptual vocabulary, failure modes, raw starting material, and external verification oracle, then rewrite the task with them.

Start directly from the user's raw files, code, draft, or problem statement rather than a pre-digested summary. Do not execute the rewritten task until the user confirms the frame.

## 0. Split ambiguous problems first

If the user's description could refer to two or three genuinely different problems, list each candidate before teaching vocabulary:

- the canonical field term that names it;
- the observable sign that distinguishes it from the other candidates.

Select the most likely frame, state why in one line, and proceed under it so the user can redirect immediately if another candidate fits better.

## 1. Threshold concepts and failure modes (4–6)

Give **4 to 6 threshold concepts** ranked by how strongly each changes what gets designed, tested, or judged—never a flat 15-term encyclopedia. For each concept, provide:

1. **Term and plain definition**: canonical field spelling (usually English) plus a one-sentence plain definition in the user's language.
2. **Maps to**: the exact piece of the user's files, workflow, or symptom it names.
3. **Failure mode without it**: the concrete mistake or anti-pattern practitioners hit when they miss this concept.
4. **Verified primary anchor**: one real paper, standard, textbook, or system that uses the term that way, with a verified link or exact citation.
5. **What you can now ask an agent for**: one concrete, operational instruction unlocked by the term.

Place secondary background terms (at most 5–8) in a single compact keyword line at the end of this section so they stay searchable without crowding the core frame.

## 2. Cross-field structure mapping (2–3 neighboring fields)

Pick **2 or 3 neighboring fields** that solved the same relational problem structure under different names. For each field, state:

- **What carries over**: the shared relational mechanism (not surface jargon);
- **Where the analogy breaks**: the boundary or negative analogy where importing the field's defaults causes cargo-cult failure;
- **Terms worth borrowing back**: 1–3 exact terms that transfer cleanly.

## 3. Top-practitioner lens

Deepen the task without making it bigger:

- **Rawest starting material**: the unfiltered artifact a top practitioner inspects first instead of summaries or dashboards.
- **Settled vs. contested**: separate established field consensus from active debate, open trade-offs, or dated heuristics so fluent terminology does not create false confidence (*epistemic trespassing*).
- **External oracle**: one verification signal outside both the user's gut feel and the model's opinion that proves whether the result is right.

## 4. Unmentioned blind spots (2–3)

Name 2 to 3 load-bearing constraints, confounders, or failure modes absent from the user's request that would quietly invalidate the work later.

## 5. Actionable handoff (`quick` vs. `canon`)

Choose the output scope requested by the user (default to **`quick`**):

- **`quick` (default, read-only)**: Rewrite the user's task prompt using the new vocabulary, raw starting material, and external oracle. Separate choices an experiment or prototype can settle (ask the agent to prototype and recommend from observed results) from preference or product choices left to the user. End with **one immediate first probe** to run before reading any further, preventing analysis paralysis.
- **`canon` (only when asked to persist the frame for a new domain or multi-session track)**: Deliver the `quick` output and also write a reusable one-page domain brief to the path the user names (or propose `docs/domain-brief-<topic>.md`). Never create or modify repository files in `quick` mode.

See [worked example and brief template](references/protocol-and-rubric.md) for the target density and format.

## Grounding and discipline

- Verify every link, system, or paper you cite via live inspection or search before keeping it. Cut any citation you cannot verify; when offline, label memory-only references `[unverified]` explicitly rather than inventing links or claiming verification.
- Keep output crisp and free of filler, flattery, or boilerplate disclaimers.
- Respect neighboring boundaries: hand off disputed repository names to `terminology`, systematic paper/code sweeps to `literature-research`, hypothesis/threat/kill-criteria locking to `research-framing`, and broad requirement interviews to `interview`.

Read [sources](references/sources.md) when maintaining or attributing this package.
