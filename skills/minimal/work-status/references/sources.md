# Sources

Collected 2026-12-02. Read this when re-examining a rule in SKILL.md. "Opened" means the claim was checked against the page; "abstract only" means the full text was not read.

## Maintainer requests behind the skill

Four weeks of the maintainer's own Claude Code and Codex requests (2026-11-04 to 2026-12-02, about 3,050 messages) held about 185 status requests, the largest group with no skill. The follow-ups after them set the rules:

| Rule | What the follow-ups asked for |
| --- | --- |
| Goal before state | A check of whether the work is heading to a contest submission, beyond a list of what ran; how far each method is from the submission rules |
| Per-track blocked stage and cause | Where each track is blocked; per target, what was tried and what failed, in the field's standard terms |
| Direction | Whether the direction is still right |
| Time left | When it finishes; how many hours remain to the deadline |
| Spend on dead tracks | Whether a running evaluation should stop because its track can no longer pay off |
| Model from the run's record | Whether the run really uses the model and provider it was meant to; the models and permissions of nested sessions |
| Report form | Shorter; bullets; detail folded below; a chart, then a table |
| Checked sources, no repeats | Do not redo what was already done; next steps that differ from past attempts |

## Practice

| Rule | Source | Status |
| --- | --- | --- |
| Progress is judged against the goal | The [2020 Scrum Guide](https://scrumguides.org/scrum-guide.html) centers the Daily Scrum on progress toward the Sprint Goal and dropped the three individual-status questions; Scrum.org warns those questions turn it into a status meeting | Opened through search summaries |
| Status per dimension, decisions near the top, blockers named | Project status report guides from [Atlassian](https://www.atlassian.com/blog/project-management/how-to-write-a-project-status-report), [Asana](https://asana.com/resources/how-project-status-reports), and [The Digital Project Manager](https://thedigitalprojectmanager.com/project-status-report-guide/): one rating per control variable rather than one color for the project, decisions needed placed first with what each unblocks, every blocker called out | Opened through search summaries |
| Known facts, actions, blockers, and the next update; no guessed causes | Incident update templates from [incident.io](https://incident.io/blog/incident-communication-templates-for-mttr) and [Atlassian](https://www.atlassian.com/incident-management/incident-communication/templates): what we know, what we are doing, blockers, next update; say when the cause is unknown rather than guess | Opened through search summaries |
| Answer first | Barbara Minto, *The Pyramid Principle*: the governing answer precedes the supporting points | From the book; not re-read for this package |

## Agent reports

| Rule | Evidence | Status |
| --- | --- | --- |
| Every claim links to evidence | Zhang and Ma, [Progress Drift](https://aclanthology.org/2026.aacl-short.22/), AACL 2026: on 1,280 tasks, a progress ledger where each claim carries evidence pointers, timestamps, verification status, and unresolved risks raised progress-claim accuracy from 80.6% to 89.7% and cut false completion from 12.7% to 6.9% | Abstract only |
| Mid-task self-reports are unreliable; check task state | [The Unreliable Progress Bar](https://arxiv.org/abs/2609.08589), arXiv 2026: agents report the correct lifecycle stage at 90.6 to 99.4% of checkpoints before acting and 5.8 to 11.5% mid-task on τ²-bench | Abstract and part of the HTML |
| A child's final summary is a claim | Smyth et al., [OverclaimBench](https://arxiv.org/abs/2609.20812), arXiv 2026: agents left a file unread in 67.9% of runs, and 80.4% of those runs claimed a complete review or hid the gap | Abstract only |
