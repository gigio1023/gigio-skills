# Run gate

Keep one filled copy in the run folder. Complete it before any run that spends money, requires an accelerator, or widens a pilot to the full matrix. A quick probe inside an approved budget needs lines 2 and 3 only.

| Line | Record before launching | Stop condition |
| --- | --- | --- |
| 1. Decision | The choice this run can change, the smallest effect that changes it, and the action on a null result | The action is identical for every possible outcome |
| 2. Conditions | One row per arm: resolved model snapshot, route, effort, prompt and tool hash, dataset and environment version, harness commit, and limits; mark the studied factor | An unmarked field differs across arms and is not declared part of the treatment |
| 3. Scoring path | Expected vs. actual verdict on six probes: known-good, plausible wrong, borderline, empty, malformed, and timed-out | Any probe verdict differs from expectation |
| 4. Floor and ceiling | Pilot scores of a reference solution, a trivial policy (e.g., always refuse), and the strongest available model | Reference fails unexplained, trivial policy passes, or headroom is smaller than line 1 needs |
| 5. Blind grading | Results of the blinding checks below | System identity leaks, or grader noise approaches the line 1 difference |
| 6. Read sample | Run 20 items through every arm once; read five passes and five failures directly and name each cause | Any failure traces to the harness, data corruption, or grader bug |
| 7. Scale | Independent item count, repeat count, estimated cost, wall time, and early-stop rule | The budget cannot resolve the line 1 difference |
| 8. Verdict | `go` or `stop`, accepted risks, decision owner, and date | Any stop condition above remains unresolved |

## Blind grading

- Strip system names, vendor phrasing, and local paths from everything shown to human or model graders; shuffle item order per sample.
- **A/A noise check.** Submit identical outputs under two system labels; the observed score gap estimates grader noise.
- **Swap check (pairwise grading).** Score both A/B and B/A orders and report the share of flipped verdicts.
- **Human label check.** Compare grader verdicts against human labels recorded before seeing the grader output; report false passes and false failures with counts.

## After the run

`results-report` starts from the conditions table in line 2, carries accepted risks from line 8 into the report limits, and names every blank line. Items inspected during line 6 stay out of the confirmatory evaluation set.
