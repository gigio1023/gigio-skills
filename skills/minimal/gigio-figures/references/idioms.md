# Idioms

Use these idioms as starting points when comparing three encodings for a finding. Draw at least one version that is not listed here whenever the data has a specific structure or mechanism. For metric lookups or routine scans, prefer a table or sorted thin bars from zero without inventing a new form.

| Idiom | Reader asks | One mark is | Position means | It hides |
| --- | --- | --- | --- | --- |
| Grouped matrix with repeats | Do two methods find the same items? | one item in one run | columns grouped by who found it | why an item was missed |
| Segmented strip | Did more spend buy more? | one result | strip is total spend, segment width is unit cost | timing |
| Unit field (waffle) | How much of this pile is useful? | one ticket or item | area grouped by verdict | exact shares |
| Split panel with a boundary | Before or after the boundary? | one event | side of the dividing wall | time |
| Dependency diagram with milestones | Which decision blocks which date? | one task, one link | decisions left, dates down the spine | effort per task |
| Lane timeline | When did runs stop and results arrive? | one run per lane, one dot per result | shared time axis | what was found |
| Log strip plot with bands | Do groups differ by orders of magnitude? | one run | log axis, one row per group | small differences |
| Step line of best so far | What is best at each price? | one system | log cost against score (frontier) | uncertainty |
| Small scenes | What happened, in the record's words? | one recorded event | sequence order | duration |
| Heatmap with white gutters | Where do two factors interact? | one cell | row by column | `n` unless printed |
| Baseline + delta stacked bar | How much did the intervention add? | baseline + incremental segment | length from zero (`viz_theme.delta_bars`) | per-item variance |
| Quantile dotplot | How likely is a threshold breach? | one dot = `1/k` probability mass | stacked horizontal bins (`viz_theme.quantile_dotplot`) | exact tail extremes |
| Sorted thin bars | What is each level? | one system | length from zero | spread between runs |

## Runnable golden starters

Five tested bespoke starters live in [starters.py](../scripts/starters.py) (`segmented_strip`, `unit_field`, `grouped_repeat_matrix` in dark mode, `lane_timeline`, and a two-panel `paper_grid` combining `delta_bars` and `quantile_dotplot` with vector PDF export). Run `uv run --no-project scripts/starters.py out_dir` (or system `python3 scripts/starters.py out_dir` when `uv` is unavailable) to inspect working code and zero-error `.figure.json` records before adapting a form to real data.

## Writing `figure-choices.md`

When comparing three candidate encodings for a finding, render all three from real rows onto one comparison sheet at reading width and record a short table in `figure-choices.md`:

- **Question:** the reader's question and one-sentence takeaway.
- **Candidates (3):** mark meaning, axis/position meaning, and what each version hides.
- **Choice:** which candidate won and why the other two were dropped.
- **Reuse rule:** once one figure settles a question type in a document, reuse that encoding across sibling figures of the same type rather than re-running the comparison sheet.
- **Glyph & run-order integrity:** never reuse the exact same geometric glyph (such as identical squares) for two different denominators across panels of one figure; in repeat matrices and waffle rows, preserve chronological run order (`R1, R2, R3`) instead of sorting rows descending.
