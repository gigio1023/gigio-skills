# Report design concepts

Named concepts from technical writing, rhetoric and cognitive load theory for planning or diagnosing a report, proposal or team update that colleagues will read without the author. Use the concept names to pinpoint why a draft feels off instead of rewriting blindly.

## Contents

- [Reader anchoring](#reader-anchoring)
- [Structure and argument](#structure-and-argument)
- [Flow and cognitive load](#flow-and-cognitive-load)
- [Precision and language](#precision-and-language)
- [Symptom-to-concept lookup](#symptom-to-concept-lookup)

## Reader anchoring

Settle these two before organizing sections.

- **Anchor to shared common ground.** Identify the document the reader already holds, such as the last shared report, specification or agreed plan. Frame new work as an answer to a question in that document, written out in full rather than cited by an opaque code such as `Q2` or `Phase 3`. A colleague with shallow context enters through that shared record, not through your work log.
- **Name real referents, not coined compounds.** Every noun phrase that is not a standard field term must point to a concrete object the reader can picture: a data field, a tool name, a quoted rule or a measured value. Replace vague shorthand such as "the approval condition" with what changed, such as "the customer's message approving fees up to $50". Build a canonical term table grounded in published field terminology before briefing another drafter.

## Structure and argument

| Concept | Diagnostic question | Rule |
| --- | --- | --- |
| Rhetorical situation | If this document were never sent, who would make what wrong decision? | Open with the exigence and required action; if none exists, send a short note or skip the report. |
| Writer-based vs. reader-based prose | Do sections follow the order you worked in, or state true facts without saying why this reader needs them? | Reorder around the reader's questions; move dates and exploration chronology to an appendix. |
| Knowledge-telling vs. knowledge-transforming | Can a cold reader state the thesis from the first screen and headings alone? | Argue one thesis with two to four claims; collapse secondary results that support no claim into one compact summary table with run counts. |
| Minto Pyramid and SCQA | Do the first lines under each heading read together as a coherent summary? | Keep section headings as specific noun phrases and put each section's claim on its first line; cut sections that do not support the top claim. |
| Narrative progression vs. topic inventory | Would shuffling two adjacent sections break the reader's reasoning? | In long-form writing, have each section resolve a sub-question that motivates the next; cut redundant section-end recaps. |
| BLUF (Bottom Line Up Front) | Does a reader who stops after two sentences know the conclusion, why it holds and any ask? | Put the conclusion, its cause and any reader decision at the top; move background below. |
| MECE | Does every case fit cleanly into exactly one category, with none missing? | Name the single partition axis for each list and account for remaining cases explicitly. |
| Progressive disclosure | Would cutting this detail change the reader's decision? | Separate summary, decision body and appendix; keep conditions that could reverse the conclusion beside the conclusion. |
| Assertion-evidence | Can a reader judge a figure's takeaway true or false without duplicating text? | Match the figure mode: editorial figures carry their takeaway title, reading key and conditions inside the image (no repeated prose title); paper figures carry a numbered caption below a data-only canvas. |

## Flow and cognitive load

| Concept | Diagnostic question | Rule |
| --- | --- | --- |
| Information mapping | Does each block match its information kind (value, sequence or explanation)? | Use tables for compared values, numbered lists for ordered steps and prose for causes, trade-offs and sequences. |
| Given-new contract & stress position (Williams) | Does each sentence start from what the reader already knows and place new information at the stress position? | Link the opening of each sentence to prior context; in Korean, place the stressed new value right before the predicate. |
| Ladder of abstraction (Hayakawa) | Do three abstract paragraphs appear in a row without a concrete instance? | Ground principles and mechanisms in a specific trace, example or number before generalizing. |
| Cohesion vs. coherence | Do sentence subjects inside a paragraph track the same topic? | Anchor each paragraph to one grammatical subject and move off-topic sentences out. |
| Split-attention effect | How many times must the eye jump between text, legend and footnotes to decode one fact? | Put labels directly on marks and keep decisive denominators and conditions beside the numbers they govern. |
| Redundancy effect | If you hide either the prose paragraph or the adjacent table, is any information lost? | State each number once; let prose carry the interpretation and tables carry the values. |
| Information scent and signposting | Can a reader pick the right section from the table of contents alone? | Put the concrete subject in each heading and drop empty lead-ins such as "This section summarizes...". Use section numbers only alongside their substance. |

## Precision and language

| Concept | Diagnostic question | Rule |
| --- | --- | --- |
| Epistemic calibration | Can you tell from the verb alone whether a line is an observation, inference, proposal or decision? | Match claim strength to evidence; never harden a solo provisional choice into team consensus. |
| Operational definition | Could another engineer count the exact same cases from your definition alone? | Supply unit, denominator, counting rule, exclusions and comparison baseline beside each headline metric. |
| Referent and deixis | Does every phrase like "this run", "the previous setting" or "the generated set" resolve on the page? | Replace deictic labels with explicit dates, configurations and named actors. |
| Nominalization and noun strings | Are actions buried in stacked nouns with no visible actor? | Restore the actor and finite verb; keep established technical terms intact. |
| One term per concept | How many different names refer to the same system or metric? | Pick one published name, explain it once at first use and never swap it for a generic paraphrase. |
| Modality and polarity | Does a sentence stack two negations or blur obligation with recommendation? | Rewrite double negations directly and verify every modal and negative against the source. |

## Symptom-to-concept lookup

Work from top to bottom; fixing structure first prevents wasted line edits.

| Symptom | Likely concept | First repair |
| --- | --- | --- |
| Polished prose, but no clear point | Knowledge-telling, missing Pyramid | Stop line edits; state one thesis and reorder sections to argue it |
| Reader asks "what do you need from me?" | Missing exigence or BLUF | Move the decision and your concrete proposal to the first screen |
| Many experiments with no through-line | Writer-based prose | Chain only decision-changing experiments in the body; table the rest |
| Unfamiliar internal shorthand keeps appearing | Curse of knowledge, deictic compounds | Explain each work event once after the summary; replace coined compounds |
| Dense table that still hides why things happened | Information mapping failure | Leave comparable values in cells; move causes and sequences into prose |
| Numbers look precise but leave direction unclear | Missing operational definition | Add unit, denominator and baseline; split panels when denominators differ |
| Unclear what is settled vs. proposed | Epistemic calibration failure | Separate agreed decisions, provisional author choices and open proposals |
| Smooth sentences that lose the thread | Given-new or coherence break | Start sentences from shared context and unify paragraph subjects |
| Unnatural Korean or disguised English terms | Translationese, paraphrased field terms | Restore active actors and original English field terms |

For the broader source-verified theory and team-reporting canon behind these concepts, see [research canon](https://github.com/gigio1023/gigio-skills/blob/main/docs/research-canon/README.md).
