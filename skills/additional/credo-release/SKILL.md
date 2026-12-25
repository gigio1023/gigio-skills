---
name: credo-release
description: "Audit a LaTeX paper for conference submission, camera-ready delivery, or arXiv upload and report P0–P3 findings plus checked/open release status. Invoke by name for 'lint the TeX', 'check this submission', '논문 제출 전 확인해줘' or '최종본 점검해줘'. NOT for planning the paper argument (credo-paper-plan), drafting sections (paper-writing), auditing an external report (evaluation-audit) or submitting without authorization."
disable-model-invocation: true
---

# Credo: Release

Return a **report-only** pre-release audit ranked **P0 / P1 / P2 / P3**, paired with a `checked / confirmed by author / open / n/a` release table. Switch to fix mode only when the author explicitly authorizes edits. Adapted from Carlini's [Research Paper Release Checklist](https://nicholas.carlini.com/writing/2022/paper-release-checklist.html); see [coverage](references/coverage.md) for the bundled scanner's exact scope and limits.

Scope: a paper or preprint headed to a peer-reviewed venue, artifact evaluation, or arXiv. A customer, technical, or internal evaluation report typeset in LaTeX goes to `evaluation-audit`, though `scripts/check_tex.py` can still lint its source on request.

## 1. Automated source, bibliography, and PDF checks

From this skill directory (Python 3.10+, standard library only):

```bash
# Prefer uv; fall back to system python3 when uv is unavailable
uv run --no-project python scripts/check_tex.py path/to/main.tex --log path/to/main.log --bib path/to/refs.bib
uv run --no-project python scripts/check_tex.py path/to/main.tex --blind --author "Author Name" --forbid "InternalProject"
uv run --no-project python scripts/check_tex.py path/to/main.tex --pdf path/to/main.pdf
```

The script follows `\input` and `\include`, strips `%` comments, and emits `severity<TAB>file:line<TAB>message` plus a summary. Exit `1` means at least one error finding; `2` means invalid usage. It checks:

- **Markers & text hygiene:** merge conflicts, open `TODO` / `FIXME` / `XXX` / `\todo` / `\fixme` markers, leftover `\figplaceholder` / `\FigPlan`, doubled words, `..`, `??`, commented acknowledgments, and abstract macros.
- **Float & label integrity:** missing `\caption` or `\label` in figures/tables, duplicate `\label`, unreferenced figure/table labels, raster plot-like `.png`/`.jpg` assets, and absolute `\includegraphics` widths instead of `\linewidth`/`\textwidth`.
- **Bibliography (`--bib`):** unresolved citation keys, duplicate `.bib` keys, unused `.bib` entries, and arXiv-only preprints to verify for published venue versions.
- **Anonymity & leaks (`--blind`, `--author`, `--forbid`):** author names, raw `github.com/` / `gitlab.com/` / `huggingface.co/` URLs, local filesystem paths, active uncommented `\acks` / `\thanks` / grant lines, and user-supplied forbidden patterns.
- **Template & build hygiene (`--log`, `--pdf`):** build-log errors/warnings/undefined references, negative `\vspace` or `\baselinestretch` overrides, and (when `pdfinfo`/`pdffonts` are installed) physical page counts, Type 3 fonts, and unembedded fonts. When PDF binaries are absent, the script logs an `info` skip rather than a false pass.

Report the exact command run and every actionable finding. Rerun affected checks after authorized edits. If Python is unavailable, use the manual alternatives in [coverage](references/coverage.md) and state the narrower scope.

## 2. Consistency, grounding, and checklist audit

Run the semantic checks in [consistency audit](references/consistency-audit.md) across the same revision as the build log and PDF:

- **7-surface numerical drift:** reconcile headline metrics, denominators, repeat counts ($K$), and baseline deltas across Abstract, Main Prose, Tables, Plots, Captions, Appendix, and Conclusion.
- **Terminology, notation & responsibility:** catch undefined/overloaded symbols, stale internal codenames, and crediting the model for deterministic harness or verifier logic.
- **Citation & bibliography grounding:** verify DOI/Crossref/arXiv metadata, upgrade arXiv preprints to published venue entries where available, and confirm each cited paper actually supports the attributed claim.
- **Artifact, reproducibility & template rules:** verify public URL/license claims unauthenticated (or anonymized for blind review), reject margin/spacing hacks, and separate physical pages from content-limit pages per the current CFP.

Walk through [the release checklist](references/manual-checklist.md) for the actual target mode (conference blind submission, camera-ready, Artifact Evaluation badge, Ethics/CVD, or arXiv upload).

## 3. Severity ranking, status ledger, and authority

Rank all findings by submission consequence:

- **P0 (Release Blocker):** broken anonymity, fabricated or missing citations, numerical contradictions across surfaces, LaTeX build errors, Type 3 or unembedded fonts on strict venues, page-limit violations, leftover draft markers/placeholders.
- **P1 (High-Risk Reviewer Trap):** claim-evidence drift, stale codenames or undefined notation, responsibility misattribution, unreferenced floats, negative `\vspace` template hacks, outdated arXiv citations with published versions.
- **P2 (Polish & Hygiene):** doubled words, punctuation slips (`..`, `??`), unused `.bib` entries, raster plot files, absolute `\includegraphics` widths, orphan/widow layout defects.
- **P3 (Optional Enhancement):** secondary caption tightening or appendix cross-reference polish.

Pair the ranked list with a compact status table recording `checked` (with exact observation), `confirmed by author` (only from an explicit author answer), `open` (unresolved or missing artifact), or `n/a` (with reason). Never infer rendered layout from source alone or claim another-machine verification from one local build. Bundle human-only attestations (authorship approval, CVD status, venue declarations) once at the end.

**Authority boundary:** report-only by default. A release audit never authorizes rewriting prose, modifying templates, uploading files, or certifying submission on the author's behalf; enter fix mode only for explicitly requested edits and re-verify afterward.
