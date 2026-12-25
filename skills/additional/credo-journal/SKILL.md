---
name: credo-journal
description: "Keep an append-only research notebook of ideas, predictions, observations and later interpretations, or review earlier judgments. Invoke by name only, as in 'credo-journal, compare my predictions' or 'credo-journal로 연구 회고해줘'. NOT for choosing a topic (credo-taste), tracking every run (ml-experiment) or capturing a meeting (meeting-notes)."
disable-model-invocation: true
---

# Research notebook

Use only when named. Read, compare or draft without writing unless the user asks to record an entry. Keep the notebook private. The habit of revisiting ideas after time has passed comes from Carlini's [research log](https://nicholas.carlini.com/writing/2024/my-research-logfile.html).

## Entries and comparisons

- **Idea.** Capture the problem, why it matters and the observation that suggested it. Preserve an unfinished thought as such. Save appraisal for a requested review.
- **Prediction.** Record the decision, the author's expectation at that point, the reason and what would change their mind. Attribute a proposed hypothesis to its source. Never reconstruct a prediction from a result.
- **Hindsight.** Read the exact earlier entry. Keep the original expectation, the observation with its conditions and source, and the later interpretation distinct. Include an alternative explanation and the next observation that would separate them when useful. A later reinterpretation gets its own entry linked to the same prediction. Where no prediction exists, identify the gap and record the observation without inventing one.
- **Review.** Start with unmatched predictions, then compare completed ones with their outcomes. Revisit promising and abandoned ideas. Separate what changed the researcher's judgment from changes in available data, cost or prior work. Report what deserves another look and why. Append only decisions the author actually made.

A synthetic example illustrates the distinction. An author expected shorter summaries to reduce editing time. Among completed tasks the median fell, but more tasks were abandoned. The apparent gain could reflect who finished. The next comparison needs the outcomes for all assigned tasks. Do not rewrite the original prediction as a prediction about completers.

## Storage and identity

Use the user's path, then the project's designated journal, then `CREDO_JOURNAL`, then `~/research/journal.md`. Pass an explicit or project path before the command. From this skill directory, use Python 3.10 or newer with the standard library. The examples use a separate sample file.

```bash
# Prefer uv; fall back to system python3 when uv is unavailable
uv run --no-project python scripts/journal.py --path sample.md append --kind prediction --title "Summary length" \
  --field "expectation=Shorter summaries will reduce editing time"
uv run --no-project python scripts/journal.py --path sample.md read --pending
uv run --no-project python scripts/journal.py --path sample.md append --kind hindsight --title "Summary length" \
  --prediction-id "<ID from the prediction>" \
  --field "observed=Lower median among completers, more abandoned tasks" \
  --field "interpretation=Selection may explain the difference"
uv run --no-project python scripts/journal.py --path sample.md read --kind hindsight
uv run --no-project python scripts/journal.py --path sample.md read --older-than 90
```

Prediction IDs distinguish entries even when dates and titles coincide across devices. The journal must contain the prediction before linking it. The tool does no synchronization. Read the relevant entries after any merge and check the ID before appending. Pending means no explicit hindsight link. Legacy predictions without IDs remain visible for manual comparison. Cite the date, title and distinguishing text for those entries. Never assume a match from the title alone.

Use one line per field. Never reformat, reorder, backdate, deduplicate or overwrite past entries. Corrections are new dated entries. Confirm the location and heading after a write. If the tool is unavailable or a write fails, return the proposed entry and say it was not saved.
