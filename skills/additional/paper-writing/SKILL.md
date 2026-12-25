---
name: paper-writing
description: "Draft or revise academic paper sections in LaTeX or Markdown from a Claim-Evidence Map, calibrate prose claims to tables and baselines, and place citations and figures. Invoke by name for 'draft this paper section', 'calibrate claims against tables', '논문 섹션 써줘' or '표 기준으로 주장 수위 맞춰줘'. NOT for planning the paper argument or rebuttal (credo-paper-plan), general prose line editing (clear-writing), generating data plots (gigio-figures) or pre-submission release audits (credo-release)."
disable-model-invocation: true
---

# Paper Writing

Draft and revise academic paper sections from an established **Claim-Evidence Map** (produced by `credo-paper-plan` or supplied by the author). Own section-level LaTeX/Markdown construction, table-bound claim calibration, and citation/figure placement. Delegate standalone sentence-level clarity passes to `clear-writing`, data figures to `gigio-figures` (`mode="paper"`), and submission/release verification to `credo-release`.

## Core boundary and prerequisites

1. **Start from evidence, never invented results.** Read the Claim-Evidence Map, result tables, figure records, threat model, and `.bib` keys before writing prose.
2. **Preserve missing facts as explicit markers.** Whenever a hyperparameter, denominator, proof step, citation key, or ablation value is missing from the source files, insert `` `[TODO: ...]` `` instead of guessing or fabricating.
3. **Never hide adverse data or shift numbers.** Keep raw numbers, denominators, repeats ($K$), confidence bounds, and losses against baselines identical across tables and prose.
4. **Respect venue structure and limits.** Match the venue's archetype, template macros, and citation style (`\citep`/`\citet` vs `\cite`).

## Workflow

### 1. Lock the section contract

Read [section contracts](references/sections.md) for the exact moves of the target section:

- **Abstract:** problem, concrete mechanism, headline result with conditions/baseline, and bounded significance (plain text, no custom macros).
- **Introduction:** credit prior work before stating the gap, describe the blamed component before blaming it, ground early in a concrete example or teaser figure, state explicit contrast against the closest prior work, and state each contribution claim once (no run-in `\paragraph{}` inside Abstract or Introduction).
- **Related Work:** organize along concept-centric axes, never paper-by-paper summaries.
- **Threat Model:** specify all 6 elements (asset/goal, adversary goal, capabilities/access, Kerckhoffs knowledge, trust boundaries & TCB, explicit non-goals).
- **Method / Design:** structure each component as `Need -> Mechanism -> Property` and mark missing details with `` `[TODO: ...]` ``.
- **Experiments / Evaluation:** open every result block with the claim rather than `"Table 1 shows..."`, pair every design choice with a 1-to-1 controlled ablation, and report adaptive attacks (for defenses) plus failure regimes.
- **Limitations, Ethics / CVD & Conclusion:** keep failure bounds, disclosure/harm boundaries, and the bounded takeaway concrete rather than past-tense abstract repetition.

### 2. Calibrate every claim against its artifact

Read [claim calibration](references/claim-calibration.md) before finalizing prose:

- Match verbs to the evidence ladder (`prove under A` > `demonstrate` / `show` > `ablation delta` > `observe` / `is associated with` > `hypothesize`).
- Tag tightening edits with `DO_NOT_REMOVE` (prespecified endpoints, adverse/null findings, scope bounds), `KEEP` (interpretation-changing qualifiers), `REPHRASE` (empty apologies/throat-clearing), `MOVE` (protocol details to Setup/Appendix), and `NEEDS_EVIDENCE` (pause unsupported inflation).

### 3. Place citations and figures cleanly

- Cite only keys verified in the supplied `.bib` or bibliography list; mark unverified references with `` `[TODO: verify citation for ...]` ``.
- Place floats near their first mention with standalone captions (question, key takeaway, conditions/denominators).
- Generate final plots with `gigio-figures` (`mode="paper"`, `width="paper-col"` / `"paper-full"` / `"paper-1col"`, `pdf=True`). During early drafting before final plots exist, you may use the lightweight placeholders in [LaTeX figure helpers](assets/latex_figure_helpers.tex) (`\figplaceholder` / `\FigPlan`), synced to `gigio-figures` v3.1 tokens; remove every placeholder before submission (`credo-release` flags leftovers as errors).

### 4. Tighten cadence and run the draft linter

Apply [academic prose craft](references/academic-prose.md) for pivot sentences, clean syntax, and restrained transitions, then run the bundled Python 3.10+ standard-library linter from this skill directory:

```bash
# Prefer uv; fall back to system python3 when uv is unavailable
uv run --no-project python scripts/check_paper_draft.py path/to/section.tex
uv run --no-project python scripts/check_paper_draft.py path/to/draft.md
```

Resolve every `ERROR` (workflow leaks, suitcase overclaims, `although ... but`, boilerplate clichés, run-in `\paragraph{}` in Abstract/Intro), review `WARNING` advisories in context (participial tails, connector density, table-as-subject openings, colon/dash density, defense/judge research-theater signals), and verify `NOTE` items (open markers and strong claim triggers) against the Claim-Evidence Map. For deeper Korean/English line-by-line editing without shifting technical bounds, hand off to `clear-writing`.
