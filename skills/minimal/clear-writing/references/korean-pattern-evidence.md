# Evidence on recurring Korean expressions

Consult this record only when investigating a specific pattern or maintaining its evidence. For ordinary editing, use [Korean writing](korean-writing.md). The observations describe the samples studied. They cannot establish authorship, grade a document or justify automatic edits.

## Recorded observations

The upstream source is `humanize-korean` in `epoko77-ai/im-not-ai`. At the recorded review, rule changes after v2.3.0, labeled v2.4 through v2.8 upstream, appeared only on the untagged `main` branch. The default `[self]` sample compared 60 documents from large language models (LLMs) with 60 pieces of human prose published before 2022. Topics were unmatched. From August 2026, upstream added breakdowns by model and comparisons controlling for the task. Only aggregates were available, so the original corpus could not be checked independently.

- `[AI]` denotes a group difference from external research. It cannot diagnose one passage or document.
- `[self]` denotes upstream research that cannot be reproduced without the unpublished corpus.
- `[KO]` denotes literature on translation patterns. These are contextual clues.
- `[obs]` denotes an observation with no recommended edit.

In the tables, “human” and “model” identify the two samples. Rates per 1,000 어절 use Korean spacing units. AUC means area under the receiver operating characteristic curve. Use the observations to prioritize reading. Decide edits by meaning and reader effort.

