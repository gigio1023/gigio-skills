---
name: research-patterns
description: >
  Set or re-check a research goal, data-construction method, evaluation method or paper framing against what 200-300+ recently accepted papers actually do and avoid, across neighbor dimensions (same task field, purpose, domain, method). Use before committing to a method that looks standard (pairwise accuracy, LLM judge, synthetic personas, generated queries), when restarting a project design, or for "선행연구 패턴으로 방향 다시 잡아줘", "억셉 논문들은 이걸 어떻게 해?", "이 방법이 AI slop인지 판단해줘". NOT for reading one paper or a topic survey without a decision (literature-research), critiquing one claim (idea-critique), or prose editing (clear-writing).
---

# Research Patterns From Accepted Papers

The question is never whether a method is popular. Among accepted papers whose problem resembles ours on a stated dimension, examine how they construct data and evaluate, under which conditions a method appears, what validation they add when they use it, and what they avoid. Acceptance shows a reviewer let a paper through, not that the method is valid; keep meta-studies and methodological critiques beside the counts.

## 1. Frame the decision

Write in one sentence the decision this study informs, the current plan element under test, and what result would change it. List the plan elements to check: research claim, gap, unit of evaluation, data source and construction, label or answer verification, metric, judge, baselines and controls, repetitions and statistics, human study, and release.

## 2. Define neighbor sets

Choose at least three of these dimensions and state the selection rule for each:

| Dimension | Example for an agent benchmark |
| --- | --- |
| Task field | tool-using agents, web or booking agents |
| Purpose | benchmarks claiming a capability gap; diagnostic datasets |
| Domain | travel, e-commerce, personal assistants, localized non-English data |
| Method | stateful end-state grading, contrast sets, abstention evaluation, memory or personalization |
| Venue and window | ACL, EMNLP, NAACL, TACL, ICLR, NeurIPS (incl. Datasets and Benchmarks), ICML; last 24 months |

Target 200-300 unique accepted papers overall, at least 40 per main dimension, with overlaps recorded. Record the query, source list (official proceedings, OpenReview decisions), date, and exclusions. Count only accepted versions and keep preprints separate.

## 3. Reuse before collecting

Check the project's research library or existing coded survey rows first (see [project bindings](references/projects.md) for the expected binding format). Reuse coded rows and full-text notes already present and add only what the new dimensions need. Report how many papers were reused, newly coded, abstract-only, and full-text read.

## 4. Code each paper

Use the fixed [codebook](references/codebook.md). Code decision-critical fields from the full text with page, section, or table locations; mark abstract-only rows. Fan coding out to subagents or delegated workers in waves (one paper list per worker, JSON rows out), then have a second independent worker recode a random 10-15% and report agreement per field. Resolve disagreements on fields that drive a verdict by reading the source.

## 5. Find patterns

For each plan element, report per neighbor set with denominators: how often each option appears, the conditions under which it appears, the validation added when it is used (human agreement, ablation, contamination check), and counterexamples. Absence is a finding only when the set is large enough and the field was coded from full text. Make no acceptance-probability claims from accepted-only samples.

## 6. Check suspected slop

For every plan element listed in [suspected slop candidates](references/slop-candidates.md) or newly suspected, give a verdict from the evidence: common and justified in neighbors; used only with a stated condition or validation; rare; absent; or criticized in meta-studies. Quote the condition. A habit stays a candidate until the corpus settles it; record new candidates with the evidence that raised them.

## 7. Deliver

Write a direction memo, conclusion first: the research goal stated as a claim and the evidence it needs; keep, change, or drop for each plan element with the pattern evidence and paper locations; and open questions as questions. Separate observation (counts, quotes) from inference. Name papers by title and venue. Keep corpora, rows, and notes in the project's research folder, never in a code repository or this skill package.

## Boundaries

Searches use public titles and general terms only; never send private drafts or data to external search services. Model-call spending for coding follows the user's budget rule for that project. A project's own pattern taxonomy, when provided, takes precedence over the seed entries in [suspected slop candidates](references/slop-candidates.md) and [codebook](references/codebook.md).
