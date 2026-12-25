# Pre-Release Consistency, Citation, and Artifact Audit

Run these semantic audits alongside `scripts/check_tex.py` on the exact same manuscript revision and compiled PDF. All examples below are synthetic.

## Contents

- [1. Seven-surface numerical drift audit](#1-seven-surface-numerical-drift-audit)
- [2. Terminology, notation, and responsibility audit](#2-terminology-notation-and-responsibility-audit)
- [3. Citation and bibliography grounding](#3-citation-and-bibliography-grounding)
- [4. Artifact, reproducibility, and template-rule audit](#4-artifact-reproducibility-and-template-rule-audit)
- [5. Synthetic P0 / P1 / P2 calibration examples](#5-synthetic-p0--p1--p2-calibration-examples)

## 1. Seven-surface numerical drift audit

Late reruns and table edits routinely leave stale numbers on one or more surfaces. Reconcile every headline metric, denominator ($n$), repeat count ($K$), baseline value, and delta across all seven surfaces:

| Surface | What to reconcile | Common drift failure |
| --- | --- | --- |
| **1. Abstract** | Headline gains, dataset counts, primary caveat | Old rerun percentage left after a table update |
| **2. Main Prose (Intro & Eval)** | Contributions numbers, ablation deltas, latency/overhead figures | Relative % reduction confused with percentage-point drop |
| **3. Tables** | Raw values, bolding of best entries, footnotes, denominators | Bold marker on a row that is no longer highest, or $n$ changed |
| **4. Plots / Figures** | Axis limits, direct value labels, plotted baseline points | Re-exported CSV updated Table 1 while Figure 2 still uses an earlier run |
| **5. Captions** | Conditions, sample size, baseline name, error-bar definition | Caption claims "95% CI across 5 seeds" when plot shows min–max over 3 runs |
| **6. Appendix** | Full breakdowns, hyperparameter counts, extended ablations | Appendix totals do not sum to main-paper $n$ |
| **7. Conclusion** | Final summary figures and scope bounds | Conclusion drops a failure-regime qualifier present in Section 5 |

Check rounding consistency (e.g., 1 decimal place throughout a table) and verify that directionality arrows ($\uparrow$ / $\downarrow$) match each metric.

## 2. Terminology, notation, and responsibility audit

- **Undefined or overloaded symbols:** verify every symbol in equations, algorithms, and tables is defined on first use and never reused with two meanings (e.g., $\tau$ as both temperature and latency threshold).
- **Stale codenames & opaque aliases:** scrub internal project codenames, branch tags, experiment IDs (`exp_v4_final`), and opaque labels (`Config-X`, `Method 1`) in favor of consistent descriptive names defined in Method.
- **Responsibility misattribution:** verify that prose attributes behavior to the component that actually executes it. Never credit the neural model for abstentions, refusals, retries, schema enforcement, or latency caps implemented by deterministic harness logic or an external verifier.

## 3. Citation and bibliography grounding

- **Key integrity (`--bib`):** resolve every missing citation key (`P0`) and duplicate `.bib` key (`P0`); prune or verify unused `.bib` entries (`P2`).
- **arXiv-to-venue upgrades:** check every `info` arXiv-only entry from `check_tex.py --bib`. Whenever a cited preprint has been published at a peer-reviewed conference or journal, update the `.bib` record to the canonical published venue, year, and pages/DOI before submission or camera-ready.
- **DOI / Crossref / arXiv resolution hygiene:** verify author names, publication year, venue name, and exact title against the primary record (Crossref, DBLP, ACL Anthology, IEEE Xplore, or arXiv). Never accept bibliography fields generated from memory without verification.
- **Cited-claim passage alignment:** confirm that the cited paper actually establishes the claim attributed to it in your sentence (prevent misattributed baselines, reversed findings, or citing a survey for a specific primary theorem).

## 4. Artifact, reproducibility, and template-rule audit

- **Public URL & license claims:**
  - *Blind submission:* verify zero identifying repository links (`github.com/`, `gitlab.com/`, `huggingface.co/`), personal handles, or grant numbers; if linking code, verify an anonymized archive resolves without exposing commit authors.
  - *Camera-ready / arXiv / AE:* check claimed public repository/dataset/DOI links with an unauthenticated request (`curl -I` or browser incognito) and confirm the claimed SPDX license file actually exists in the artifact.
- **Template tampering:** reject negative `\vspace{-...}`, `\baselinestretch` / `\linespread` compression, altered margins, or shrunk bibliography fonts that violate CFP formatting rules (`P1`, or `P0` on desk-reject venues).
- **Physical vs content-limit page split:** record total physical pages from `pdfinfo` separately from the venue's **content page limit** (check exact current CFP rules for whether References, Ethics/Broader Impact, Reproducibility Checklist, and Appendices sit outside the main page cap).

## 5. Synthetic P0 / P1 / P2 calibration examples

Use these synthetic cases to calibrate severity rankings consistently:

1. **P0 — Cross-surface numerical contradiction:** Abstract claims *"reduces bypass rate by 42% across 500 prompts"*, whereas Table 2 reports a drop from `54.0%` to `36.0%` (`-18.0` percentage points / `-33.3%` relative) on `n = 480` valid prompts after excluding 20 parser errors. *Action:* block release until Abstract, Table 2, and prose reconcile to the exact verified denominator and delta.
2. **P0 — Anonymity leak in blind draft:** Footnote 4 links to `https://github.com/alice-lab/synth-guard` and a build comment is uncommented on `\thanks{Supported by Grant No. 12345}`. *Action:* block submission; replace with anonymized artifact link and comment out funding block for blind review.
3. **P1 — Responsibility misattribution + stale notation:** Section 4 states *"the model reliably refuses malformed JSON tool calls"*, whereas the evaluation script rejects invalid JSON deterministically before invoking the tool; meanwhile $\lambda$ denotes both the KL penalty in Eq. (2) and the query budget in Section 5. *Action:* attribute syntax rejection to the harness verifier and rename one symbol.
4. **P1 — Unverified arXiv citations with published versions:** Four `.bib` entries cite 2023 arXiv preprints that appeared in 2024 peer-reviewed proceedings, and one citation attributes an adaptive-attack lower bound to a paper that only tested static prompts. *Action:* upgrade `.bib` metadata from primary records and align the prose claim to the cited passage.
5. **P2 — Asset & bibliography hygiene:** Figure 3 embeds a raster `latency_plot.png` at `\includegraphics[width=12cm]` (overflowing a 3.25 in column) and `refs.bib` retains three unused draft entries. *Action:* re-export as vector PDF via `gigio-figures` (`mode="paper"`, `width="paper-col"`, `pdf=True`), use `\linewidth`, and prune unused keys.
