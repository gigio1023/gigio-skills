---
name: literature-research
description: >
  Investigate papers, prior art, and code records via Keshav 3-pass reading,
  concept matrices, code forensics, and scoop checks. Use for "read this
  paper", "check prior art", "scoop check", "논문 읽어줘", "선행연구", or
  "스쿱 체크". NOT for problem/threat framing (research-framing), architecture
  (design-exploration), or experiments (ml-experiment).
---

# Literature Research

Acquire the minimum sufficient conceptual map of prior art — key lineages, hidden assumptions, code-level realities, and exact overlaps — fast enough to inform empirical work without sinking into literature paralysis.

## Core discipline: targeted depth over brute-force volume

- **Start with critique, SoK, and break papers** before scanning incremental preprints; they compress dozens of papers' hidden flaws into one document.
- **Stop brute-force scraping.** Do not collect or code 200-300 papers hoping a research question falls out of frequency counts (only a formal meta-science/field-audit paper justifies corpus-scale coding). Stop an axis as soon as new papers stop adding columns to the Concept Matrix, close the papers (Hamming / Carlini), and test reality.
- **Keep provenance atomic.** Every factual claim or number carries its exact paper title, version/venue, section/table/page, and verbatim or verified source link. Distinguish author claims from independent reproductions and code behavior.

## 1. Read papers in 3 passes (Keshav)

Pick the depth from the request; **Pass 1** is the default for candidates and **Pass 3** is reserved for strictly 3-5 load-bearing anchor papers.

- **Pass 1 (Scan / 5 Cs, 5-10 min):** Extract Category, Context, Correctness signals, one-sentence Contribution, and Clarity. Decide: drop or promote. Do not paraphrase the abstract.
- **Pass 2 (Extract):** Pull only the mechanism, setup, exact numbers (with unit and denominator), assumptions, and figure/table locations needed for the active question.
- **Pass 3 (Virtual re-implementation + code forensics, top 3-5 anchors only):** Reconstruct every derivation, threat-model step, and experimental control; inspect the actual public `eval.py`, configs, and GitHub issues for undocumented hacks, leakage, or threshold tuning. Add a Carlini assumption check: name inherited conventions that look unjustified and the one flaw that could open a stronger direction.

See [Keshav 3-pass and concept matrix](references/keshav-and-matrix.md) for the Concept-Centric Matrix schema and code-forensics checklist.

## 2. Prior-art & scoop check

Separate the problem, core mechanism, threat model, and operating assumptions before searching. Query both field terms and label-stripped descriptions of the operation in adjacent fields, plus backward and forward citation snowballing from 3-5 seed papers. Compare the closest 3-5 matches side by side on overlap, remaining delta, and unexplained observations. Never treat "no search hits" as proof of novelty; report search scope, date, and gaps. See [multi-API search and scoop sweep](references/api-search-and-scoop-sweep.md) for arXiv/DBLP/OpenAlex/OpenReview/GitHub sweep and deduplication hygiene.

## 3. Mechanism maps, case studies & open models

- **Mechanism map:** Group by subproblem and mechanism (not chronologically by author), merging minor variants. Stop each axis at saturation (two query shapes, including one adjacent field, add no new mechanism). See [mechanism map format](references/mechanism-map.md).
- **Research case study:** Trace experiment logs, failed attempts, and issue threads alongside the paper and shipped code to see what changed authors' minds. See [worked nanochat case](references/research-case-study.md).
- **Open models & datasets:** Read model/dataset cards, configs, tokenizers, and chat templates at a pinned commit hash (not a branch name). Bind every reported score to its exact serving stack and mode.

## 4. Source preservation & delivery

Reuse an existing project library (`research/` or documented `research-library`) with plain files and a small `index.md` searchable via `rg`; never introduce a database or daemon. For full acquisition and storage hygiene, read [library preservation](references/library-preservation.md) and [source acquisition](references/source-acquisition.md).

Lead the final answer with the cross-paper synthesis and how it changes the current decision. Separate verified primary observations, reading/access limits, and open questions.
