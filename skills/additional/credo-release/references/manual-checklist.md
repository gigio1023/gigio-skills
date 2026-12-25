# Artifact and Author Checklist

Adapted from Carlini's [Research Paper Release Checklist](https://nicholas.carlini.com/writing/2022/paper-release-checklist.html) (2022-01-30), extended with Ethics/CVD and Artifact Evaluation (AE) verification. Inspect items supported by available tools; reserve `confirmed by author` strictly for human-only decisions or evidence outside the workspace. Items handled automatically by `scripts/check_tex.py` are tracked in [coverage](coverage.md). Keep project-specific additions in an authorized project checklist.

## Every release

- Title is correct: compare the printed `\title{}` text against the submission portal or accepted title.
- Build log is clean (`--log` supplied to `check_tex.py`, or inspected directly for errors, warnings, undefined refs/citations, and missing characters).
- Seven-surface numerical consistency checked across Abstract, Main Prose, Tables, Plots, Captions, Appendix, and Conclusion (see [consistency audit](consistency-audit.md)).
- Visual layout inspected in the rendered PDF: no paragraph ends with a single orphan word on its own line; no single line is stranded at the top of a page under a caption; no overfull margin boxes.
- Every caption is understandable in near-isolation and late edits did not drift from the plotted figure or table values.
- The PDF renders cleanly on another machine or clean viewer: all fonts embedded, figures legible, and no Type 3 fonts (`--pdf` / `pdffonts`).

## Conference submission (blind / non-blind)

- Current CFP verified for blind versus non-blind rules, formatting constraints, and desk-reject triggers (no negative `\vspace` or `\baselinestretch` compression).
- If blind: author names, affiliations, grant numbers, repository URLs, local paths, active `\acks`/`\thanks`, and self-citation phrasing are scrubbed (`--blind --author ... --forbid ...` plus manual read).
- Page numbering, bibliography style, and required anonymous author field / submission ID match the exact venue CFP.
- Physical page count (`pdfinfo`) and content-limit page count (excluding References, Ethics, Checklist, and Appendices only where CFP explicitly allows) both confirmed within limits.

## Ethics and Coordinated Vulnerability Disclosure (CVD)

- Ethics statement aligns with venue policy (and Menlo Report principles for security/measurement studies: Respect for Persons, Beneficence, Justice, Respect for Law and Public Interest).
- Human-subjects / IRB review, dataset rights, and authorization to test live systems are accurately stated and confirmed by the author.
- For discovered vulnerabilities or attack studies: CVD timeline (vendor/maintainer notice date, patch/remediation status, embargo expiration) is accurate and does not leak unpatched exploit details prematurely.
- Dual-use or misuse mitigations match what is actually released.

## Artifact Evaluation (AE) badge readiness

- **Available:** persistent public URL or archival DOI (e.g., Zenodo/Software Heritage) is reachable without authentication, includes an explicit SPDX license file, and matches the paper's stated version/commit.
- **Functional:** README documents exact environment setup, pinned dependencies, quick smoke-test command, and expected outputs; no hardcoded personal paths or private credentials.
- **Reproducible:** scripts reproduce headline tables and figures with documented hardware requirements, expected wall-clock runtime, random seeds, and acceptable numerical tolerance; any non-releasable proprietary model/data dependency is explicitly scoped.

## Public release (camera-ready)

- All authors listed in agreed order; names, ORCIDs (if required), and affiliations verified by every author.
- Template switched to the accepted/camera-ready style option; author block does not break page-one layout.
- Copyright / license block or publication notice added exactly as the venue requires.
- Type 3 fonts absent and all fonts embedded (`check_tex.py --pdf main.pdf` or `pdffonts`).
- Acknowledgments, funding disclosures, and author-contribution statements uncommented and verified in the rendered PDF.
- arXiv-only citations upgraded to canonical published venue versions where published.

## arXiv upload

- Decide whether to strip LaTeX `%` comments and unused helper files before packaging the source tarball.
- Author names on the arXiv submission form match the paper (allowing authors' preferred ASCII variants).
- Venue copyright block removed or replaced with the venue-permitted preprint notice.
- Abstract pasted on the arXiv form contains no raw LaTeX macros (check the abstract output printed by `check_tex.py`).
- Final arXiv-compiled PDF inspected end-to-end against the local build.

## Added later

When project checklist maintenance is requested, record the date, missed defect, and preventive check in the project record rather than mutating an installed shared skill.
