---
name: internal-source-research
description: >
  Work out what a Slack thread, Notion page, or Linear issue is about from the team's own records: read the whole thread, its channel, attachments, and the Notion pages and Linear issues it links, check its claims against the code or data, and report what the user has to check, decide, or answer. Use when the user drops a Slack, Notion, or Linear link or asks "이거 무슨 맥락이야", "슬랙 뒤져봐", "맥락 파악해줘", "이 스레드 체크해봐", "what's going on in this thread", "what did we decide about X".
---

# Internal Source Research

The result answers the user's question about a piece of team work: what is being asked or claimed, what was decided and when, where it stands now, and what the user has to check, decide, or reply. It rests on the records themselves, each claim linked to the message, page, or issue that supports it, and on the code or data when the records make a technical claim. Source operations are read-only.

## Start from the link and widen until the answer stops changing

A link is the starting point, not the whole source. The user who pastes a Slack permalink expects the thread, the channel around it, the files in it, and whatever it points to to have been read. From the anchor:

- Read the whole thread, starting from its parent. A permalink to a reply carries `thread_ts` for the parent; a bare permalink `p<digits>` becomes the message ts by putting a dot before the last six digits.
- Read the channel around the thread's dates, and search forward to today for the same subject. Related decisions often sit in neighbouring threads, and a thread from a few weeks ago is often superseded by a later thread or meeting note in another channel.
- Open what the messages carry: attached files, canvases, and screenshots, linked Notion pages, Linear issues with their comments, GitHub PRs, and spreadsheets. A preview or title is a lead, not a read.
- Search for the same subject by keyword, person, and date when the thread refers to something earlier ("as discussed", "the same as last time", a project codename). When the user names a person whose updates span several threads, search by that person in the relevant channels.

Stop when another read would not change the answer. When something decisive cannot be read, say which item and why instead of filling the gap from a preview. Stay in the channels and spaces the question concerns; direct messages and unrelated teams need the user's say-so.

[Sources and tools](references/sources.md) has the tool names, the fields each one omits, and how to read an empty result.

## Separate who said what, and when

- The user's own messages are their position. When the user proposed, evaluated, or pushed back in the thread, report that as theirs and do not present it as the other side's request or as an open question.
- Tag each claim with its date (KST) and author role. The newest explicit decision outranks earlier ones; an older plan stays history, not the current state.
- Report what the source actually says. When a request is vague, contradictory, or impossible as written, say so and quote it; do not fill it in with a plausible requirement. An earlier AI summary, a session note, or a document derived from the thread is a hypothesis to check against the thread, and the user may ask to ignore it altogether.
- A forwarded or quoted copy is not independent confirmation of the original.

## Check claims against the work itself

When the thread makes a checkable claim, such as a deployed version, a measured number, a model or dataset that exists, a fix that landed, or what a script does, check it in the repository, logs, configs, eval results, or the hub before repeating it. Report the version, file, commit, or number found, and say plainly when the claim does not hold. Check every instance the claim covers: "all servers are on the new version" means each server.

## Report

Open with the answer to what the user asked. Then:

- **What to check or do**: only items that need the user: a decision, a reply, a review, a missing input, or a claim that turned out wrong. Each item names the person or team by role, the deadline if one exists, and links the message.
- **Context**: the few facts that explain those items, with numbers, versions, file names, and full model names instead of adjectives or internal shorthand.
- A chronology or per-thread digest only when the user asked for one.

Write for the user, in their language, with links that open the exact message or page. Times are KST. When coverage is partial, put the limit beside the conclusion it affects.

## Writes and drafts

Reading authorizes no writes. Posting, replying, reacting, editing a Notion page, and changing a Linear issue need the user's request for that action. A requested Slack reply is shown in chat, or saved as a Slack draft only when the user asks for a draft, and is never sent by the agent. When the user asks to update tracker state from the context, list the planned changes per issue (current state, new state, the evidence link) before applying them.

## Broad sweeps

A request to go through a whole channel, a project's issues, or several channels splits well by channel or by source when the host allows subagents. Workers return links, dates, and the passages that matter; the lead reads the decisive threads itself and writes the conclusion.
