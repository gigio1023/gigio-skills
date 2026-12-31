# Cold read

The author knows the point, so the author cannot see that it is missing. Have someone who does not know it read the pages.

Run it after the build is clean and before the delivery pass. If the deck may not be shown to another agent, do the disclosure part of the [delivery pass](delivery.md#what-to-disclose) first. Use a fresh agent with no part of this conversation, and give it only the page images, in two messages: first page 1 alone, then the rest. An agent that receives the folder at once looks ahead. Do not tell it the point, the user's complaint or what changed. If no separate agent is available, say in the handover that the cold read was not done; rereading it yourself does not count.

## Prompt

First message:

```text
Someone posted a deck in a company messenger with no explanation. You are technically literate but have not followed the project. Open only <deck-folder>/page_previews/01.png and nothing else, and do not fill gaps from outside knowledge. Where the page does not say it, answer "the deck does not say".

1. What is the author's point, what was worked on, what holds up the point (or blocks it), and what is still open or decided?
```

Second message, after the answer:

```text
Now read the other images in the same folder, in order, under the same rules.

2. the one main point in a sentence. Which page states it in words, or did you assemble it yourself?
3. What should a reader now believe, decide or do differently? Which page says so?
4. What was done: on what, what was varied, what was assumed, how was success judged? Give the page for each.
5. The reasons that hold up the main point and their pages. Which pages support none of them?
6. Names or labels used before they are explained, or never explained.
7. What would you have to ask the author before you could explain this deck to someone else?
8. Which titles claim more than their figure shows?
9. On which pages did you have to work to find the message? Which pages could go without loss? Which statements on pages without a figure are not supported by the figure pages?
```

## Reading the answers

Compare them with `POINT`. It passes when:

- answer 1 names what was worked on, the main methods and the point;
- answers 1 and 2 say the same thing as `answer`, and the page they name is the first;
- answer 3 says the same thing as `so`;
- answer 4 names a page for each part;
- no body page is listed as supporting nothing;
- every title named in answer 8 has been lowered to what its figure shows, or its figure extended;
- answer 9 names no message page as removable and no unsupported statement, and any page it calls hard to read has been thinned or followed by a message page;
- answer 7 holds only questions that go beyond the deck, such as plans or cost, not questions about what was done or what a name means.

Repair the pages, not the reader. A wrong answer to 1 or 2 usually means the argument is wrong, so go back to [the point](argument.md#the-point-first). A gap in 4 or 6 belongs in the opening. Then build and give the new pages to another fresh reader, because the first one now knows the point. Two rounds are normally enough; if the point is still missed, tell the user what readers took from it.
