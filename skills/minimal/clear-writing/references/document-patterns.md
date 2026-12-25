# Where readers have to guess

Find the first point where readers need to guess and identify the decision a wrong guess would change. The examples are synthetic. Each revision assumes the added details are available in the example’s sources. For a real edit, leave unsupported details open.

## Contents

- [Document structure](#document-structure) including [inventory without a thesis](#inventory-without-a-thesis), [information order](#information-order), [terms and identifiers](#terms-and-identifiers)
- [Assumed context](#assumed-context), [tables and figures](#tables-and-figures) including [explanations in cells](#explanations-packed-into-table-cells), [headings](#headings)

## Document structure

### One format for every document

- **Check.** Compare openings and headings across documents. If an assignment table, verdict or sequence of steps comes before anything this reader needs, reconsider their first question.
- **Before.** Both the minutes and the operating instructions open with a performance summary, a metrics table and the next measurement.
- **After.** The minutes open with “We’ll decide at the next meeting whether to apply the change.” The instructions open with “Check the approval record before applying the change.” Choose the [form](document-forms.md) by use. Even a required template can contain unknowns.

### Tasks for different readers mixed together

- **Check.** Mark who reads each procedure and where their work ends. Could readers think they also have to do another role’s work?
- **Before.** “Requesting leave” continues into a manager’s accounting procedure.
- **After.** End the request at confirmation of approval. Give managers a separate heading or link for “Closing the books on leave expenses.” Keep background needed for the same decision together.

### Missing answer on the first screen

- **Check.** Answer the reader’s first question from the opening alone. If it could describe any meeting or investigation, look for the actual decision.
- **Before.** “We shared feedback on opening hours and discussed possible changes.”
- **After.** “We agreed to try opening on Saturdays for one month. Weekday hours stay the same.”

### Hidden condition

- **Check.** Hide footnotes and collapsed sections. Try an ordinary case and an exception. If they now produce the same answer, bring the distinguishing condition into view.
- **Before.** “Exchanges are free.” Only the appendix says “Unopened items only.”
- **After.** “You can exchange unopened items for free.” Give a fee for opened items only if the source specifies one.

### Inventory without a thesis

- **Check.** Write the document's main claim in one sentence using only its first screen and headings. Then ask what a reader would do differently after reading. If the summary lists unconnected results and the headings name topics (background, design, results, next steps), the document is an inventory. Surface checks and clean figures will not reveal this.
- **Before.** Summary: “Pass rate on the pilot set was 90%. Failures clustered in lookup. 18 of 120 refusal cases took an action anyway. Nine provisional choices need review.” Sections: goal, results, fixes, related work, next steps, questions.
- **After.** “The grading pipeline now separates good from bad runs, and two behaviors decide most outcomes: finding the right record and stopping without approval. Because the pilot set is too easy and model-written, the main set should be written by people and target those two behaviors. Three choices need agreement before authoring starts.” Each section argues one of those sentences.

### Glossary before the story

- **Check.** Count the definitions a reader meets before the first claim. A long glossary on the first screen forces readers to memorize terms for an argument they have not heard.
- **Before.** Page 1 opens with a 15-term table before stating the finding.
- **After.** State the summary in terms the reader already knows. Define each specialized term inline where it is first needed, and explain project events right after the summary.

### Experiments listed, not connected

- **Check.** For a sequence of pilots or ablations, can the reader tell what each changed, what it found and why the next one followed? A chronological run log hides the reasoning behind the current design.
- **Before.** An appendix table: “Run 3, prompt edit, pass rate fell. Run 4, record lookup added, completion rose.”
- **After.** A causal chain in the body: “Removing hints from the prompt lowered first-attempt passes from 42 of 60 to 27 of 60, so later runs omitted hints. Supplying account history then raised completion passes from 95 to 148 of 200 without changing refusal cases, so completion and refusal are scored separately.” Keep decision-changing runs in the body and collect secondary runs in one compact summary table with run counts.

### A flag on every row

- **Check.** Count the values in a status or “needs review” column. A flag set on nearly every row carries no priority and forces the reader to triage everything.
- **Before.** Eleven provisional choices, ten marked “review needed.”
- **After.** Rank them by what reverses if changed. Surface the two or three that block the next step with the chosen default, reason and evidence. Group the rest in a short list marked “kept unless someone objects.”

### Question without a position

- **Check.** Can the author settle it with the evidence at hand? Then settle it and report the choice. Otherwise, can the reviewer answer in one line without redoing the analysis?
- **Before.** “Is the scoring rule for each task category appropriate?”
- **After.** “A refusal passes only when a record lookup succeeded first, because 5 of 14 pilot refusals passed without checking the record. We can switch to accepting any refusal if that fits the main set better.” State what changes with each choice.

## Information order

### Drafting history in place of the explanation

- **Check.** Do the first three sentences follow the order in which the writer gathered facts? Bring the change and its reason together when readers have to skip sections to connect them. Keep chronology when it matters to the record.
- **Before.** “We investigated on Friday. We changed the settings on Monday. The same notification went out twice.”
- **After.** “We changed the notification settings on Monday because the same notice went out twice.” Retain Friday if the investigation date affects accountability or duration.

### Late prerequisite

- **Check.** Start at the procedure heading and follow each step. Does a later condition force the reader to undo completed work?
- **Before.** “Upload the file. First-time submissions require form registration.”
- **After.** “Before your first submission, register the form. Upload the file to the registered form.”

### Numbers without interpretation

- **Check.** Explain which choice the results support without reciting the values. If there is no decision criterion, report the observed difference.
- **Before.** “Current method, 12 minutes. New method, 9 minutes. Deadline, 10 minutes.”
- **After.** “In this comparison, the current method missed the 10-minute deadline at 12 minutes. The new method finished in 9 minutes.” One observation cannot guarantee future performance.

## Terms and identifiers

### Standard term without a role

- **Check.** After expanding abbreviations, can the reader explain what changes? Add the role needed to follow the first example.
- **Before.** “Use an idempotency key for receipt requests.”
- **After.** “When you repeat a request for the same receipt, send the original identifier, called the idempotency key. The server uses it to recognize duplicates.”

### Working aliases

- **Check.** Cover the labels in a chart or table. Can the reader still tell how the configurations differ? Keep identifiers needed for lookup.
- **Before.** “Processing costs for configurations A and B.”
- **After.** “Cost of processing each request individually versus in hourly batches.” If the source leaves the difference unclear, retain the aliases while checking the evidence. Avoid guessing their meaning.

### Work shorthand the reader never saw

- **Check.** Find every phrase that points to an event, dataset, tool or step from the work, such as “the generator set”, “script 2 tickets”, “40 → 28” or “run 4 audit”. Writers compress what they lived through, turning shorthand into code words for outsiders. Explain each item once in a brief context block right after the summary or at first discussion: who did it, with what named tool or model, what it produced, why and what happened. Keep standard product and field names intact rather than replacing them with generic descriptions; see [English terms in Korean prose](korean-writing.md#english-terms-in-korean-prose).
- **Before.** The diagram box reads “Generator: 40 → 28” and the table row reads “Assistant set: 2 tickets”, with neither explained anywhere on the page.
- **After.** The context block after the summary explains: “We connected the team's ticket generator (a script where a model writes a customer profile, support history and request) to the grader. It produced 40 cases, of which 12 could not be graded: 8 requested refunds not yet supported by the grader and 4 had self-contradictory histories. Before the generator was ready, we used Codex to draft two seed tickets with verified final states.” Later boxes can then say “Generator cases: 28 of 40 gradable”.

### Coined phrases and compound labels with no referent

- **Check.** Inspect every noun phrase that is not a standard field term, especially stacked compounds like “generation request” or “provision contrast”. Ask what concrete object a reader would picture and whether two readers could parse the compound differently. Such phrases feel precise to the writer only because the writer remembers the intended reading.
- **Before.** “The variant changes one personal record condition.” / “12 of 40 generation requests dropped.”
- **After.** Use the field's term if one exists; otherwise name the actual object or actor: “The variant keeps the support ticket and deletes one message from the prior thread where the customer approved fees up to $50.” / “Of 40 support requests written by a language model, 12 could not be graded.” If a short label is needed later, choose one a newcomer parses unambiguously, define it once and stick to it.

### Question identified only by number

- **Check.** Without opening the link, can you tell who needs to choose what? Distinguish a pending decision from a lookup link.
- **Before.** “When do we need to settle item 7?”
- **After.** “When do we need to decide whether to keep the application deadline or extend it by a week?” Link the subject to the agenda if readers need the source.

## Assumed context

### Relative dates and stale status

- **Check.** Can a new colleague identify the date and subject from the page? Separately, does the status agree with later records? Keep historical minutes tied to their date and update current guidance.
- **Before.** “Today we’ll use the previous intake process.” The instructions still say “Switch planned” after the change.
- **After.** The minutes say “We agreed to accept applications by email on May 3.” Once the change is verified, the instructions say “From May 4, use the application form.”

### Instruction without an owner

- **Check.** Could each role reasonably think the next action belongs to someone else? Identify who starts and when. Omit a repeated subject when the context is clear.
- **Before.** “Send after checking the figures.”
- **After.** “Once the editor checks the figures, the distribution team sends the notice.”

### Claim beyond the evidence

- **Check.** Compare claims of absence, approval or effect with the search scope, decision record or comparison design.
- **Before.** “There is no multilingual help.”
- **After.** “None of the three public manuals we reviewed included multilingual help.” The review covers those manuals alone.

## Tables and figures

### Several judgments in one cell

- **Check.** Read one value with its row and column headings. Split cells that combine subjects, units or evidence readers need to compare separately.
- **Before.** One “Result” cell says “₩30,000 per month, annual renewal, phone support only.”
- **After.** Use “Monthly fee,” “Renewal interval” and “Support channel” with “₩30,000,” “1 year” and “Phone only.” For a single service, a sentence may suffice.

### Mixed units and missing populations

- **Check.** Identify what counts as one observation and who is included. Check for overlap before adding groups.
- **Before.** “Three courses, 40 participants.” One of two courses ran twice and some people attended more than once.
- **After.** “We held three sessions across two courses and recorded 40 attendances, including repeat visits.” The number of distinct participants needs a separate count.

### Figure without an explanation

- **Check.** Read the caption and surrounding text without the image. Is the direction of the comparison or the key relationship clear? When the figure is available, check axes, legend, units and arrows.
- **Before.** “System diagram.”
- **After.** “After the intake service stores a file, the search service updates the index.” Show the delay between steps if the diagram explains search results before indexing.

### Explanations packed into table cells

- **Check.** Read each cell without the surrounding text. A cell holds a value, an identifier or a short noun phrase. If a cell packs a verb, an arrow chain (“A → B, C missed”), a cause or several comma-separated facts, it is a sentence trapped in a grid. Compressing it into telegraphic shorthand (“48 missed, limit”) makes it worse, not better.
- **Before.** A table of experiments whose cells read “team authored, 1 person 25 items 10 cases”, “cutoff rule 8 regraded, guest-count exception found”, “history toggle check and 4 variants added”.
- **After.** Keep comparable values (dates, case counts, pass rates, with units in headers) in the table. Write the causes, sequence and consequences in short prose or a numbered list beside the table.

### Color and bold without meaning

- **Check.** List what each color or bold span encodes. Decorative tints, multi-color bars without a categorical distinction and bolded phrases in every sentence hide the single contrast that matters.
- **After.** Default to neutral ink, gray context and subject-consistent low-chroma hues with one accent reserved for the focal contrast; keep tables uncolored. Reserve bold for at most one decisive phrase or metric per section, avoid starting every bullet with a `**Label**:` prefix on shared pages, and never combine bold with underline.

## Headings

### List of nouns

- **Check.** Identify the change and the outcome. A list of subjects may suit an index while hiding the point of a comparison.
- **Before.** “Shipping, sorter replacement, night shift, timing.”
- **After.** “Night shift order preparation time before and after sorter replacement.”

### Missing subject

- **Check.** Could another heading in the contents take its place? If the parent heading already identifies the subject, add only the distinguishing dimension.
- **Before.** “Strengths and weaknesses.”
- **After.** “Delivery time and loss rate by carrier.”

### Premature conclusion

- **Check.** Read the heading in isolation. Can you distinguish a plan, an untested hypothesis and an observed result?
- **Before.** “New packaging that reduced returns.” The body contains only a test plan.
- **After.** “Plan to compare return rates by packaging type.”
