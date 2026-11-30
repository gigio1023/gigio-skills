# Headline and Claims

Read when writing the conclusion or any sentence that states a result.

## Strength words

| Word in prose | Evidence required |
| --- | --- |
| Measured | Observed in the stated runs, with n and K |
| Held in every run | K of 3 or more, all on one side, margin larger than the run-to-run range |
| Demonstrated | A stated statistical criterion is met, such as the bound on the exceedance rate |
| Borderline, not resolved | The point estimate passes and the bound does not, or 2 or fewer observations flip the verdict |
| Derived | Computed from measurements under a stated assumption |
| Not measured | No data under the stated condition |

Synthetic borderline case: 2 of 79 requests over the threshold is 2.5%, within the 5% a p95 target allows, while the one-sided 95% upper bound on the exceedance rate is 7.8%. The sentence is "met the p95 target on the point estimate; 79 requests are too few to demonstrate it".

## Verbs that claim more

"Verified", "confirmed", "validated", "proven", and "guaranteed" appear only with the criterion and its result beside them: "met the 2 s p95 target in all 3 runs" says what "verified" would only assert. Their Korean equivalents, such as 검증, 확인, 보장, follow the same rule.

## The headline

| Element | Place |
| --- | --- |
| Answer, deciding condition, strength word | Headline, one or two sentences |
| One number per claim, with its unit | Headline |
| n, K, interval, method name | Evidence line under the headline, or the evidence table |
| Test names, p-values, alternative estimates | Methods section |
| Meaning of marks and intervals | Chart caption |
| Decisions the reader must make | Open questions |

- A headline sentence is written to stay true when quoted alone. The strength word and the condition do that work without notation. [Braintrust eval-report skill, as an idea]
- The condition that limits a claim stays beside the claim: "at up to 32 users on one replica", not a caveat three sections down.
- An inconclusive result is stated as inconclusive with what it rules out, not softened into "slightly better".
- A derived figure in the headline is written as derived, with its assumption in the same sentence; most belong below the headline.
- A caveat appears once, beside the claim it limits, and only when it applies to this data with its number.

See [sources](../sources.md).
