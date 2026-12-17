# Report Structure

Read when writing a full report. A short chat answer keeps the first and fourth items and drops the rest.

The reader, not the medium, sets the depth. When the owner reads the report to steer work in progress, keep all eight parts: the evidence, the computed number behind each caveat, and the intervals. When the report shares a result with a team, keep the conclusion, the main chart, and the next actions; each limit becomes the strength word of the claim it limits, such as "in one run", and the evidence table, methods, and secondary views move to the full report that the shared page links. A Claude artifact is often the working report and a Notion page often the shared one, but neither always is.

1. **Conclusion.** The answer to the decision question, the condition it depends on, and the strength word, with one number per claim. This is the whole first screen. An evidence line under it gives n, K, the interval, and the exclusions.
2. **Main chart.** The one chart that answers the decision question, with a complete caption.
3. **Evidence table.** One row per compared row: values, n, K, interval, failures, and the conditions columns (model id, route, effort, hardware, config, date). Every prose number traces to this table.
4. **Limits on the claim.** Only the traps that change a claim, each as one sentence with its number, beside or right after the claim it limits. A caveat appears once. The trap ledger and trap tables stay in the working notes; a reader who asks for them gets them in an appendix after the methods.
5. **Secondary views.** Distributions, per-run values, per-category results, ramps.
6. **Not measured.** Conditions the decision needs and the data lacks, each with the run that would close it.
7. **Open questions.** Decisions the reader must make, phrased as questions, such as whether a borderline result is enough for this decision.
8. **Methods and reproduction.** Interval and test names, the scripts and commands, data files and their revisions, seeds, harness and generator versions, and assumptions.

## Rules

- A chronological log of what the analyst did is not a section; the order of work stays in the working notes.
- A recommendation is labelled as a recommendation, and a candidate as a candidate, until the decision maker selects one.
- Section names fit the content, such as "Latency against the 2 s target"; the list above fixes order, not headings.
- Test names, p-values, and alternative estimates go to the methods section, where a reader who wants them finds them.
- Parenthetical statistics inside sentences, such as "(3 runs, 400 requests each)", move to the evidence line or the table.
- The report's language, register, and punctuation follow the writer's profile and `clear-writing`.

See [sources](../sources.md).
