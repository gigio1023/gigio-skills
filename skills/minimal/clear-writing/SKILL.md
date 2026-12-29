---
name: clear-writing
description: >-
  Write, revise, or review documents, long-form essays, PR/issue prose, and messages in Korean or English. Use for "revise this doc", "deslop this", "글 다듬어줘", "장문 써줘", or "AI 티 빼줘" (English prompt coaching is opt-in). NOT for measurements (results-report), Notion layout (write-notion), or paper sections (paper-writing).
---

# Clear Writing

Start with what the reader needs to do. By default, write for a colleague who knows the field but missed the discussion. The current request, medium and governing template take precedence over the [writing profile](references/writing-profile.md). Preserve another author's voice unless asked to change it. See [authoring and revision](references/authoring-and-revision.md) for scope, sources, briefing another drafter and voice.

## Diagnose before editing

Read through the five lenses in order. Fix an earlier failure before moving down, because restructuring discards later sentence edits. Report a finding only when you can name what the reader would misunderstand or do wrong; otherwise mark the lens passed. For the named concepts behind these lenses, see [report design concepts](references/report-design-concepts.md).

| Lens | Pass question | Repair |
| --- | --- | --- |
| Thesis | From the first screen alone, can a cold reader state the governing claim and any ask? | Anchor to the document the reader already knows; restructure around one thesis and two to four claims |
| Shared knowledge | Would this reader recognize every term, label and column head, and is each work event explained where it appears? | Use the field's own term, one name per concept, never a coined or easier substitute; define it once if needed and explain work events right after the summary |
| Evidence | Does wording match evidence strength, and does every number carry its unit, denominator and comparison? | Separate observation, inference, proposal and decision; complete the comparison or move unmeasured items out |
| Load | Must the reader look in two places, parse prose inside a table cell or read the same numbers twice? | Keep values in tables and causes in prose; join split attention and cut repeated numbers |
| Sentence | Are actor, action, referent, polarity and field terminology unmistakable? | Restore actor and predicate, simplify double negation and keep established English field terms |

## Choose the weight

- **Message or thread reply.** Name the act first: share, review invitation, favor or decision request. Only a decision the reader owns carries a question and your proposal; an invitation leaves what to review open, and a favor gives its reason before the ask. Match recent examples from the channel or, for an outside recipient, from that community; see [message](references/document-forms.md#message). For Slack in the user's own voice, use `gigio-slack` when installed.
- **Local correction.** Apply the Sentence lens only, adding the Evidence lens whenever the edit touches a number, negation or modal verb.
- **Ordinary document** (PR body, issue, design note or review). Settle the Thesis and Shared knowledge lenses before drafting, then check all five once. Reviews rank findings by consequence and leave the original untouched unless edits are requested.
- **Standalone report or proposal.** Settle the thesis and supporting claims before writing prose; when the evidence supports several, commit to the strongest and name the runner-up in one line. Draft in one pass with one author voice, then run one fresh-context [cold reader check](references/cold-reader.md) using only the draft and reader role. Resolve findings by cutting process, repetition and side results, never the definition, mechanism or figure the thesis needs. After two rejections for the same reason, rebuild from the thesis instead of patching. Stop when no remaining finding would change what the reader does or believes.
- **Long-form essay, guide or deep narrative.** Keep connected prose rather than flattening into bullet lists; advance one evolving question across sections, ground abstractions in concrete cases first, vary cadence and end when the argument lands; see [long-form craft](references/long-form-craft.md) and [document forms](references/document-forms.md#long-form-prose-essays-guides-and-deep-reports).

## Document purpose and first screen

Pick one primary reader and their first question before drafting, using [document forms](references/document-forms.md) for the shape. Put the section's claim in the first line beneath each heading.

| Reader's question | Form | First screen | What follows |
| --- | --- | --- | --- |
| What happened, and why? | Evaluation results | Difference from a named baseline, its cause and what changes next | How the test was built, evidence and limits |
| Does the direction hold? | Interim research report | What was tried and how, the problem it exposed and the proposed change | Causal experiment chain, status, limits and open items |
| What did we decide? | Meeting minutes | Decisions, actions and open questions | Reasons and relevant discussion |
| Which rule applies? | Standard | Scope and requirement | Boundary cases, exceptions and rationale |
| What do I do now? | Operating instructions | Starting condition and first action | Steps, checks and failure handling |
| Which differences matter? | Comparative review | Criteria and key differences | Comparable evidence and gaps |
| What is due when? | Plan | Goal, completion criteria and next step | Dependencies, schedule and open decisions |
| Why are you telling me? | Message | The news, invitation or request itself | Reason and link |

For an index, explanation, incident record or personal essay, enter where readers expect and omit conclusions the source never made. When readers still stall or misread, diagnose the specific defect in [document patterns](references/document-patterns.md), [measurements](references/measurements.md) or [worked examples](references/synthetic-examples.md).

## Language, fidelity and delivery

- **Korean and English prose.** For Korean, see [Korean writing](references/korean-writing.md), [correction cases](references/correction-cases.md), [public technical passages](references/exemplar-passages.md) and (only for a specific pattern) [pattern evidence](references/korean-pattern-evidence.md). For English, see [English clarity](references/english-clarity.md); offer [English prompt coaching](references/english-clarity.md#english-prompt-coaching) only on explicit request or standing instruction. For other languages or translation, see [multilingual writing](references/multilingual-writing.md). For “deslop this” or “AI 티 빼줘”, use [generic sentence tests](references/authoring-and-revision.md#test-generic-sentences).
- **Source comparison.** Verify actors, actions, negation, modality, timing, conditions, quantities, attribution and decision status against the source; use [source tracing](references/source-tracing.md) when an edit could shift interpretation or when asked. Check arithmetic with tools and preserve exact quotations, code and identifiers.
- **Academic manuscripts (`.tex` / papers).** When editing `.tex` or academic paper prose, preserve threat-model bounds, statistical qualifiers, denominators and adverse or null findings. Direct the user to `/paper-writing` (manual-only) for section drafting or table-bound claim calibration.
- **Delivery.** Lead with the finished draft or passage; mention only unresolved facts and consequential editorial choices. Give text to paste as one plain-text code block in the destination's own syntax, such as literal bullets for chat. When asked to share, check [recipients, authority and link access](references/sharing-and-delivery.md), keep real customer, product and model names for colleagues, replace private paths with authorized links and read back the saved destination copy through the last section.

## Optional tools

Run these Python 3 standard-library tools from the skill directory with `uv run --no-project python` (fall back to system `python3` when `uv` is unavailable); counts point to lines worth rereading and never establish quality alone.

| Command | What to check |
| --- | --- |
| `uv run --no-project python scripts/check_draft.py <file>` | Padding, dense cells, option aliases, opaque IDs, bold overuse, polarity traps and drafting-session leaks |
| `uv run --no-project python scripts/check_slop.py <file>` | Repeated patterns, Korean connective commas, negative endings and contrasts |
| `uv run --no-project python scripts/sync_profile.py <instruction-file> --check` | Drift between the writing profile and a marked copy (omit `--check` only on explicit request) |
