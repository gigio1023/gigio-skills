---
name: write-notion
description: >
  Create, restructure or edit a Notion page as a scannable team or reference document and verify the saved blocks. Use only on request, such as "write the design doc in Notion", "clean up this Notion page", "Notion에 정리해줘", "노션 문서 써줘", "노션 표 고쳐줘" or "노션 페이지 다듬어줘". NOT for prose editing alone (clear-writing), turning a transcript into meeting notes (meeting-notes), design decisions outside Notion (design-doc), interpreting measurements (results-report) or tracker tickets (write-issue).
---

# Write Notion

Create or revise a Notion page so a reader outside the drafting conversation gets the conclusion, decisions, and next actions on the first screen, finds details without wading through prose walls, and sees every block rendered as intended. Edit only the destination and content the user requested. A draft request permits a reply in chat or a local file; create a private Notion draft only when requested, and ask before publishing to a shared destination or when the destination or audience is unclear. Without a working Notion connection, deliver valid Notion Markdown and state that nothing was saved.

## Placement, audience, and draft gate

- **One page, one topic and purpose.** Split unrelated topics or distinct reader tasks (such as a procedure and a long architecture rationale) into separate linked pages. *Without this, readers cannot find a buried topic or tell what the page is for.*
- **Place standalone team documents as database rows, not hidden subpages.** When the team maintains a docs or meeting-notes database, create the page there and fill its properties instead of nesting it under another page. Use a simple table for small static summaries or schedules, and use an inline database only when items need their own pages, filters, sorts, or multiple views. *Without this, teammates cannot discover the document in database views or maintain lightweight tables trapped in heavy databases.*
- **Match density and access to the audience.** Check whether the destination is private, teamspace-wide, workspace-wide, or public, and exclude restricted material or unopenable links. Shared team pages default to scannable bullets, visuals, and tables; personal study or reference pages may place fuller prose inside toggles beneath short visible summary bullets. *Without this, readers either encounter restricted data or hit the wrong reading density for their task.*
- **Preview before bulk rewrites on live shared pages.** Before replacing a live shared page's structure or rewriting many sections at once, present a private draft or structured preview for approval instead of editing live blocks in place. *Without this, collaborators lose live context or see half-finished restructures before the layout is agreed.*
- **Keep decision status exact.** Separate confirmed facts, agreed decisions, prior records, tentative proposals, and unresolved questions; never harden an opinion or hypothesis into an agreed decision. *Without this, readers cannot tell what the team actually committed to versus what remains open.*

## First screen

- **Write a clean topic title.** Name the subject concisely and omit metadata the database already records, such as dates, owners, tags, or status. *Without this, readers cannot scan titles quickly in database lists or search results.*
- **Open with substance, not a meta-summary.** Put the conclusion, decision, or required action in the opening block or single top `<callout>` so a reader who stops there still has the answer; never open with a hollow summary such as "a meeting to share updates and gather feedback". *Without this, readers cannot tell within ten seconds what changed or what action they need to take.*
- **Surface the anchor visual or decision table above the fold.** When a comparison, trend, status matrix, or system flow carries the main claim, place that chart, diagram, or compact table immediately below the opening summary. *Without this, readers must scroll past background before seeing the evidence that supports the headline.*

## Document-type layouts

Read [page blueprints](references/page-blueprints.md) when drafting or restructuring one of these six page types, and delegate domain content rules to the companion skill when installed. Sibling pages set the language, heading scale, and table conventions, but drop any template section that would stay empty. *Without this, boilerplate headings push real content below the fold.*

