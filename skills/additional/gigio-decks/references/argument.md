# Argument

## Contents

- [The point first](#the-point-first)
- [Situation, complication, resolution](#situation-complication-resolution)
- [From value to meaning](#from-value-to-meaning)
- [The opening](#the-opening)
- [Order by the reader's question](#order-by-the-readers-question)
- [POINT](#point)

A deck can have a correct claim and a good figure on every page and still leave the reader asking what it was about. Each page then says what was measured, and the reader has to work out what it adds up to. That work is the author's. Settle it here, before titles, layouts or figures.

## The point first

Write these down and read them back before drawing anything:

1. **Asked.** The one question the reader has when the file opens, in their words. If the user named what they want to see, such as as-is, to-be, pros and cons, those words are the questions and the order.
2. **Answer.** One sentence that the reader could repeat to someone else. It says what is now believed, decided or changed. "Results of three routers" is a topic, not an answer.
3. **Because.** One to four reasons that make the answer hold. Each is a statement and needs its own pages. Check the step from the evidence to the answer: why does this measure settle this question, and within what limits? If a reader could accept the number and still reject the answer, the missing step has to be on a page.
4. **So.** What the reader does or thinks differently now, and what is still open.

If no answer comes out, the material is not ready to be a deck. Say so to the user, with the two or three answers it could support, and ask which one is meant. Do not cover the gap with an inventory of everything that was done.

Check the answer against the proposal. If the evidence shows one option ahead in every group, a proposal to switch only for some groups needs a reason on a page, or it is the wrong proposal.

A page that supports no reason goes to the appendix or out, however good its figure is. Work that took long is not a reason to show it. And if you can answer "what is the point?" in chat with one sentence that is on no page, that sentence is missing from the deck.

## Situation, complication, resolution

The first pages answer three questions in this order, the opening that Minto describes and consulting decks use:

| Part | The reader learns | In the example |
| --- | --- | --- |
| Situation | What exists and is not in dispute | Keyword rules route support tickets |
| Complication | What is wrong, new or unknown about it | 46% of the tickets miss the right team |
| Resolution | The answer, and why to believe it | A small model can replace the rules |

The deck states the resolution first, as the cover title. Situation and complication follow in the research and purpose lines under it, and the overview figure shows them on a real case.

## From value to meaning

On a page with a verdict, ask "so what?" of a draft title. If the evidence supports an answer, that answer is the title. Ask again, and stop at the last answer the evidence still supports.

| Level | Title | Use |
| --- | --- | --- |
| Topic | Accuracy results | Never on a result page |
| Readout | Small-model router 83%, keyword rules 54% | On the marks, not as the title |
| Meaning | Small-model router beats keyword rules in every run | The title |
| Too far | Small-model router solves ticket routing | Never: two-topic tickets fail |

- The value stays on the page as the strongest mark. It goes into the title when the size is itself the message, as in "312 keywords become 4 team descriptions with 8 examples each".
- When every title has the same grammar, a name, a value and a comparison, the deck is a row of readouts.
- An event with its size is still a readout: "Adding a cache cut the waiting time to a fifth" reports what happened. "Most questions repeat, so one stored answer is enough" says what it shows.
- A test: cover the figure and read the title to someone outside the project. If they answer "is that good?", the title is not finished.
- The title may claim only what this figure shows. Compare like with like: same items, same unit, same period on both sides.
- One claim per title. Two claims joined by "and" are two pages, or one page whose title is what they mean together. Only a closing page may name two steps in their order.
- Meaning is not opinion. Where the step from value to meaning rests on something the page does not show, put that condition in the scope line or lower the claim.

The same test holds for takeaways: a lead that can be read off the chart is a readout. See [takeaways](wording.md#scope-lines-and-takeaways).

## The opening

A deck on research or results opens in three pages, and each has one job:

| Page | What the reader knows afterwards | Layout |
| --- | --- | --- |
| 1. Brief cover | What was studied, for what purpose, and what was found | `S.cover` with `research`, `purpose` and `findings` |
| 2. Index | The parts of the deck, what each one answers and where it stands | `S.index` |
| 3. Overview figure | How the whole study works, on one real case | `S(...)` as a heavy page, drawn with `panel`, `token_strip`, `bracket`, `pill` and `route` |

**Brief cover.** A reader who stops here has the gist, and someone who has never heard of the work can follow every word:

- The answer as the title.
- `research`: what was tested, on how many, and with what.
- `purpose`: the question or the problem that made the work necessary.
- `findings`: two to four of the reasons in `POINT` and the main limit. Each has a short lead, one line of evidence with its baseline, and its page. A finding that speaks against the answer belongs here as well: a later page will show it anyway, and the cover then looks like it hid something.

About 220 to 380 characters are enough. A method name, an abbreviation or a second measure that the cover would have to explain stays on the page that explains it.

With `kpis`, the cover shows three or four large numbers instead of the context, each with its baseline in the note, above two or three findings. That form suits a reader who already knows the subject, such as the audience of a monthly report. A number that looks worse than its baseline belongs among them, with the baseline beside it.

Use `S.message` for page 1 when the answer rests on no study, such as a decision or a policy.

**Index.** Three to six parts in the order of `POINT`, each with a name, one line on what it answers, and its pages. The findings stay on page 1. A PDF that is read alone has nobody to announce the next part, and many readers open it for one part only. A deck of up to about six body pages on one experiment can go from the cover straight to the overview figure.

**Overview figure.** The whole study in one figure, like the first figure of a paper: what goes in, what is compared, what stays the same, how one case is judged, and what came out. One real instance, such as a ticket, a request or a file, passes through it, and every main part appears by name. If no real instance may be shown, draw an invented one and say so. See [overview figure](composition.md#overview-figure).

Before the first page that argues a result in detail, the reader must be able to answer these from the pages:

| Question | What to show |
| --- | --- |
| What is the thing? | One real instance of it |
| What went wrong or was unknown? | The situation that made the work necessary |
| What was done to it? | The change or the comparison, with the parts that stayed the same |
| What was assumed or given? | What the system, model or user already has |
| What counts as success? | How one case is judged, and by whom |

The three opening pages usually answer all of them. Add a page to the opening only where a result would not be understood without it. Explain a name on the page where it first appears, before a result depends on it. When the reader has seen an earlier version, the opening says what is new since then.

## Order by the reader's question

Pick the row that fits and drop what the content does not need. Appendix pages follow in every case.

| Deck | Order |
| --- | --- |
| Result or experiment | Answer with purpose and findings, index, the study in one figure, each reason with its evidence, limits, what changes now |
| Product or system proposal | Answer, problem, architecture, proof that it works, trade-offs, decision |
| Changed design | Answer, what hurt, as-is, to-be, the same case through both, what gets better, what gets worse, what must be shown before switching |
| History of an improvement | Answer, where it started, the changes grouped by the few ideas behind them, one page of mechanism for each idea, where it stands, what is left |
| Introducing a tool or repository | What it is for, one real input and output, how it works inside, how to start, limits |

In the other orders, an index follows the first page when the deck has several parts, and the architecture, or the same case through both versions, takes the place of the overview figure.

Mechanism comes before or beside the number it explains. A page that shows only before and after says that something improved, not what was done.

## POINT

`slides.py` declares the argument, and the build holds the pages to it:

```python
POINT = dict(
    asked='Can something replace the keyword rules that route support tickets?',
    answer='A small model can replace the keyword rules that route support tickets',
    opening=['cover', 'index', 'overview'],
    because=[('It sends more tickets to the right team in every run, at a low cost', ['accuracy', 'examples']),
             ('It is ahead in every ticket group, and most of its misses are of one kind', ['groups'])],
    so='Switch to the small model now, then send two-topic tickets to people once they can be detected',
    closing=['change', 'system', 'decision'],
)
```

Names are page functions. Reference pages are not listed. When no action has been agreed, `so` says what the reader can now rely on and what is still open; do not invent a next step. Pass `POINT['answer']` as the first title.

The build fails when `POINT` is missing or incomplete, when the first title is not `answer`, when a body page belongs nowhere or twice, or when the pages run in another order.

It prints the argument with every title under its reason and writes it to `audit/outline.txt`. Read that alone. Each page under a reason must be one the reason needs, the titles must add up to the reason, and the reasons to the answer. If they do not, change the argument, not the wording.

These checks see structure only. Whether a stranger gets the point is tested in the [cold read](cold-read.md).
