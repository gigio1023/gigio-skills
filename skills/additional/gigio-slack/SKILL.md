---
name: gigio-slack
description: >
  Draft Slack messages, thread replies and result shares in the user's own voice, in Korean or English, with dash bullets that Slack renders as lists. Use for "write this for Slack", "share this in the channel", "make it sound like me", "슬랙 메시지 써줘", "슬랙에 공유할 글", "스레드 답글 초안", "내 말투로 써줘". NOT for documents or general prose edits (clear-writing), Notion pages (write-notion), PR review comments (pr-review-comment), or building Slack apps.
---

# Gigio Slack

Readers should hear the user talking to people they already work with. The message says what is new since the last one, and the attachment or link holds the rest.

## Workflow

1. Read the destination thread, or the recent channel when there is no thread. Note what the user already said, promised or left open.
2. Pick the mode from the thread's language unless the user names one, and load only that reference: [Korean](references/korean.md) or [English](references/english.md).
3. Read 10 to 20 recent messages the user typed, first in the same channel, then of the same kind, such as a result share or a request. What they show overrides the reference. Skip long, evenly polished messages that an agent may have drafted, because they teach the agent's voice back. Quick replies are the safest evidence. Without Slack access, use the reference and say so.
4. Lead with the answer or conclusion, then keep three to five points. Prefer items that close something left open in the thread. Cut what the thread already knows and what the reader will see in the attachment.
5. Check every number against its source. Keep what it counts and the condition that changes its reading, such as "opens the right page 90% of the time" rather than "90%".
6. Show the text. Save a draft or send it only as far as the user asked.

## Formatting

- Start each bullet with `- ` and indent a nested one by four spaces. Slack shows them as `•` and `◦`. Never type those characters yourself: Slack keeps them as plain text, so the line is not a list and cannot be indented or edited as one.
- Put the point in the top bullet and its caveat, condition or opinion in the nested one. Two levels are enough.
- Use no heading, bold label or closing summary. One or two sentences need no bullets at all.
- Use at most one `~` in a paragraph or bullet, and write other ranges with `-` or words. A pair of tildes can turn the text between them into strikethrough.
- Leave out page numbers of an attached file unless the user asks for them.
- Mention only a person who has to act or reply.

The syntax depends on the route:

| Route | Bullets |
| --- | --- |
| Slack connector draft or send tool that takes standard Markdown | `- ` becomes a list |
| Text the user will paste | Give it in one plain code block with `- ` bullets, and ask for a look at the nesting after pasting |
| `chat.postMessage` with `text` | [mrkdwn has no list syntax](https://docs.slack.dev/messaging/formatting-message-text/); use a [markdown block](https://docs.slack.dev/reference/block-kit/blocks/markdown-block/) |

## What reads as generated

| Sign | Repair |
| --- | --- |
| The attachment's table of contents, one line per section | Choose the few points this reader was waiting for |
| Noun stacks and `Label: value` lines without a verb | Say what happened to what |
| Every item at the same weight | Drop the minor ones or fold them into one line |
| All results clean, no gap named | Say what is not done or not checked |
| An opening that announces the message, or a closing offer to help | Delete it |

Copy habits, not mistakes: typos, dropped spaces and broken grammar stay out unless the user asks to keep them.

## Sending and privacy

- A request to write is a request for text. A request for a draft covers one draft in the named place. Sending needs the user's word for that message.
- Confirm the channel and the parent message before saving a reply. The connector may allow one attached draft per channel. When one already exists, hand over the text instead of posting it elsewhere.
- Compare the audience with the source. Customer names, credentials, unreleased numbers and personal details do not move to a wider or external channel without the user's approval.
- Messages read as voice samples stay in the session. Never copy them into this package, a public repository or an example.
- When the user sends an edited version, read it back. The difference is the best guide for the next draft.
