---
name: meeting-notes
description: >
  Turn a meeting transcript, recording notes, or the user's own dictation into clean meeting notes or a design memo: fix misheard names and terms, attribute proposals to the right people, leave out hiring and other sensitive talk, fill in context from Slack, Notion, and Linear, and list decisions, action items, and unresolved items, shown to the user before anything is published. Use for "회의록 정리해줘", "회의록 만들어줘", "전사본 정리해줘", "구두로 말할 테니 정리해줘", "write up the meeting notes", "clean up this transcript".
---

# Meeting Notes

The result is a record a teammate who missed the meeting can act on: what was decided, who does what by when, what is still unresolved, and the context needed to understand those, with every name and term correct and nothing in it that should not leave the room. Minutes record what was done, not everything that was said.

## Inputs

The transcript usually arrives pasted, from an automatic transcriber, with `Speaker 1` labels or wrong names, or from a meeting-notes tool (`notion-fetch` with `include_transcript: true`, `notion-query-meeting-notes`, or a meeting-recorder MCP's transcript tool). It may come in several pastes; wait for the last one when the user says more is coming, or work on what has arrived and say what the notes cover. Ask once for whatever the transcript cannot supply and the notes depend on: the attendees, which speaker is the user, and where the notes go.

## Repair the transcript

Automatic transcripts fail most on names: people, products, models, customers, and project codenames, plus English terms heard as Korean words. Correct each from the attendee list, the people and terms in the related Slack channels and Notion pages, the repository, and the project's glossary. A correction that changes meaning, such as which customer, which model size, or which number, needs a source; when none settles it, keep the transcript's form and flag it to the user in chat.

Attribute proposals and objections carefully. Diarization misattributes short turns and can give one name to everyone in a shared room, so the speaker labels are weak evidence. Who proposed a plan and who only commented changes what the notes mean; when the transcript cannot settle it and it matters, ask the user. When the user is a speaker, their account of who said what overrides the labels.

Do not write notes about the repair into the record: no "names were checked against Slack" lines.

## Leave out what should not be shared

Unless the user says otherwise, leave out hiring and candidates, compensation and performance, complaints about colleagues, customers, or the company, personal matters, and anything said off the record. Reword frank remarks into the neutral fact they carry when that fact matters for a decision ("the customer's requirement is unclear" instead of the complaint). Keep customer-confidential figures out of a page whose readers should not see them. Tell the user in chat, not in the notes, what kinds of material were removed, so they can restore anything wrongly cut. When the user marks a meeting as sensitive, keep the draft local until they approve it.

## Add context from the team's records

Read the Slack threads, Notion pages, and Linear issues the meeting refers to, the way `internal-source-research` reads them, to resolve references ("the number from last week", "what the customer asked") and to supply the figures and links a reader needs. Add only what explains a decision or action item; the notes are not a digest of the channel. A decision made in this meeting supersedes earlier records on the same point; say what changed when that matters.

## Write the notes

- Open with the decisions and what they mean for the work, not with the meeting's purpose or attendance.
- **Decisions**: what was agreed, stated with the condition or number it carries. Keep a proposal as a proposal and a tentative agreement as tentative; do not harden "we'll probably try X" into "decided: X".
- **Action items**: the owner, the task, and the due date when one was said. Assign only what the meeting assigned, and follow the user's mapping of who does what; leave the user out when they say the items belong to others.
- **Unresolved items** (미결사항): points raised and not settled, each as one line saying what is undecided.
- Discussion appears only where it explains a decision, briefly and without naming each speaker unless the attribution matters.
- Use standard field terms and full product and model names. Language, register, and section names follow the destination's existing meeting notes; the user's writing profile and `copydesk` govern the prose.

## Review before publishing

Show the complete draft in chat, or as the requested file, before writing to Notion, Slack, or any shared place. Publish after the user approves, through `write-notion` for Notion pages, to the database or page the user named. A PDF or HTML version is a rendering of the approved text.

## Dictated memos and instructions

The user may dictate a design idea or a long instruction through speech-to-text, expecting it to be understood despite misheard words. Read it for intent: fix homophones and misheard technical terms from the project's context, and keep the user's reasoning and decisions as theirs. When the dictation is an instruction, act on it; restate the corrected reading first only when two readings would lead to different work. When it should become a memo, structure it into the goal, current state, decisions, plan, and unresolved items, without adding ideas the user did not state; research or suggestions the user asked for go in a clearly separate section.