| Page type | First screen | Collapsed in 1-level toggles | Companion skill (when installed) |
| --- | --- | --- | --- |
| Meeting notes | Decisions, action items (owner, task, due), unresolved items | Discussion context that explains a decision | `meeting-notes` for transcript repair and approval |
| Research or survey | Headline takeaway and synthesis comparison table | Per-source notes, raw excerpts, full reading list | `literature-research` or `internal-source-research` |
| Design or RFC | Status/summary callout, system-context diagram, goals and non-goals | Detailed API/schema sketches, migration steps | `design-doc` for decision content and trade-offs |
| Progress report | Headline status, milestone or metric table, blockers with owners | Completed-item inventories, PR or ticket logs | `work-status` for live status assessment |
| Evaluation results | Verdict with strength condition, main chart, headline score table | Per-item breakdown, run parameters, raw tables | `results-report` for statistics and claim strength |
| Comparative analysis | Recommendation, decision criteria table, key trade-off chart | Per-option deep dives, raw benchmark outputs | `design-exploration` for option framing |

## Choosing blocks

Formatting costs the writer one tag and costs every reader attention, so every block earns its place.

- **Default to concise bullets on shared pages; keep prose short and causal.** Use bullets at most two levels deep with parallel phrasing and distinguishing keywords first, never opening with a bold label such as `**What**:`, and reserve numbered lists for real sequences. Use short 1–2 sentence prose only where a causal link or trade-off breaks if bulleted, and never stack multi-paragraph prose walls on a shared page. *Without this, readers scanning down the left margin skip dense paragraphs and miss key points.*
- **Use 1-level toggles only for selective detail.** Place raw logs, per-item tables, reproduction commands, setup parameters, and background appendices inside toggles whose titles state exactly what is inside. Keep conclusions, decisions, action items, and open questions visible, and never nest toggles inside toggles because Notion offers neither expand-all nor default-open controls. *Without this, hiding essential items adds click friction and causes missed decisions, while nested toggles lose readers.*
- **Use simple tables for structured comparisons.** Use a table when items share three or more attributes, with one short value or phrase per cell, a human-readable name in the first column (never an internal code), and an explicit header row; move multi-sentence cells out of tables. Write pipe tables by default, and use `<table header-row="true" fit-page-width="true">` with `<colgroup>` when column widths or colors matter. *Without this, readers cannot compare rows side by side or read clipped, paragraph-stuffed columns.*
- **Keep headings, callouts, and layout restrained.** Use concise noun-phrase or action headings with key words first, stop at H3, and avoid sentence-long headings or a heading over one short line. Use at most one callout, bold sparingly, and omit emoji headings, redundant dividers between headed sections, covers or icons absent from sibling pages, and top Table of Contents blocks on short pages (Notion shows a floating right-side ToC automatically at two or more headings). Avoid multi-column layouts for critical side-by-side comparisons because Notion stacks columns vertically on mobile. *Without this, readers cannot scan the page outline or read comparisons reliably across screen sizes.*
- **Put numbers, comparisons, and flows into clean visuals.** Replace prose lists of numbers with a chart and complex architectures with a diagram, stating the conclusion in the line above the image and giving a one-line caption with what is shown and `n`. Give data charts a complete legend; label states directly on boxes in flow or state diagrams instead of adding a bottom color-legend row; show one clean metric per bar without repeated ratio clutter; upload images rather than leaving paths; and take styling from `gigio-figures` when installed. *Without this, readers cannot compare magnitudes or system flows at a glance and misread cluttered labels.*
- **Move people mentions; never guess or invent them.** Copy existing `<mention url="user://..."/>` tags verbatim when restructuring, never create unrequested mentions that notify teammates, and refer to others by role unless identity matters. *Without this, uninvolved teammates get noisy notifications while real owners stay hidden in plain text.*

Before writing Notion markup in a session, read `notion://docs/notion-flavored-markdown-spec` via `notion-fetch`. Read [Notion Markdown behavior](references/notion-markdown.md) before structural edits, table width styling, file uploads, synced-block or column changes, or recovering from a failed match.

## What to cut before publishing

Use `clear-writing` (when installed) for the document's reader and purpose, information order, sentence-level clarity, natural target-language prose, and audience redaction rather than duplicating those rules here; this skill keeps the Notion first-screen layout, block choices, and saved-page verification. Run one dedicated cut pass over a local draft before converting to Notion markup:

