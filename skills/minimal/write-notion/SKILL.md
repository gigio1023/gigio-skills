---
name: write-notion
description: >
  Create, restructure, or revise team pages in Notion through the Notion MCP
  tools so the saved page reads cleanly to someone outside the work: design
  docs, decision records, investigation and evaluation write-ups, briefs, and
  notes, with toggles, tables, mentions, and images that render as intended.
  Use for "write the design doc in Notion", "Notion에 정리해줘", "노션 페이지
  고쳐줘", "노션 문서 간결하게 다시 써줘", "fix the tables on this Notion page".
  NOT for prose that is not going to Notion (copydesk) or tracker tickets
  (write-issue).
---

# Write Notion

The result is a Notion page that its readers understand from the page alone, stored with the structure that was intended and with nothing already on it lost. The user's instruction and the destination's conventions decide the content, language, and register. The Notion MCP tool descriptions already require a fetch before editing, the smallest edit, native mentions, preserved child pages, draft mode for an unnamed destination, and confirmation before deletion; this skill adds what they leave out.

## Reader and purpose

Decide who reads the page and what they will do with it, and give the page one purpose. A decision record holds one decision and its status. The title names the subject; dates, owners, status, and tags that the database keeps as properties stay out of the title and the body. The first block or callout states the substance of the work: what was decided or found, and what it means for the product, research, or evaluation it belongs to. A reader who stops there already has the answer, so it never introduces the page or the meeting, as in "a meeting to share X and gather opinions".

Order the page for a reader who starts at the top knowing nothing of the work. After the opening result, define the few terms the rest of the page depends on, then let each section build on the one above it: what was examined, what was found, what it means, and what happens next. A section that makes sense only after a later one is in the wrong place.

The reader, not the medium, sets how deep the page goes. When the owner reads it to steer work in progress, keep the evidence, the computed numbers behind each caveat, and the intervals beside the claims they bound, in toggles when long. When the page shares a result with a team, keep the conclusion, the main figure, and the next actions; each limit becomes the strength of the claim it limits, such as "in one run", and the evidence is a link to the full report. At any depth, supporting material such as a Slack thread, a PR, raw results, or an earlier page is a link beside the claim it supports rather than a summary of its own: a Notion page as a page mention, anything else as a link, and a PDF or data file attached to the page. A Claude artifact is often the working copy and a Notion page often the shared one, but neither always is.

Write for a reader who did not see the work. A page written at the end of a long session absorbs what the session used: local file paths, run and experiment IDs, aliases coined during the work, PR numbers, model nicknames, and phrases such as "as discussed above". Replace each with the standard term or full name, the result itself, or a link the page's readers can open, and define a project-local term where it first appears. When the reader needs a file, upload it to the page instead of describing where it sits on the writer's machine.

Sibling pages set the language, heading levels, and table style. They do not set the sections: leave out any template section that would hold nothing specific to this page. Check who can read the destination, whether a teamspace, the whole workspace, or the web, and keep secrets, credentials, personal data, and customer-confidential text out.

## Draft, cut, publish

For a new page or a substantial rewrite, write the draft as plain Markdown in a scratch file and convert it to Notion markup only when the text is settled. Composing prose inside a tool-call string, between tags, leaves no point at which the text is reread before readers see it. Make one cut pass over the draft and ask of each sentence whether the reader would understand the substance of the work less without it; if not, cut it. That removes a restated request, an announcement of what follows, a recap, a closing outlook, and hedged phrasing that avoids responsibility. It also removes notes on sources, the writing process, or transcript correction, such as "names in the automatic transcript were checked against Slack and the repository". Do not gather evidence, limitations, or rationale into a section of their own or point to them in passing. The setup that defines what an evaluation compared, such as each row's version, model ID, provider, and effort, is part of the result rather than evidence, and stays beside it. Give each evaluative adjective the number behind it or drop it. Keep the reasoning, mechanism, and conditions a reader needs to trust the result inside the sentences that state it. When copydesk is installed, its draft checker `check_draft.py` flags session references and padding, and its cold-reader pass shows what the conversation supplied that the page does not. A small edit to an existing page goes straight to `update_content`.

Show the complete draft in chat first when the user asked for a draft, the destination is a guess, the page belongs to someone else and editing it was not authorized, the edit would delete child pages or databases, or a mention could notify someone the user did not name. Otherwise the request is the grant. A rewrite that changes the structure of an existing page or of a set of pages, such as new sections, a new template, or merged pages, starts with two or three alternatives as private Notion drafts (`creation_mode: "draft"`); apply the one the owner picks. On someone else's page, `notion-create-suggested-edit` proposes a change the owner can accept; it needs a Business or Enterprise plan. Without a working Notion connection, deliver the page as Notion Markdown and say that nothing was published.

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
- To insert in the middle of a page, pass `update_content` the block before the insertion point as `old_str` and that block followed by the new content as `new_str`. `insert_content` adds only at the start or end, and appending each update at the bottom leaves a page that reads in the order it was written.
- `update_content` applies the operations that match and reports the others as `no_match` warnings without failing the call, and it takes at most 100 operations per call. Read the warnings and split larger batches.
- `replace_content` regenerates the whole body, which rewords passages that were not meant to change and drops anything missing from the fetched text. Use it only for a requested restructure, built from a fresh fetch that is not truncated and reports no unknown blocks, keeping every fetched tag that carries a `url` or `source` exactly as fetched. Before replacing a page with open discussions (fetch with `include_discussions: true`), tell the user that comment anchors may not survive and ask.
- Change a title or database property with `update_properties` in its own call.

## Verification

The server converts some legacy syntax and reports it in `warnings`, but stores other mistakes silently as literal text: a heading written as `## Title {toggle="true"}` keeps that text in the heading, and tab-indented children become one paragraph. After a structural edit, wait for any async task with `notion-get-async-task`, fetch the page, and check that:

- every block meant to sit inside a toggle, callout, column, or tab is inside it, and no tag or attribute text appears literally;
- images, child pages, databases, and person mentions match the pre-edit fetch by count;
- the title holds no date the database already records, the first block states the result, and no local paths, run IDs, private aliases, session references, or notes on sources and process remain;
- numbers match their sources, links open for the page's readers, and people meant as mentions are mentions.

Fix what fails and fetch again. Report tool warnings to the user. A text edit that returned no warnings needs no extra fetch.
