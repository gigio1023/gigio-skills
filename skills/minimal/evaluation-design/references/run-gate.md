# Run gate

Keep one filled copy in the run folder. Complete the universal checks before any run that spends money, requires an accelerator, or widens a pilot to a larger matrix. Mark any conditional check `N/A` with a one-line reason when it does not apply (for example, deterministic training runs, small datasets, or exploratory smoke pilots).

## Universal launch checks

| Line | Record before launching | Stop condition |
| --- | --- | --- |
| 1. Decision | The choice this run can change, the smallest effect that changes it, and the action on a null result | The action is identical for every possible outcome |
| 2. Conditions | One row per compared configuration: resolved model snapshot, route, effort, prompt and tool hash, dataset and environment version, harness commit, and limits; mark the studied factor | An unmarked field differs across compared rows and is not declared part of the treatment |
| 3. Scale & budget | Independent item count, repeat count, estimated cost, wall time, and early-stop rule | The budget cannot resolve the line 1 difference |
| 4. Verdict | `go` or `stop`, accepted risks, decision owner, and date | Any applicable stop condition remains unresolved |

## Conditional checks (mark `N/A` with reason when not applicable)

| Line | Applies when | Record before launching | Stop condition |
| --- | --- | --- | --- |
| 5. Scoring path | Automated evaluator or learned grader is used | Expected vs. actual verdict on relevant probes (known-good, plausible wrong, empty, malformed, timed-out) | Any probe verdict differs from expectation |
| 6. Floor and ceiling | Benchmark or capability comparison (skip on initial smoke pilot) | Pilot scores of a reference solution, a trivial policy (e.g., always refuse), and a strong baseline | Reference fails unexplained, trivial policy passes, or headroom is smaller than line 1 needs |
| 7. Blind grading | Human or LLM judge grades compared outputs | Blinding checks below (`A/A` noise, order swap, human label spot-check) | System identity leaks, or grader noise approaches the line 1 difference |
| 8. Read sample | Expanding from pilot to full matrix (`>= 20` items) | Inspect a small sample (up to 20 items, reading observed passes and failures directly; skip missing class on flawless smoke runs) | Any failure traces to harness, data corruption, or grader bug |

## Blind grading (when line 7 applies)

- Strip system names, vendor phrasing, and local paths from everything shown to human or model graders; shuffle item order per sample.
- **A/A noise check.** Submit identical outputs under two labels; the observed score gap estimates grader noise.
- **Swap check (pairwise grading).** Score both A/B and B/A orders and report the share of flipped verdicts.
- **Human label check.** Compare grader verdicts against human labels recorded before seeing the grader output; report false passes and false failures with counts.

## After the run

`results-report` starts from the conditions table in line 2, carries accepted risks from line 4 into the report limits, and names every blank or `N/A` line. Items inspected during line 8 stay out of the confirmatory evaluation set.
