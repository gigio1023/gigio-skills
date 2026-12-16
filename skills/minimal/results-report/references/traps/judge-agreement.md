# Judge Agreement

**Applies when:** a model judge produced the scores, or two raters or judges are compared.

**Compute and write in the trap ledger:** which question is asked (below), the per-class counts, prevalence of each label, and for each criterion whether every item received the same label.

If the computed number shows the trap does not apply, write nothing about it.

## Two different questions

- **Validity:** does the judge match independent reference labels, such as expert human labels? Report the per-class true positive and true negative rates with their counts, on a held-out split. Kappa is not the measure here. [`evaluation-design` judge validation]
- **Reliability:** do two raters of equal standing agree? Report raw agreement beside Cohen's kappa, or Krippendorff's alpha for ordinal labels or more than two raters, with the prevalence stated, because kappa falls when one label dominates even at high raw agreement. [Feinstein and Cicchetti]

## Rules

- A criterion on which every item received the same label carries no agreement information. Exclude it from the agreement figure and name it. Synthetic example: 10 criteria over 20 reports give 200 cells; if 6 criteria are constant, the 95% overall agreement mostly counts the constant cells, and the agreement on the 4 that separated reports is the figure to report.
- Agreement between two judges from one model family is reliability, not validity.
- A difference between two systems smaller than the judge's error rate on the deciding class is not established by that judge.
- State the judge identity per scored row: model snapshot, prompt, rubric, and sampling settings. [`evaluation-design`]
- With few items in the failure class, report its count beside its rate; a true positive rate over 12 failures has a wide interval.

## Chart

A confusion matrix with counts in the cells. Per-criterion agreement as dots, with constant criteria marked and left out of any summary.

See [sources](../sources.md).
