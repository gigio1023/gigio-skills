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
- Each strength word matches its evidence in the headline-and-claims table.
- Each caveat applies to this data and carries its number; the others are deleted.
- Each interval or test shown supports a claim; none is "for reference".
- Each derived number is marked as derived wherever it appears, including tiles and chart points.

## Headline

- The headline holds no test name, p-value, or bracketed interval. Count them in the first screen; the count is zero.
- Quoted alone, the headline is still true.

## Render

- The page or chart was rendered in the delivered medium and viewed, not only generated: labels legible, nothing clipped, threshold visible, captions complete, log scales named. A local headless render counts when no viewer is available.

This is a consistency check of the report against its data. A verdict on whether the result may inform a decision belongs to `evaluation-audit`.
