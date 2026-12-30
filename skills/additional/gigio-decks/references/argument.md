# Argument

## Contents

- [The point first](#the-point-first)
- [From value to meaning](#from-value-to-meaning)
- [The opening](#the-opening)
- [Order by the reader's question](#order-by-the-readers-question)
- [POINT](#point)
- [Failure signs](#failure-signs)

A deck can have a correct claim and a good figure on every page and still leave the reader asking "so what was this about?". Each page then says what was measured, and the reader has to work out what it adds up to. That work is the author's. Settle it here, before titles, weights or figures.

## The point first

Write these down and read them back before drawing anything:

1. **Asked.** The one question the reader has when the file opens, in their words. If the user named what they want to see, such as as-is, to-be, pros and cons, those words are the questions and the order.
2. **Answer.** One sentence that the reader could repeat to someone else. It says what is now believed, decided or changed. "Results of three routers" and "three routers were compared" are topics, not answers.
3. **Because.** One to four reasons that make the answer hold. Each is a statement, and each needs its own pages. Check the step from the evidence to the answer: why does this measure settle this question, and within what limits? If a reader could accept the number and still reject the answer, the missing step has to be on a page.
4. **So.** What the reader does or thinks differently now, and what is still open.

If no answer comes out, the material is not ready to be a deck. Say so to the user, with the two or three answers it could support, and ask which one is meant. Do not cover the gap with an inventory of everything that was done.

A page that supports no reason goes to the appendix or out, however good its figure is. Work that took long is not a reason to show it.

## From value to meaning

This is for pages with a verdict; a page that shows how something is built or defined takes a name instead ([titles](wording.md#titles)). On a result or decision page, ask "so what?" of a draft title. If the evidence supports an answer, that answer is the title. Ask again, and stop at the last answer the evidence still supports.

| Level | Title | Use |
| --- | --- | --- |
| Topic | Accuracy results | Never on a result page |
| Readout | Small-model router 85%, keyword rules 65% | On the marks, not as the title |
| Meaning | Small-model router can replace keyword rules | The title |
| Too far | Small-model router solves ticket routing | Never: 40 tickets, and two-topic ones fail |

- The value stays on the page as the largest mark in the figure. It goes into the title only when the size is itself the message, as in "costs 7 times as much for 3 points more".
- An event with its size is still a readout: "Adding a cache cut the waiting time to a fifth" reports what happened. Finish the sentence "this shows that" with the page's part of the argument: "Most questions repeat, one stored answer is enough".
- A test for a readout: cover the figure and read the title to someone outside the project. If they answer "is that good?", the title is not finished.
- The title may claim only what this figure shows. If the figure shows one system repeating itself, the title cannot say it is better than another. Compare like with like: same items, same unit, same period on both sides.
- Meaning is not opinion. Where the step from value to meaning rests on something the page does not show, put that condition in the foot line, or lower the claim.
- Word it as in [wording](wording.md). In Korean a claim title ends in a noun and still says what holds: "두 주제 문의에는 사람 확인 필요" is a claim, "라우터별 정확도 비교" is a topic.

## The opening

The first page is the overview: the answer as its title, and under it one figure of the whole work, drawn the way the first figure of a paper is. A reader who stops there can say what was worked on, which methods were used and how they relate, how the outcome was judged, and what came out.

Draw it as a flow with four parts, left to right or top to bottom:

1. The thing worked on, as one real instance, with how many there were and where they came from. If no real one may be shown, draw an invented one and mark it as an example.
2. What was done: every main method, condition or component, by name and with a few words on how it works. Group them into at most about four. Draw what they share once and let them branch only where they differ, so that the difference is seen rather than read.
3. How the outcome was judged, and by what or whom. A condition line is enough when the criterion is simple.
4. What came out, on the same rows as the methods, with the one that carries the answer in the accent color.

Compare the methods on one test that all of them faced, and draw a dashed cell where one was not measured; results from other tests wait for their own pages. An exception that belongs to the answer is another result column on the same rows, not a second figure below. Keep it at standard or light weight, with one result column where possible. The first page carries the answer, and a figure packed to the edge buries it. With more than about four methods, draw the groups as the rows, with one result each, and leave the members to the page that explains them. Page references, sample sizes per row and second measures also go to later pages.

Follow it with a [message page](pacing.md#message-pages) that gives the reasons in words, unless the overview already leaves no question. It adds what the figure cannot show and does not read the figure out. It also serves as the map: each reason names the page that shows it.

Three ways to miss the overview: a figure so full that the answer is one more thing on the page, a result chart alone, which hides what was done, and a grid of everything that was run, which hides how it fits together and what came of it.

Before the first page that argues a result in detail, the reader must be able to answer all of these from the pages:

| Question | What to show |
| --- | --- |
| What is the thing? | One real instance of it, drawn: a ticket, a request, a file |
| What went wrong or was unknown? | The situation that made the work necessary |
| What was done to it? | The change or the comparison as a picture, with the parts that stayed the same |
| What was assumed or given? | What the system, model or user already has |
| What counts as success? | One case judged, step by step |

Two or three pages are usually enough. A product or project named in the first title gets a few words on what it is, on that page, unless every reader works on it. Explain a name on the page where it first appears, before a result depends on it. A name made up during the work is replaced by the standard name of what it is.

When the reader has seen an earlier version, the opening says what is new since then.

## Order by the reader's question

Pick the row that fits and drop what the content does not need. Appendix pages follow in every case.

| Deck | Order |
| --- | --- |
| Result or experiment | Answer, what was at stake, what was done, how one case is judged, each reason with its evidence, limits, what changes now |
| Changed design | Answer, what hurt, as-is, to-be, one same case through both, what gets better, what gets worse, what must be shown before switching |
| History of an improvement | Answer, where it started, the changes on a timeline grouped by the few ideas behind them, one page of mechanism for each idea, where it stands, what is left |
| Introducing a tool or repository | What it is for, one real input and output, how it works inside, how to start, limits |

Mechanism comes before or beside the number it explains. A page that shows only before and after bars says that something improved, not what was done.

## POINT

`slides.py` declares the argument, and the build holds the pages to it:

```python
POINT = dict(
    asked='Can something replace the keyword rules that route support tickets?',
    answer='Small-model router can replace keyword rules, but fails on most two-topic tickets',
    opening=['cover', 'gist', 'system', 'case'],
    because=[('More tickets sent to the right team in every run', ['runs', 'stability', 'turn']),
             ('Larger model: little gain for its cost', ['money']),
             ('Misses mostly on one kind of ticket', ['limits'])],
    so='Switch router for one-topic tickets, detect two-topic ones before routing',
    closing=['decision'],
)
```

Names are page functions. `so` is what the reader does or thinks differently now. When no action has been agreed, write what the reader can now rely on and what is still open; do not invent a next step. The build fails when `POINT` is missing or incomplete, when the first page's title is not `answer`, when a body page belongs nowhere or twice, or when the pages run in another order. Reference pages are not listed. Pass `POINT['answer']` as the first title.

The build prints the argument with every title under its reason and writes it to `audit/outline.txt`. Read that alone. Each page under a reason must be one the reason needs, its claim titles and figures must add up to that reason, and the reasons to the answer. If they do not, change the argument, not the wording.

These checks see structure only. Whether a stranger gets the point is tested in the [cold read](cold-read.md).

## Failure signs

- Every title has the same grammar: a name, a value, a comparison.
- Nearly every title is a full sentence, so none stands out ([titles](wording.md#titles)).
- The reader goes "they did this, fine; they did this, fine; and what is this one?".
- The first page can be understood only after the last, or shows results without what was done.
- The recommendation appears once, near the end.
- Every page is a good chart, and the point has to be dug out of them.
- The author can answer "what is the point?" in chat in one sentence that is on no page.
