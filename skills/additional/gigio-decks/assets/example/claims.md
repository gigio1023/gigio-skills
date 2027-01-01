# Claims of the example deck

Every value is invented. A real deck keeps one row per number beside `slides.py`, outside the PDF, and names the run, file or document it comes from.

| Page | Number on the page | Source in `slides.py` |
| --- | --- | --- |
| All | 600 tickets, 5 runs | `TICKETS`, `RUNS` |
| 01, 03, 04, 09 | 54%, 83% and 86% right; 29, 32 and 3 points | `RIGHT` ÷ `TICKETS`, mean of the runs in `mean`; differences of the rounded means |
| 01, 04 | 46 and 17 of 100 tickets miss the right team | `missing`, 100 minus the rounded mean |
| 01, 06 | 15% of the tickets and 56% of the misses have two topics | `GROUPS`, tickets in the group ÷ `TICKETS`; `GROUPS` and `RIGHT`, misses of the small model in the group ÷ all its misses in `missed` |
| 02, 06 | 8 ticket groups | Rows of `GROUPS` |
| 03, 06 | 510 and 90 tickets, and the other groups on 06 | `GROUPS`; each grouping adds up to `TICKETS`, which an `assert` checks |
| 03, 07 | 312 keywords, 308 beside the four that are shown | `KEYWORDS` |
| 03, 07, 08 | 4 teams, 8 examples each, 32 in all, 1,600 input tokens | `TEAMS`, `CHOSEN`, `TOKENS`; the widths on 03 are the parts of the prompt in `PROMPT`, and an `assert` checks their sum |
| 03, 08 | Ticket 217, its text and its team | Typed on the page |
| 03, 04, 09 | 7.2 times the cost; $0.40 and $2.88 on 04 | `USD_PER_M_TOKENS` × `TOKENS` in `cost`; a list-price estimate |
| 04 | 26 points over the rules in the lowest run | `RIGHT`, lowest value of `share`; its distance to the rules in `worst` |
| 05 | 82.8%, 83.5%, 86.1%, +0.7 points | `CURVE`; the bands are `SPREAD`, and an `assert` ties both to the runs of page 04 |
| 06, 09 | Share right in each ticket group | `GROUPS`, right answers ÷ (tickets × `RUNS`) in `part` |
| 06 | Points ahead of the rules | Differences of the rounded shares |
| 07, 08 | Work before and after the switch, parts of the new path | Typed on the page; in a real deck, the document or the person who confirmed it |
| 09 | 25 points or more in every group | Smallest difference on page 06, in `least` |