| Pattern | Observation | Evidence | Limits | Editorial use |
| --- | --- | --- | --- | --- |
| C-11 Comma after a connective ending | Essays, human 4.10%, model 19.83% | `[AI]` KatFish | Group rates. AUC 94.88% covers all punctuation features. | Keep quoted and meaning-bearing commas. Remove unnecessary ones. |
| C-8 Negative contrast | 9.2 times the editorial rate, 18 times the blog rate | `[self]` | Default sample, editorials and blogs | Apply the [deletion test](korean-writing.md#negation-and-the-deletion-test). |
| E-5/C-12 Commas per sentence | About 1.5 times as many | `[self]` | Default sample | Split clauses only if the meaning survives. |
| E-1' Sentences of 100 characters or more | About 1/11 as frequent | `[self]` | Default sample | Reconnect broken relationships. Avoid adding length for its own sake. |
| E-2 Repeated endings, especially `~한다` | About 1.8 times as frequent | `[self]` | Default sample | Avoid forced nominal endings or short sentences for variety. |
| Parentheses and past tense | Less frequent in model output | `[self][obs]` | Task bias untested, past tense tentative | Record only. Leave punctuation alone. |
| Spacing features | Mean essay AUC 79.51% | `[AI][obs]` | Entire feature group | Record only. Preserve correct spacing. |
| A-1 `~에 대해(서)` | Per 1,000 어절, human 4.39, model 1.46 | `[KO][self]` | 60 human, 99 model, 2026-08-29 | Usually keep. No basis for attributing authorship. |
| A-2 `~를 통해` | About twice as frequent in human writing | `[KO][self]` | Default sample | Keep even repeated uses that express a means or route. |
| A-16 Pronoun without a suitable antecedent | Model 13.6%, human translation 2.2% | `[KO][self]` | Preliminary, 2026-09-06 | Check [antecedents](#pronoun-antecedents) in translated and original prose. |
| I-1 Ending in `~것이다` | Per 1,000 sentences, human 43.0, model 20.4 | `[KO][self]` | Preliminary, 2026-09-06 | Revise only empty repeated assertions. |
| H-1 Initial connective, H-3 introductory `이는` | Higher in one model, lower after task control | `[self]` | Three models, 2026-08-29 | Keep meaningful links. Cut empty repetition. |
| A-20 Repeated progressive passives `~되고 있다` | Per 1,000 어절, human 1.38, model 2.87 to 3.44 | `[self]` | All three models higher, 2026-08-29 | Consider active voice if the actor is unclear or phrasing indirect. |
| A-21 `단순한 X를 넘어 Y` | Human 0 occurrences, model 12 documents | `[self]` | Mainly two models | Remove the frame and state Y directly. |
| D-8 Emphatic cleft `필요한 것은 X이다` | Per 1,000 어절, human 0.09, model 0.92 | `[self]` | Difference survived task control | Keep the form when it singles out a factor. |
| D-9 Causal conclusion `결국 ~로 이어진다` | Per 1,000 어절, human 0.00, model 0.34 | `[self]` | Three models, 2026-08-29 | Explain the supported causal sequence. Keep necessary causal language. |
| D-10 Inversion `~하는 이유다` | Human 1, model 6 | `[self]` | Small sample | Give the reason first where clearer. |
| D-11 Closing `향후` or `앞으로` | Human 0, model 12 | `[self]` | Sentence openings in the final 30% of the text | Use the source’s timing and conditions or remove only the time word. |
| D-12 Empty objection `과제도 남아 있다` | Human 0, model 8 | `[self]` | Two models only | State the outstanding task. |
| D-14 Overlapping metaphors such as `잠식`, `청사진` and `신호탄` | Per 1,000 어절, human 0.34, model 1.46 | `[self]` | Combined metaphor families | State the relationship directly if the metaphors obscure it. |
| F-7 Broad policy verbs such as `확대`, `강화`, `마련` and `구축` | Per 10,000 characters, human 9.3, model 31.3 | `[self]` | Nine verbs combined | Name the specific action only when supported. |
| I-7 Unattributed judgment `~다는 분석이다` | Human 0, model 5 | `[self]` | Reporting and quotation tasks only | Check nearby text for a source. Flag missing attribution without inventing it. |

## Pronoun antecedents

For A-16, look for candidate noun phrases in the previous two sentences. If there are none, restore the noun only when the source identifies it. Otherwise flag the ambiguity and leave the text intact. With one natural antecedent, keep the pronoun. With several, repeat the correct noun if you can establish it. Swapping in another pronoun leaves the ambiguity unresolved.

Upstream v2.7 on 2026-09-06 extended this check beyond translations and retired the earlier “50~70% 삭제 후보” target. The preliminary study used regular expressions, an estimated threshold and a two-sentence window without human review. Human translations contained 2.5 times as many pronouns overall as prose generated directly by models. Use no deletion quota.

## Task effects and revisions

The original deficit in direct quotations reflected prompts that did not request quotations. In the 2026-08-29 comparison requiring quotations, model output contained 26.89 quotation marks per 1,000 어절 and human prose 11.36. The table therefore excludes a shortage of quotations.

On 2026-09-06, upstream observed revisions introducing negative contrasts (C-8), `더 이상 A가 아니라 B` (A-24), commas after connective endings (C-11) and closing formulas with `결국` or `~하는 이유다` (D-9, D-10). When a revision introduces these patterns, keep helpful connections and cut stock additions.

## Translation patterns

The `[KO]` observations draw on two 2012 National Institute of Korean Language articles by [김정우](https://www.korean.go.kr/nkview/nklife/2012_1/22_0104.pdf) and [김순영](https://www.korean.go.kr/nkview/nklife/2012_1/22_0105.pdf). Consult only the relevant entry when a problem remains after the general clarity check. S1 marks an earlier review priority. For S2, check whether repetition interferes with reading. Neither priority sets a score or a required edit.

| ID | Form | Priority | Possible revision |
| --- | --- | --- | --- |
| A-1 | `~에 대해(서)` | S2 | Use an object particle only when clearer. |
| A-3 | `~에 있어(서)` | S1 | Try `~에서`. |
| A-7 | `가지고 있다`, literal versions of have, make or take | S1 | Use an adjective or verb. |
| A-8 | Double passive `되어진다` | S1 | Use a single passive or the active voice. |
| A-9 | Passive with `~에 의해` | S2 | Make the actor the subject. |
| A-10 | Repeated `~할 수 있다` | S2 | Keep ability, permission and possibility. Remove only redundant hedging of established behavior. Preserve modality even when repeated in medical, legal or policy text. |
| A-12 | `이루어지다`, `만들어지다` | S2 | Consider active voice. |
| A-13 | Noun sequences with missing particles | S2 | Restore particles or expand into clauses. |
| A-15 | Abstract subject and generic verb, `X가 Y를 보여준다` | S2 | Name the actor. For a cognitive verb, consider `~에 따르면`. |
| A-18 | Long stacked modifiers before a noun | S2 | Split or move them later. |
| A-19 | Combined particles `~에서의` and `~으로의` | S2 | Express the relation in a clause. |

Consider A-4 through A-6, A-11 and A-14 only when repeated. Upstream deferred A-17, the use of `-들`. Treat it as a clue only.

## Maintenance history

For an evidence update, compare `skills/humanize-korean/references/ai-tell-taxonomy.md` and `skills/humanize-korean/references/empirical-validation.md` on upstream `main`. Transfer only changes to relevant IDs. Upstream treats the taxonomy as authoritative when the two differ. The validation document still limits A-16 to translations.

The recorded review found no rule changes in v2.3.1 or v2.3.2 after v2.3.0. Version v2.3.2 moved the files on 2026-08-18. The 2026-09-23 review at `fe02c9c` included new entries only where human frequencies were available. A-22 and A-23 lacked that comparison, A-24 had no diagnostic value and D-13 applied only to essay endings.

The last recorded comparison on 2026-10-07 used `main` at `2f3d943`, committed on 2026-09-26. The only change by ID since `fe02c9c` was the v2.8 exception for A-10 and G-2, double hedging, in medical, legal and policy prose. Upstream attributed it to the rollback of a retrospective edit in [issue #149](https://github.com/epoko77-ai/im-not-ai/issues/149). This package includes only the A-10 row. The empirical validation file was unchanged.
