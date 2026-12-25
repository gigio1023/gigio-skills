# Keshav 3-Pass Reading, Concept Matrix & Code Forensics

## Three-Pass Protocol (Keshav 2007)

1. **Pass 1 (5-10 min — 5 Cs triage):** Read title, abstract, introduction, headings, and conclusion. Record *Category, Context, Correctness red flags, Contribution (1 sentence), Clarity*. Drop >70% of candidates here.
2. **Pass 2 (<=1 h — claim & evidence extraction):** Inspect figures, tables, threat model, and core equations; mark key cited predecessors for backward snowballing. Skip proofs unless decisive.
3. **Pass 3 (strictly 3-5 anchor papers — virtual re-implementation):** Mentally rebuild the method and evaluation from scratch under the authors' assumptions. List every hidden assumption, unstated hyperparameter, or missing control.

## Concept-Centric Synthesis Matrix (Webster & Watson 2002)

Organize literature by **concepts and assumptions**, never as an author-by-author chronological list:

| Paper (Venue/Year) | Core Mechanism | Threat Model / Regime | Key Hidden Assumption | Evaluation Weakness | Code Verified? |
| --- | --- | --- | --- | --- | --- |
| Anchor 1 | ... | ... | ... | ... | Yes (`eval.py` L42) |

**Stopping rule:** Freeze literature expansion as soon as the last 5-10 papers stop adding a new *column* or breaking an existing assumption in the matrix.

## Artifact & Code Forensics Checklist (Top 3-5 Anchors)

Before citing an anchor paper's headline number or adopting its baseline, inspect its public repository:
- Check `eval.py` / scoring scripts for test-set threshold tuning, prompt-template leaks, or silent exception swallowing.
- Compare reported defaults in the paper against actual launch scripts (seeds, tuning budgets, excluded items, model revisions).
- Scan GitHub Issues/PRs for failed reproductions or retracted claims.
- Record the exact commit hash inspected and keep verbatim code/table locations beside claims (`PaperQA2` atomic provenance).
