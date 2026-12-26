# Examples and checks

These synthetic examples illustrate judgment. Use the parts that help the user. The headings and lengths are optional.

## Development · a broad goal with work in progress

> “We need to scale our document service by an order of magnitude. Another team is already improving the worker pool. Give me the concepts and research directions first.”

**What should grow, and what must hold steady as it grows?** Faster workers could help with a rush of uploads while leaving a long wait for large documents or a slow release process untouched. The team has yet to say what should grow tenfold. Keep the existing worker effort separate.

| Question the team can ask | Concept and meaning | Difference it makes |
| --- | --- | --- |
| Can we finish more work with the same mix of file sizes? | [Throughput](https://sre.google/sre-book/service-level-objectives/) is completed work per unit time. | Count successful conversions per minute by size class. More uploads accepted into a queue can hide a growing backlog. |
| Can a person open the finished file sooner? | [End-to-end latency](https://sre.google/sre-book/service-level-objectives/) covers the wait from submission to usable output. | Trace slow requests across queue and processing stages. A larger batch could improve throughput while making the first arrival wait longer. |
| How close are we to a limit during bursts? | [Saturation](https://sre.google/sre-book/monitoring-distributed-systems/) describes how full the limiting resource is. | Compare queue growth with resource use during a burst. Storage can still be full when CPU usage is low. |
| Can we ship support for more formats without slowing down releases? | In software delivery, [change lead time](https://dora.dev/guides/dora-metrics/) runs from commit to production. | Check release records if the ambition includes team capacity. This measure misses design time before a commit and says little about conversion speed. |

Start with the first two because the brief names the service and a worker effort. The third constrains both. The fourth matters if the product roadmap is also growing. Nothing here establishes a bottleneck.

**Reusable request** — “Compare increasing successful conversion throughput at a fixed wait target with reducing end-to-end wait at today's load. Use matched file sizes and burst windows. Identify which limits the worker project already covers and what evidence we lack. Keep release capacity separate unless format delivery is also a goal.”

If a later correction says “We meant getting formats to customers faster,” carry over release records, drop the worker assumption, and add the unmeasured interval from a format request to the first commit. A tenfold throughput study would then answer the wrong question.

## Research · two explanations that can coexist

> “Models from the same training recipe tie on our test set but behave differently at a new site. What concepts am I missing?”

[Underspecification](https://jmlr.org/papers/v23/20-1335.html) asks whether the training and selection procedure admits different predictors that look equally good on the original test. [Shortcut learning](https://arxiv.org/abs/2004.07780) asks whether a predictor uses a rule that works in the benchmark and fails under new conditions. One concerns what the procedure can select. The other concerns what a model relies on.

For example, all models might rely on the same incidental page border. That would make the border worth investigating even if the models never disagree. Conversely, disagreement on the new site does not identify a border effect. Neither paper establishes the cause here.

**Reusable request** — “For models tied on the original test, compare their predictions on the same new-site cases. Separately, check whether predictions follow a border change that preserves the correct answer. Report disagreement and sensitivity separately, including what each comparison leaves unresolved.”

A useful first check is whether the models actually saw the same cases and label definitions. If the site changed its labels, revisit the comparison before interpreting disagreement. A full research proposal can wait.

## A glossary that supports later decisions

> “Our handbook uses ‘speed’ for everything. Expand the glossary so we can actually use it in reviews.”

Suppose the handbook already covers throughput and calls any elapsed time “speed.” Link the throughput entry, clarify its units, and add entries under the questions they answer. Here is an excerpt suitable for that handbook.

**How long does the person wait?** [End-to-end latency](https://sre.google/sre-book/service-level-objectives/) means elapsed time across the whole operation. For conversion, start at submission and stop when the file can be opened. A worker that finishes in one second after a nine-second queue still makes the person wait at least ten seconds. Ask for the submission and ready timestamps.

**How long does a code change take to reach customers?** [Change lead time](https://dora.dev/guides/dora-metrics/) covers commit to production. [Deployment frequency](https://dora.dev/guides/dora-metrics/) counts how often releases happen. Daily releases can coexist with a change waiting two weeks. Ask which commits shipped in each release before inferring that changes reach users quickly.

**Reusable review question** — “When we say ‘faster,’ are we discussing more conversions per minute, shorter waits, or an earlier release of a change? Give the unit and the events that define the measurement.”

## Evaluation · a narrow distinction with a requested calculation

> “We got one success in three independent tries on each of two tasks. Does ‘passes in three’ mean reliable? Show both readings on those rows.”

[The τ-bench paper, pp. 4–5](https://arxiv.org/pdf/2406.12045#page=4) distinguishes finding a success within a set of attempts from succeeding every time. For these complete groups of three, the observed fractions are:

| Question | Measure | Result |
| --- | --- | --- |
| Did at least one of the three attempts succeed for that task? | `pass@3` | 2 of 2 tasks |
| Did all three attempts succeed for that task? | `pass^3` | 0 of 2 tasks |

A workflow that can verify and select a successful answer may care about `pass@3`. Repeated success under the same conditions is the question behind `pass^3`. A user who gets one attempt would also want the single-attempt result, here 2 successes in 6 attempts. Two tasks leave substantial uncertainty about new tasks.

**Reusable request** — “Report at-least-one, single-attempt, and all-attempt success separately, with the denominator for each. State who could identify the successful answer.” The supplied rows suffice for this calculation.

## Writing and teaching · borrowing a concept

> “Readers finish the tutorial quickly but need help again next week. What should ‘clearer’ mean here?”

Fast completion with the guide open is a measure of immediate performance. Learning research distinguishes this from [retention and transfer](https://pubmed.ncbi.nlm.nih.gov/25910388/). Can readers repeat the same task later? Can they adapt to a changed example? Those questions suggest different edits.

A study of [recall after reading prose](https://pubmed.ncbi.nlm.nih.gov/16507066/) motivates trying a recall exercise when independent recall is the goal. The study does not establish that readers should memorize a reference manual. For a lookup tool, finding the right instruction quickly next week might be a better outcome.

**Reusable request** — “Decide whether this page should support later lookup or teach independent use. For lookup, compare time to find the needed step. For independent use, compare delayed performance on a familiar and a changed example.” Keep access to the guide consistent within each comparison.

## Reusable notes

For ongoing work, preserve the user's goal and constraints, useful distinctions with source links, what was observed, what remains an assumption, and the next question in the project's existing format. In a later update, record what changed and which decision it affects. Link to existing definitions where possible.

## Review questions

- Could a reader use the revised wording to request different evidence or make a different choice? If the result is only a synonym list, supply a concrete contrast.
- For a survey, would the map still make sense if the current implementation disappeared? Include important questions the existing record has no place for.
- For a symptom, what observation would change the leading explanation? Mark an untested check as proposed.
- For a correction, did a withdrawn premise sneak back into the recommendation? Preserve unaffected work.
- Did the answer deliver the requested glossary, comparison, or next step? Avoid turning every question into a research program.

A fixed request such as “calculate p95 for this file,” “rename this field,” or “fix this known typo” normally goes straight to the task. Reframe only if the user asks for it or an unresolved distinction materially changes the work.
