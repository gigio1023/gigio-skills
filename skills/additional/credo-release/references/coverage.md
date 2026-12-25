# Coverage of Pre-Release Checks (`scripts/check_tex.py`)

Carlini's [Research Paper Release Checklist](https://nicholas.carlini.com/writing/2022/paper-release-checklist.html) (2022-01-30) and the expanded release workflow combine mechanical checks with artifact inspection and human attestation. This table maps what `scripts/check_tex.py` automates, its severity levels, and what stays manual.

## Contents

- [Automated by `scripts/check_tex.py`](#automated-by-scriptscheck_texpy)
- [Pattern rules and exclusions](#pattern-rules-and-exclusions)
- [Outside the bundled scanner](#outside-the-bundled-scanner)
- [Manual equivalents when Python is unavailable](#manual-equivalents-when-python-is-unavailable)

## Automated by `scripts/check_tex.py`

| Release item | CLI flag / scope | Script check | Severity | Limits |
| --- | --- | --- | --- | --- |
| Paper title verification | default | Prints `\title{}` text | info | Correctness vs portal form remains manual |
| Open author notes & placeholders | default | `TODO`/`FIXME`/`XXX` whole words, `\todo`/`\fixme`, `\figplaceholder`, `\FigPlan` outside definitions | error | Custom note macros with other names are unknown |
| Merge conflicts | default | Line-initial 7-char `<<<<<<<` / `=======` / `>>>>>>>` | error | Matches inside verbatim blocks too |
| Doubled words & punctuation slips | default | Adjacent identical words (case-insensitive), non-ellipsis `..`, `??` | warning | Legitimate repeats ("had had") need review |
| Commented-out acknowledgments | default | `acknowledg...` heading/env inside a `%` comment | warning | Missing acknowledgments section is not detected |
| Abstract macros (arXiv) | default | Lists `\macro` tokens in `\begin{abstract}...\end{abstract}` and prints text | warning / info | Plain-text math semantics still need reading |
| Float & label integrity | default | Duplicate `\label` (`error`); missing `\caption`/`\label` in figure/table, unreferenced figure/table `\label`, plot-like raster `.png`/`.jpg`, absolute `\includegraphics` width (`warning`) | error / warning | Custom float environments or macro-wrapped `\caption` may need review |
| Template spacing hacks | default | Negative `\vspace*{-...}`, `\baselinestretch` overrides, `\linespread{0.x}` | warning | Subtle margin/geometry edits in `.cls`/`.sty` files stay manual |
| Build log scan | `--log <main.log>` | Errors (`! `, `file:line:`), undefined refs/citations (`error`); warnings, `pdfTeX warning`, `Missing character:` (`warning`) | error / warning | Requires an up-to-date log from the same revision |
| Bibliography grounding | `--bib <file.bib>` (repeatable) | Cited key missing from `.bib` (`error`), duplicate `.bib` keys (`error`), unused `.bib` entries (`warning`), arXiv-only entries (`info`) | error / warning / info | Metadata accuracy and cited-claim alignment require semantic check |
| Blind anonymity & custom forbids | `--blind`, `--author NAME`, `--forbid PAT` | Author names, raw `github.com/`/`gitlab.com/`/`huggingface.co/` URLs, local paths (`/Users/`, `/home/`, `/tmp/`, `C:\`), active `\acks`/`\thanks`/grant lines, user-supplied regex patterns | error | Subtle writing style or indirect self-citation phrasing stays manual |
| PDF page count & fonts | `--pdf <main.pdf>` | Runs `pdfinfo` (physical pages, `info`) and `pdffonts` (Type 3 or unembedded font -> `error`) | error / info | Emits `info` skipped notice if `pdfinfo`/`pdffonts` are not on `PATH` (never false PASS); content-limit page split stays manual |

The scanner always follows `\input` and `\include` from the root `.tex` file and strips `%` comments before running code checks.

## Pattern rules and exclusions

- **Macro definitions skipped:** `\todo`, `\fixme`, `\figplaceholder`, and `\FigPlan` inside their own `\newcommand`, `\renewcommand`, `\providecommand`, or `\def` definitions are ignored so disabled macros (`\renewcommand{\todo}[1]{}`) or helper headers (`latex_figure_helpers.tex`) do not trigger false positives; any actual call in body prose still fails as `error`.
- **Build-log banners skipped:** `Package:`, `File:`, and `Document Class:` banner lines are excluded so package descriptions mentioning errors/warnings do not pollute findings.
- **Float cross-references:** `\ref`, `\cref`, `\Cref`, `\autoref`, `\pageref`, `\eqref`, `\nameref`, `\vref`, `\figref`, `\tabref` (including comma-separated multi-keys like `\cref{fig:a,fig:b}`) count as valid references to figure/table labels.
- **PDF checks without Poppler:** if `pdfinfo` or `pdffonts` is missing from `PATH`, `check_tex.py --pdf` explicitly logs an `info` skip message so the release table marks those items `open` rather than `checked`.

## Outside the bundled scanner

These require semantic inspection, rendered PDF viewing, external checks, or author confirmation (see [consistency audit](consistency-audit.md) and [release checklist](manual-checklist.md)):

- 7-surface numerical reconciliation across Abstract, Prose, Tables, Plots, Captions, Appendix, and Conclusion.
- Terminology/notation overload and model-vs-harness responsibility attribution.
- Verified DOI/Crossref metadata and cited-claim passage alignment.
- Visual typography (widows, orphans, clipped labels, caption standalone readability, cross-machine render).
- Venue CFP content-page limits (separating references/ethics/appendices), Ethics/CVD status, AE artifact URL reachability, and author attestations.

## Manual equivalents when Python is unavailable

```bash
grep -n -E '<<<<<<<|=======|>>>>>>>' *.tex
grep -n -E '\b(TODO|FIXME|XXX)\b|\\(todo|fixme|figplaceholder|FigPlan)\b' *.tex
grep -n -E '\?\?|(^|[^.])\.\.([^.]|$)' *.tex
grep -n -E '\\vspace\*?\{-|baselinestretch|linespread' *.tex
grep -n -E '^! |^[^ ]+\.[a-z]+:[0-9]+: |Warning:|pdfTeX warning|^Missing character:' main.log
pdfinfo main.pdf | grep '^Pages:'
pdffonts main.pdf
```
