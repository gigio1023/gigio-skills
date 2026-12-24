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
| Sorted thin bars | What is each level? | one system | length from zero | spread between runs |

## Writing `figure-choices.md`

When comparing three candidate encodings for a finding, render all three from real rows onto one comparison sheet at reading width and record a short table in `figure-choices.md`:

- **Question:** the reader's question and one-sentence takeaway.
- **Candidates (3):** mark meaning, axis/position meaning, and what each version hides.
- **Choice:** which candidate won and why the other two were dropped.
- **Reuse rule:** once one figure settles a question type in a document, reuse that encoding across sibling figures of the same type rather than re-running the comparison sheet.
