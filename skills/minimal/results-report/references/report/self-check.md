# Self-Check

Run before delivery, against the working notes and the rendered output. Record the result of each check in the notes; a failed check is fixed, not reported as a limitation.

## The trap ledger was computed

- List every percentile the report states, per condition and run. Each has a ledger row with n counted from the rows, n × (1 − q), k over the threshold, and what it supports. A percentile without its row is either computed now or removed from the report.
- Each pass or fail stated in the report matches the "supports" column of its row. A row marked "neither" or "measured only" carries no pass or fail word in prose.
- Each rate has its n, failures, and exclusions in the ledger, and its denominator matches across sections.
- For a ramp, the percentiles across steps were read side by side with their tail counts, and any non-monotone step at a small tail count is reported as noise, not as a better point.

## Numbers and words

- Every prose number comes from one computed table, and the headline numbers were recomputed from the rows rather than copied from a summary. [`evaluation-audit` "headline recomputes"]
- Each summary sentence maps to a table row or figure, with the condition named on both sides of a comparison.
- Each strength word matches its evidence in the strength table of `SKILL.md`.
- Each caveat applies to this data and carries its number; the others are deleted.
- Delete every interval, test, bound, fit, or prediction band that no decision sentence in the report uses, even when it was computed correctly. Examples to delete: a bound over the requests of one run, a permutation test over three runs per side, a regression fitted through a handful of steps. They stay in the notes if useful.
- A single run carries "observed in one run" or "measured once"; no single run is "demonstrated".
- Each derived number is marked as derived wherever it appears, including tiles and chart points.

## Headline

- The first screen holds only the answer, the deciding condition, and the strength word. Count test names, p-values, bracketed intervals, and trap tables in it; the count is zero.
- Quoted alone, the headline is still true.

## Render

- The page or chart was rendered in the delivered medium and viewed, not only generated: labels legible, nothing clipped, no table cut off at the right edge at desktop width (about 1,280 px) and no page-wide horizontal scroll, threshold visible, captions complete, log scales named. A wide table gets fewer columns, wrapped headers, or its own scroll container. A local headless render counts when no viewer is available.

This is a consistency check of the report against its data. A verdict on whether the result may inform a decision belongs to `evaluation-audit`.
