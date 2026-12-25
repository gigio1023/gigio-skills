---
name: credo-paper-plan
description: "Plan or critique a paper's argument, map claims to evidence, storyboard figures or plan replies to peer reviews. Invoke by name for 'plan the paper', 'respond to reviewers', '논문 구성 잡아줘' or '심사평 답변 준비해줘'. NOT for framing a research problem (research-framing), drafting paper sections (paper-writing), line editing (clear-writing) or submission checks (credo-release)."
disable-model-invocation: true
---

# Paper Plan

Produce an argument and Claim-Evidence Map the author can draft from, or critique a manuscript against its intended argument and venue bar. Adapted from the writing sections of Carlini's [research essay](https://nicholas.carlini.com/writing/2026/how-to-win-a-best-paper-award.html). Keep the author's chosen research direction fixed unless they ask to reconsider it.

Scope: a paper, or a section of one, whose argument the author will defend to peer reviewers, at any distance from its deadline. A report, design document, or product write-up belongs to `clear-writing` or `results-report`, not a paper plan.

Use existing evidence and decisions. Ask one consequential missing question at a time when the user wants an interview; otherwise propose a plan with unresolved choices clearly identified. Do not require another interview for information already available.

## Venue archetype and editorial architecture

Before outlining sections, read [venue architecture](references/venue-architecture.md) to lock in:

- **Paper archetype and venue slots:** match structure to what the evidence proves (ML/AI Method or System, Security Attack/Break, Security/Safety Defense with mandatory 6-element Threat Model + Kerckhoffs + adaptive attacks + utility/overhead, Benchmark/Resource, Empirical/Measurement, SoK, or Theory), including Security/SaTML slots (Threat Model, Adaptive Attack & Eval Validity, Ethics/Menlo/CVD, Artifact Availability) when applicable.
- **Seven editorial architecture questions:** settle research tension, contribution delta (with method name stripped), claim-evidence match, meaningful comparison (held fixed vs varied plus compute/query budget), conditions beside conclusions, demonstrated vs planned vs released scope, and bounded lesson.

## Plan the argument

- **Idea and reader:** state the one idea and the reader's starting understanding (default: the author six months ago unless the project names another). Multiple related results can support one argument; an "and" is not by itself evidence of two papers.
- **Claims and evidence:** build a **Claim-Evidence Map** with one row per claim: the claim, its exact evidence artifact, assumptions and scope, comparator/control, and target section. Every abstract claim has a row. Match evidence to claim type (causal -> isolating comparison; generality -> varied conditions; improvement -> credible budget-matched baseline; theoretical -> proof with stated assumptions; qualitative -> traceable analysis). Narrow or mark unresolved any claim lacking matching evidence.
- **Closest prior work:** state what the paper adds beyond each closest precedent—including the same mechanism under a different name—grounded in delivered results rather than introduction promises. Keep unverified novelty claims marked pending a prior-art check (`literature-research`).
- **Introduction and sections:** start where the reader stands, assign each section a distinct job, and omit sections that do no work for the argument. Preserve mechanism and evidence before trimming words; when a claim is heretical, lay out the evidence and let the reader reach it.
- **Figures:** storyboard the comparisons carrying the argument—question answered, comparison held fixed, and caveat the caption must carry so each figure reads cleanly from its caption alone.
- **Abstract and conclusion:** draft the abstract at evidence strength (problem, concrete contribution, established result with conditions, bounded significance), separating intended claims from completed results. End the conclusion with the bounded "so what", not the abstract in past tense.
- **Unresolved work:** name the smallest discriminating experiment for each material gap, or narrow the claim. Keep requested experiments strictly distinct from completed ones.

## Consistency across the manuscript

Trace every major claim from title and abstract to its backing table, figure, caption, and comparison. Verify that model, checkpoint, data source, population, intervention, and evaluation conditions agree. If evidence covers only synthetic tasks or leaves the mechanism open, narrow general and causal language in the title and abstract too.

## Critique, rebuttal, and post-rejection triage

- **Draft critique:** identify concrete mismatches against the intended reader and argument (location, observation, criterion, requested change) without rewriting unrequested prose.
- **Pre-submission stress test:** follow [venue architecture](references/venue-architecture.md) to run Carlini's fresh-context strongest-rejection-argument check (draft files only, no conversation summary, no scores; mark points answered / partly answered / unresolved) alongside the **5-reviewer adversarial lens** (Time-Starved Skimmer, Threat-Model Pedant, Baseline Chaser, Territorial Specialist, Constructive Champion).
- **Reviews and rejections:** for incoming peer reviews, use [peer-review response](references/peer-review-response.md) to plan a dual-audience response (Reviewers + Area Chair / PC Chair) that quotes decisive objections accurately. For a rejected manuscript, apply the post-rejection triage in [venue architecture](references/venue-architecture.md) to separate weak premise, missing comparison, rival explanation, and communication failure before revising. The author decides whether to revise, resubmit, or stop.

Return the outline, Claim-Evidence Map, figure storyboard, critique, or rebuttal plan and stop at planning when that is the request. Hand off LaTeX/Markdown section drafting to `paper-writing`, sentence-level prose revision to `clear-writing`, plotting to `gigio-figures`, and pre-submission checks to `credo-release`.
