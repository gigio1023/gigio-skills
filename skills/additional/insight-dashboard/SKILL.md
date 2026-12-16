---
name: insight-dashboard
description: >
  Define and verify comparable metrics, denominators, rankings and exports in a dashboard or leaderboard for "rank these results", "check this dashboard's filters", "리더보드 만들어줘" or "대시보드 필터 바꾸면 순위가 틀려", NOT interface styling (frontend-design), statistical analysis of evaluation rows (evaluation-analysis), or a written report (results-report).
---

# Dashboard comparisons

Identify the question the view must answer and the decision that could change with a selection. Preserve the project's data model, language, requested medium and UI tools. For a review, report findings. For a build, implement the comparison in the existing interface or chosen UI stack. Publish only on request.

## Comparison rules

- **Population.** Identify the observation unit, date range, data version, eligible cases and denominator. Track missing, failed, stale and zero values separately. Keep invalid or incomplete runs visible with a reason for exclusion.
- **Eligibility.** Before ranking, compare case IDs, harness and judge versions, scoring definitions and coverage. Equal counts can hide different cases. Compute ranks on unrounded values with a stated tie rule. Keep the ranking metric separate from the current sort column. Label the direction of each metric and keep missing values out of either extreme.
- **Interpretation.** Preserve uncertainty and material subgroup differences. A rank alone cannot establish that two candidates differ reliably. Pair successful-request latency with completion counts so timeouts stay visible. Use [data and comparison](references/data-and-comparison.md) for aggregation, uncertainty and worked arithmetic.
- **Selection.** Recompute the table, chart, heading, explanatory text and copied or exported results from the same selected population and dataset revision. Identify any fixed baseline. Mark stale responses and discard late responses to prior selections. Retain the selected conditions in static output. See [interaction and static delivery](references/interaction-and-static.md).

## Independent checks

Calculate the expected values from the source rows. Check the initial view, a filter that changes the conclusion, an empty selection, and a reset. Verify that the visible comparison, copied text and exported data agree, including eligibility, ties, missing cells and denominators. Repeat after restoring a shared selection if available.

Use the [synthetic leaderboard](references/pattern-examples.md#rank-candidates-on-a-fixed-comparison) when a ranking needs a fixed comparison. A and B tie at 312 of 400. Filtering to 120 multi-hop cases puts C first at 88. E remains excluded because the judge and case set differ. Verify the changed result in the heading and export as well as the table.
