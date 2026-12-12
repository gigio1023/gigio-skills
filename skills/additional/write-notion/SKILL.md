---
name: write-notion
description: >
  Create or edit a Notion page and verify the saved blocks. Use only on request, such as "write the design doc in Notion", "Notion에 정리해줘", "노션 표 고쳐줘". NOT for prose editing alone (copydesk) or tracker tickets (write-issue).
---

# Write Notion

Edit only the destination and content the user requested. A draft request permits a reply in chat or a requested local file. Create a private Notion draft only when requested. Publishing it requires permission for the destination. If the destination or audience is unclear, prepare the text in chat while resolving it. Without a working connection, deliver Notion Markdown and state that nothing was saved.

## Page scope

Use the user’s writing preferences and, when available, `copydesk` for prose. Follow sibling pages for language, headings and table style. Keep each decision and its conditions together. Check whether the destination is private, shared with a team, workspace-wide or public. Include only material appropriate for those readers. Use links they can open and omit local paths and private references.

Fetch the page before editing. Save the original block IDs and links needed to verify the change, especially for mentions, children, databases, comments and media. Identify the exact change and use the smallest supported edit. Check the active connector’s capabilities before choosing an operation. Confirm deletion or notifications outside the request before proceeding.

## Blocks

Formatting costs the writer one tag and costs every reader attention, so each block earns its place.

- Prose carries causes, mechanisms, and trade-offs. Bullets hold parallel items and numbered lists hold sequences. A bullet does not open with a bold label such as `**What**:`.
- A toggle holds detail that only some readers need, such as raw logs, per-item tables, reproduction commands, or a long measurement breakdown. Findings, decisions, and open questions stay visible. The toggle's title names what is inside, and toggles are not nested.
- A table compares items on shared attributes, with one value or short phrase per cell; a cell that needs two sentences belongs in prose. Write pipe tables, and use a `<table>` element only when the table needs column widths or colors.
- Headings carry information with the key words first, stop at H3, and do not sit over a single short paragraph.
- Use at most one callout. Bold only a few terms on a page. Leave out emoji in headings, dividers between sections that already have headings, a table of contents on a short page, and an icon or cover the sibling pages do not have.
- Results, comparisons, and flows go in a figure or table, and the text keeps the sentence that states the conclusion; a paragraph listing numbers is a chart not yet drawn. A figure that restates the text or decorates it is cut. Upload images rather than leaving a path, and re-upload one when its labels or numbers change.
- A figure's form, colors, labels, and rendering come from `gigio-figures` when installed. The image caption is one line saying what the figure shows and its n; the conclusion is the sentence above the figure, not a title inside it.

Before writing Notion markup in a session, read the specification at `notion://docs/notion-flavored-markdown-spec` through `notion-fetch`. [Notion Markdown behavior](references/notion-markdown.md) has the current syntax for these blocks, the upload flow, and how the server rewrites what it receives; read it before a structural edit, an image change, or an edit that failed to match.

## Shortening or restructuring an existing page

A cut pass or a new structure changes how a page reads, never what the team agreed. Before the first edit, save the fetched text of each page to a local file, so that anything the edit drops can be found and restored.

- Decisions, action items, open questions, and numbers stay. A cut may remove minor discussion, notes on how the page was written, and gathered evidence. When a removed section holds a decision or a number found nowhere else, move it into the section that remains first. For example, a meeting page whose decision section is folded into the opening callout keeps every decision as a line there, including the small one about who joins a later review.
- Mentions of people are moved, never created. Copy each person mention from the fetch to its new place; a newly written mention notifies that person. Name anyone else by role.
- Before the edit, list the page's decisions, open questions, and person mentions from the saved original; after it, check each one against the new fetch. Pass the same list to any subagent that shortens pages; a subagent told only to cut has dropped decisions together with the section that held them.

## Editing an existing page

- Copy every `old_str` from the latest fetch. The server rewrites content on save, so a string copied from an earlier call of your own often matches nothing.
- Inspect the active connector’s insertion options. When available, use `insert_content` with `before_content` or `after_content` and a unique `anchor` from a fresh fetch. Otherwise use an exact, unique block with `update_content`, preserving the block and placing the new text beside it. Resolve ambiguous anchors before writing. Check for an existing insertion before retrying.
- `update_content` applies the operations that match and reports the others as `no_match` warnings without failing the call, and it takes at most 100 operations per call. Read the warnings and split larger batches.
- `replace_content` regenerates the whole body, which rewords passages that were not meant to change and drops anything missing from the fetched text. Use it only for a requested restructure, built from a fresh fetch that is not truncated and reports no unknown blocks, keeping every fetched tag that carries a `url` or `source` exactly as fetched. Before replacing a page with open discussions (fetch with `include_discussions: true`), tell the user that comment anchors may not survive and ask.
- Change a title or database property with `update_properties` in its own call.

## Verification

The server converts some legacy syntax and reports it in `warnings`, but stores other mistakes silently as literal text: a heading written as `## Title {toggle="true"}` keeps that text in the heading, and tab-indented children become one paragraph. After a structural edit, wait for any async task with `notion-get-async-task`, fetch the page, and check that:

- every block meant to sit inside a toggle, callout, column, or tab is inside it, and no tag or attribute text appears literally.
- images, child pages, databases and mentions still point to the expected targets, and each requested insertion appears exactly once.
- the title holds no date the database already records, the first block states the result, and no unwanted private references were introduced.
- numbers match their sources, links open for the page's readers, and people meant as mentions are mentions.

Fetch after text edits too. Check the requested change and the surrounding content against the original before reporting success. Repair only confirmed gaps and report warnings.
