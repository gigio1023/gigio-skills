# Frame

Read before computing any difference. Write the frame in the working notes, 8 to 12 lines; a chat answer needs 3 lines: decision, unit and design, compared rows.

## Fields

- **Decision.** What the reader will decide, who decides it, and the threshold or smallest difference that would change the decision.
- **Sentences the reader hopes to say.** One to three, such as "B is faster than A at peak" or "one replica serves 40 users". Each becomes a row in the evidence table, and each ends with a strength word.
- **Unit.** What one row is (a request, an item, a sample, a run, a task), what was sampled, and what a repeat replicates.
- **Design.** Shared items or workload, K repeats, groups or clusters, single run, step ramp.
- **Grain available.** Raw rows, per-run summaries, or only a summary table. Each permits less than the one before: percentiles recompute only from raw rows, and per-run summaries support ranges, not intervals over requests.
- **Compared rows.** Model id, provider or route, effort, hardware, config, harness, judge, and date, taken from source records rather than file names; mark which fields differ between rows.
- **Counts.** Attempts, exclusions with reasons, eligible attempts, successes, errors, and timeouts per row. Record the timed population for each percentile.
- **Missing conditions.** What the decision needs that the data lacks: another load level, other hardware, another input mix, a second run.

## Rules

- An unstated criterion is recorded as an assumption and stated in the report. Synthetic example: "responses in under half a second" is read as p95 at most 0.5 s, and the report says so.
- A choice made after seeing the data, such as a threshold, an excluded run, or a subgroup, is labelled post hoc. A plan written after looking at the data is not presented as written before.
- An inherited summary, earlier draft, or worker report is a claim to check against the rows. Where it disagrees with the data, the data wins and the disagreement is noted for the reader of the earlier text.
- Fields that the data does not supply are written as unknown, not filled from what a similar run usually shows.

## Sources

Objective-card fields for non-use, unsupported claims, and decision-changing evidence come from Braintrust's eval-objective skill, adopted as ideas. Declaring the comparison before looking at differences follows `evaluation-analysis`. See [sources](sources.md).
