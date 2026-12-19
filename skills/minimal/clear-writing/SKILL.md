---
name: clear-writing
description: >-
  Write, revise or review documents, technical explanations, pull request and issue text, messages and individual sentences in any language. Use for "write or revise this document", "review the structure", "edit this sentence", "deslop this", "글 다듬어줘", "처음 보는 동료도 이해하게 써줘", "문서 구조 검토해줘", "이 문장만 고쳐줘" or "AI 티 빼줘". English prompt coaching is opt-in ("review my English prompt", "영어 프롬프트 첨삭해줘"). NOT for interpreting measurements (results-report), editing or publishing in Notion (write-notion), or opening a pull request (draft-pr).
---

# Clear Writing

Start with what the reader needs to do. The same meeting can yield minutes that lead with a decision, a runbook that starts with a prerequisite, and a report that explains which results can be compared. Choose the opening and order for each document. For a sentence edit, go straight to the passage.

## Reader and scope

Use the current request, medium, required format and latest user-edited draft. By default, write for a colleague who knows the field but missed the discussion. The request and governing template take precedence over the [writing profile](references/writing-profile.md). Preserve another author's voice unless asked to change it.

- **New writing or broad revision.** Choose the structure for each document separately. Within scope, reorganize and rewrite while preserving meaning, useful detail and protected passages. Respect deliberate deletions even when moving material. See [authoring and revision](references/authoring-and-revision.md) for scope, sources and voice.
- **Local correction.** Read the passage and enough context to settle its meaning. Apply the [sentence edits](#sentence-edits) and make only the nearby changes needed for grammar or consistency. For a [short reply](references/document-forms.md#comment-or-reply-in-a-thread), answer the question directly.
- **Review.** Identify the most consequential problems and show how to fix them. Change the original or publish it only when the user requests that action.

## Document purpose and first screen

Pick one reader and put their first question into words before drafting. Let the actual use guide you when the title suggests a different purpose. Consult the relevant [example or document form](references/document-forms.md) as needed.

| Reader's question | Form | First screen | What follows |
| --- | --- | --- | --- |
| How much changed? | Evaluation results | Baseline, observed difference and conditions | Evidence and limits of the comparison |
| What did we decide? | Meeting minutes | Decisions, actions and open questions | Reasons and relevant discussion |
| Which rule applies? | Standard | Scope and requirement | Boundary cases, exceptions and rationale |
| What do I do now? | Operating instructions | Starting condition and first action | Steps, checks and failure handling |
| Which differences matter? | Comparative review | Criteria and key differences | Comparable evidence and gaps |
| What is due when? | Plan | Goal, completion criteria and next step | Dependencies, schedule and open decisions |
| What do you need from me? | Message | Change or request | Essential reason and link |

For a table of contents, index, explanation, incident record or personal essay, start where readers expect to enter the text. Leave out conclusions or assignments the source never made.

## Information order and evidence

- [ ] Give each section a question that follows from the previous answer. Put prerequisites just before use and keep decisive conditions beside the result. A reader jumping straight to a procedure must be able to start safely.
- [ ] Define unfamiliar terms by role or example at first use. Use standard field terms and documented project names. In Korean, keep established English technical terms. Check unfamiliar terms before naming them. Give the version or implementation name and each model’s full published name and variant. Describe what differs between configurations and append an identifier only for lookup. When an alias is unexplained, use the known measurement or finding without guessing the setup.
- [ ] Make “today,” “previous” and “the same settings” understandable from the page. Check later records for current guidance and keep historical decisions tied to their dates. Distinguish proposals, decisions, observations and inferences.
- [ ] Check the evidence before supplying a cause, comparison criterion, example or number. Attribute sources beside the claims they support. Explain enough to follow the argument without opening each link. Use [source tracing](references/source-tracing.md) when an edit could change the interpretation or the user asks for it.
- [ ] Check for [results repeated across sections](references/authoring-and-revision.md#results-across-sections). The summary may state the main result once. Keep the figures with the analysis and explain their consequences where the reader needs them.

## Tables, figures and headings

Use tables for exact lookup or comparisons, figures for changes and relationships, and short prose for reasoning. Group parallel facts in lists and number ordered steps. Move supporting detail out of the way while keeping the conditions for a decision visible.

Read one row with its headings. Can you identify the subject, unit, denominator and comparison conditions? Check the figure, labels and caption against the text. See [measurements](references/measurements.md) for quantities and [worked examples](references/synthetic-examples.md) for splitting a table or restoring an explanation.

Choose headings that readers can distinguish in the contents. A heading quoted alone should still identify a proposal or hypothesis as such. If readers struggle to find or interpret a fact, check the relevant [document pattern](references/document-patterns.md).

## Review from the reader's perspective

When someone will rely on the document without the writer, make one [cold reader check](references/cold-reader.md). Record what the opening tells a reader unfamiliar with the drafting process. Pair the first point where they have to guess with the place where the answer appears. Fix guesses that could change an action or interpretation first.

Move a known answer to the point of need. Narrow claims to the available evidence. If only the user can settle a question that affects the result, ask it alongside any others and continue with the remaining work. Reuse existing reader feedback. Distinguish a self-review from an independent reading and a review of excerpts or captions from a review of the full text or figures.

## Sentence edits

Check who does what and under which conditions the outcome changes. Restore missing particles, predicates and causal links. Use one name for each concept and distinct verbs for different operations. Name the actor when responsibility matters. Passive voice works when the actor is unknown or the affected object is the topic. Keep connected reasoning together. Split a sentence if the reader loses track of a relationship.

- For Korean, see [Korean writing](references/korean-writing.md), recurring [correction cases](references/correction-cases.md) or [public technical passages](references/exemplar-passages.md). Consult [pattern evidence](references/korean-pattern-evidence.md) only to investigate a specific pattern.
- For English, see [English clarity](references/english-clarity.md). For translation or other languages, see [multilingual writing](references/multilingual-writing.md). Offer [English prompt coaching](references/english-clarity.md#english-prompt-coaching) only on explicit request or under a user-enabled standing instruction. Deliver the underlying work first.
- For “deslop this” or “AI 티 빼줘”, use the [generic sentence tests](references/authoring-and-revision.md#test-generic-sentences) to identify missing facts or relationships. Preserve useful repetition of standard terms. Counts and stylistic patterns cannot establish authorship.

## Source comparison and delivery

Compare the revision with the source for actors, actions, objects, negation, obligations, permissions, timing, conditions, quantities, attribution, uncertainty and decision status. A recommendation to retry leaves actual retry behavior open. A missing trace cannot establish that an event never happened. Verify arithmetic with tools. Preserve exact quotations, code, identifiers and explicitly protected wording. Check a local diff for unrelated changes.

Lead with the finished document or corrected passage. For a review, give the location, likely misreading, evidence and suggested correction. Mention only unresolved facts and editorial decisions that affect use.

When asked to share, check [recipients, authority and link access](references/sharing-and-delivery.md). Flag uncertain access and link or attach authorized sources in place of private paths. After an authorized update, read back the saved copy and compare it through the last section, including tables and links.

## Optional tools

Run these Python 3 standard library tools from the skill directory when they answer a specific question. Their output points to passages worth rereading. A count cannot tell you whether the text is useful or accurate.

| Command | What to check |
| --- | --- |
| `python3 scripts/check_draft.py <file>` | Padding, dense passages and traces of the drafting conversation |
| `python3 scripts/check_slop.py <file>` | Repeated patterns, including Korean connective commas, negative endings and contrasts in Korean or English |
| `python3 scripts/check_structure.py <file> [<file> ...]` | Repeated quantities and sentences across sections, scope notes and vague pointers. Pass a form's fields together as one document. |
| `python3 scripts/measure_length.py <before> [<after>]` | Word counts and changes by heading |
| `python3 scripts/protected_diff.py <before> <after> --allow "<heading>"` | Changes outside a local edit |
| `python3 scripts/trace_check.py <traced.md>` | Missing source annotations |
| `python3 scripts/sync_profile.py <instruction-file> --check` | Differences between the profile and a marked copy |

Only omit `--check` when the user has requested a profile update and synchronization to that destination. Verify the file first. Without markers, the script appends a block. A repository edit grants no authority to change live global instructions.
