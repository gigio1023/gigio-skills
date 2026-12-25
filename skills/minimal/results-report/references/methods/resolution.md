# Resolution

Read when a result is inconclusive, when a single run decides a pass or fail, or when the report would say "no difference".

- **State what this n could detect.** Give the smallest difference the data could have detected at the chosen level, in the metric's own unit: "with a standard error of 1.5 points on the paired difference, differences under about 4 points would usually go undetected", using about 2.8 standard errors for a two-sided 5% test at 80% power. Use the observed standard error for this approximation. See `evaluation-design` for sizing when available.
- **Do not report observed power.** Power computed from the observed effect is a restatement of the p-value and adds nothing. Use the sensitivity statement above. [Hoenig and Heisey]
- **Count the flips.** The flip count is the number of observations whose change would reverse the verdict. With 2 or fewer, the verdict is "borderline, not resolved". Synthetic example: 47 of 50 passes against a 95% target; one more failure gives 46 of 50, 92%, and one fewer gives 48 of 50, 96%.
- **A perfect score needs a cause before a bound.** Check for an easy set, leaked answers, or a grader that passes everything. If none applies, 50 of 50 still has a one-sided 95% lower bound of 94.2%, so it does not demonstrate a 95% target. The bound is 0.05^(1/n).
- **Inconclusive is not equal.** An interval that includes zero says which differences remain possible; state the largest of them in the metric's unit. "No difference" needs the whole interval inside a margin stated before the data was read.
- **Name the run that would resolve it.** The items, requests, or repeats that would narrow the interval to the decision threshold, as a figure. For run design, consult `evaluation-design` or `load-testing` when available.

See [sources](../sources.md).
