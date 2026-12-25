# Headline and Claims

Read when writing the conclusion or any sentence that states a result.

## Strength words

The strength table in `SKILL.md` is the one definition. Two cases need care.

- A single run supports "observed in one run" or "measured once" however many requests it holds. Requests inside one load-test run, above all a closed-loop run, are not independent units for a claim about the configuration, so no bound, test, or fit over them makes the run "demonstrated".
  - Wrong: "A single closed-loop run demonstrated that 2 replicas serve 120 users within budget (Clopper-Pearson upper bound 1.9%)." / "1회 실행으로 120명 처리가 입증되었다."
  - Right: "In one closed-loop run, 2 replicas kept p95 under 2 s at 120 users. Two more runs would show whether it holds." / "1회 실행에서 2대로 120명 기준 p95 2초 이내를 관측했다."
- "Demonstrated" needs a criterion stated before the data was read and met over independent units: items sampled independently, or 3 or more independent runs.

Synthetic borderline case: 2 of 70 requests over the threshold is 2.9%, within the 5% a p95 target allows, while the one-sided 95% upper bound on the exceedance rate is 8.7%. The sentence is "met the p95 target on the point estimate; 70 requests are too few to show it".

## Verbs that claim more

"Verified", "confirmed", "validated", "proven", and "guaranteed" appear only with the criterion and its result beside them: "met the 2 s p95 target in all 3 runs" says what "verified" would only assert. Their Korean equivalents, such as 검증, 확인, 입증, 보장, follow the same rule.

## The headline

| Element | Place |
| --- | --- |
| Answer, its cause, deciding condition, strength word | Headline, two or three sentences |
| One number per claim, with its unit | Headline |
| n, K, exclusions | Evidence line under the headline, or the evidence table |
| Interval and test names, p-values, alternative estimates | Methods section |
| Meaning of marks and intervals | Chart caption |
| Decisions the reader must make | Open questions |

- A headline sentence is written to stay true when quoted alone. The strength word and the condition do that work without notation. [Braintrust eval-report skill, as an idea]
- The condition that limits a claim stays beside the claim: "at up to 32 users on one replica", not a caveat three sections down.
- An inconclusive result is stated as inconclusive with what it rules out, not softened into "slightly better".
- A derived figure in the headline is written as derived, with its assumption in the same sentence; most belong below the headline.
- A caveat appears once, beside the claim it limits, and only when it applies to this data with its number.

See [sources](../sources.md).
