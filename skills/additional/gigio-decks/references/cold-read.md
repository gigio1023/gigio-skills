# Cold read

The author knows the point, so the author cannot see that it is missing, and no longer notices which marks need decoding. Have someone who does not know the deck read the pages.

Run it after the build is clean and you have looked at every page, and before the delivery pass. If the deck may not be shown to another agent, do the disclosure part of the [delivery pass](delivery.md#what-to-disclose) first. Use a fresh agent with no part of this conversation, and give it only the page images, in two messages: first page 1 alone, then the rest. An agent that receives the folder at once looks ahead. Do not tell it the point, the user's complaint or what changed. If no separate agent is available, say in the handover that the cold read was not done; rereading it yourself does not count.

## Prompt

First message:

```text
Someone posted a deck in a company messenger with no explanation. You are technically literate but have not followed the project. Open only <deck-folder>/page_previews/01.png and nothing else, and do not fill gaps from outside knowledge. Where the page does not say it, answer "the deck does not say".

1. What stands out first on this page, and what second?
2. What is the author's point, what was worked on, what holds up the point or speaks against it, and what is decided or still open?
```

Second message, after the answer:

```text
Now read the other images in the same folder, in order, under the same rules.

3. The one main point in a sentence. Which page states it in words, or did you assemble it yourself?
4. What should a reader now believe, decide or do differently? Which page says so?
5. What was done: on what, what was varied, what was assumed, how was success judged? Give the page for each.
6. The reasons that hold up the main point, and their pages. Which pages support none of them?
7. For each page: the mark or sentence that stands out, and everything you had to decode, such as a color, an abbreviation, a label, or a number with nothing to compare it with.
8. Names or labels used before they are explained, or never explained.
9. What would you have to ask the author before you could explain this deck to someone else?
10. Titles and takeaways that claim more than the figure shows, and takeaways that only repeat it.
11. Pages that could go without loss, and statements on pages without a figure that no figure page supports.
12. The page you would redraw first, and why.
```

## Reading the answers

Compare them with `POINT`. The deck passes when:

- answer 1 names the title or a large number, not a label or a decoration;
- answer 2 names what was worked on, the main methods, the point and the main limit;
- answers 2 and 3 say the same thing as `answer`, and the page they name is the first;
- answer 4 says the same thing as `so`;
- answer 5 names a page for each part;
- answer 6 lists no body page that supports nothing, the index aside;
- answer 7 names, on each page, the mark that the title is about, and nothing that a label could have said;
- answer 9 holds only questions that go beyond the deck, such as plans or cost, not questions about what was done or what a name means;
- every title or takeaway named in answer 10 has been lowered to what its figure shows, or rewritten as a consequence;
- answer 11 names no page as removable, the index aside, and no unsupported statement;
- the page named in answer 12 has been redrawn, or the reason to leave it is in the handover.

Repair the pages, not the reader. A wrong answer to 2 or 3 usually means the argument is wrong, so go back to [the point](argument.md#the-point-first). A gap in 5 or 8 belongs in the opening. Then build and give the new pages to another fresh reader, because the first one now knows the point. Two rounds are normally enough; if the point is still missed, tell the user what readers took from it.