- **Replace non-standard terms and truncated names.** Use established field terms and full published names for models, products, and benchmarks across titles, headings, prose, tables, and chart labels; remove coined translations and arbitrary abbreviations. *Without this, readers cannot map the page to standard tools, models, or other team records.*
- **Strip session residue.** Remove local file paths, unlinked repository paths, PR or commit numbers in body text or chart labels, internal experiment aliases (`c1`, `run-b`), and references like "as discussed above"; replace them with openable links, uploaded files, or descriptive names. *Without this, readers outside the drafting session cannot open cited files or decode what rows and chart bars represent.*
- **Delete defensive hedging and standalone Evidence/Limitations sections.** On shared Notion pages, cut filler caveats, "what this page covers" announcements, and separate Evidence, Limitations, or Artifacts sections; fold any condition that changes interpretation directly into the claim line (such as "in one run" or "on 50 accounts"). *Without this, readers cannot tell actionable conclusions apart from defensive filler.*
- **Remove writing-process commentary and raw transcripts.** Cut drafting notes, transcript-repair notices ("names verified against Slack"), self-evaluations, and verbatim transcript excerpts from the page body; share any necessary caveats in chat instead. *Without this, readers cannot separate agreed outcomes from raw drafting noise.*

## Editing, shortening, and preserving existing content

A cut pass or restructure changes how a page reads, never what the team agreed. Fetch the page before any edit and save the fetched text to a local file so anything dropped can be verified and restored.

- **Preserve decisions and Notion-native blocks.** Before shortening or restructuring, list every decision, action item, open question, key number, and person mention from the original fetch, and check each item against the post-edit fetch. Pass the same checklist to any subagent editing the page. Never drop child `<page>`, `<database>`, `<synced-block>`, `<meeting-notes>`, `<link-preview>`, `<folder>`, `<custom-block>`, or `<image>` markers unless deletion was explicitly requested and confirmed.
- **Make the smallest supported edit.** Copy every `old_str` from the latest fetch because the server rewrites markup on save. Use `insert_content` with a unique anchor when supported, or `update_content` with an exact unique surrounding block (at most 100 operations per call; read all `no_match` warnings).
- **Guard full-body replacements and property updates.** Use `replace_content` only for an explicitly requested restructure built from an untruncated fetch with no unknown blocks, keeping every tag with a `url` or `source` verbatim. Before replacing a page that has open comments (check with `include_discussions: true`), warn the user that comment anchors may not survive and ask. Update page titles and database properties with `update_properties` in a separate call.

## Pre-publish and post-save check

Before saving a new or substantially revised shared page, verify every gate below (see [bad and good page examples](examples/checklist-audit.md) for a worked check):

- [ ] Destination is the right database row (with properties) or page, and a live shared restructure was previewed first.
- [ ] Title names the topic with no duplicated database property; first screen holds the real conclusion or action and the headline visual or table (no empty meta-summary).
- [ ] Shared body uses scannable bullets (≤2 levels), tables, and visuals with no stacked prose walls; secondary detail sits in 1-level descriptive toggles; conclusions, decisions, and open questions remain visible.
- [ ] Every table compares ≥3 shared attributes with short single-value cells, explicit headers, and a human-readable first column; no static summary is trapped in an inline database.
- [ ] Every visual is uploaded, legible, matches text numbers, and uses a legend on data charts or direct box labels on state diagrams.
- [ ] Zero session residue (local paths, PR/commit numbers, internal aliases), zero coined terms or truncated names, zero process or transcript-repair notes, zero standalone CYA/Evidence/Limitations dumps, and exact decision status throughout.
- [ ] No unrequested new `@mention` notifications; all original person mentions and decisions are accounted for.

After saving, wait for any async task with `notion-get-async-task`, fetch the page, and confirm that:

- every toggle, callout, column, tab, and table renders cleanly with no literal tag or attribute text (such as `{toggle="true"}` or raw HTML) and no flattened tab-indented children;
- counts and targets of images, child pages, databases, synced blocks, folders, and person mentions match the intended edit, and each insertion appears once;
- numbers agree with their sources, links open for the intended audience, and surrounding untouched text remains intact.

Repair only confirmed gaps, re-fetch to verify, and report any connector warnings.
