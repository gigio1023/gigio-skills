# Move-by-Move Section Contracts

Use this guide when drafting or restructuring individual sections of a research paper in LaTeX or Markdown. Every claim drafted here must map back to a row in the paper's Claim-Evidence Map.

## Contents

- [Abstract](#abstract)
- [Introduction](#introduction)
- [Related Work](#related-work)
- [Threat Model](#threat-model)
- [Method and System Design](#method-and-system-design)
- [Experiments and Evaluation](#experiments-and-evaluation)
- [Limitations, Ethics, and CVD](#limitations-ethics-and-cvd)
- [Conclusion](#conclusion)
- [Citation and Figure Placement](#citation-and-figure-placement)

## Abstract

Write 4–6 compact sentences in plain text (no custom LaTeX macros, footnotes, or undefined acronyms so the text pastes cleanly into conference portals and arXiv):

1. **Problem & stakes:** name the concrete setting and why the current failure matters.
2. **Bottleneck:** pinpoint why existing approaches fall short under realistic constraints.
3. **Mechanism / contribution:** state what this work builds or measures (clear even if the method name is deleted).
4. **Headline result with conditions:** report the decisive quantitative or analytical outcome beside its baseline, denominator or dataset scope, and key caveat.
5. **Bounded significance:** state what the finding enables or rules out without extrapolating beyond tested conditions.

## Introduction

Build the Introduction so a cold reader reaches the contributions contract without rereading:

- **Credit prior work before stating the gap:** show what existing systems already achieve accurately before explaining where they fail. Avoid strawmanning earlier work.
- **Describe the blamed component before blaming it:** explain how the baseline mechanism operates in 1–2 sentences so the reader immediately sees *why* the bottleneck occurs.
- **Concrete example or teaser early:** put a running example or Figure 1 on page 1 illustrating the failure mode and the proposed fix in concrete terms.
- **Explicit contrast vs closest prior work:** name the 1–3 closest precedents and state the exact operational difference (assumption, mechanism, or threat model), not a vague claim of novelty.
- **State each claim once:** summarize contributions in one compact numbered list (3–4 items) forward-linked to Sections, Tables, and Figures. Do not repeat the same contribution verbatim across three introductory paragraphs.
- **Keep paragraph flow clean:** avoid run-in `\paragraph{}` headings inside Abstract and Introduction; use cohesive paragraphs plus one optional contributions block.

## Related Work

Organize Related Work strictly along **concept-centric axes** (e.g., enforcement point, attacker access model, training signal, evaluation methodology):

- Group works by shared design principle or limiting assumption, never by chronological paper-by-paper summaries (`Smith et al. did X. Jones et al. did Y.`).
- End each thematic group with 1–2 sentences contrasting that cluster against this paper's exact scope or mechanism.
- Place Related Work where it helps the reader most: after Method/Evaluation when the contrast requires understanding your mechanism, or early when positioning against a dense adjacent literature (e.g., SoK or security break papers).

## Threat Model

Mandatory for security, privacy, safety, and adversarial ML papers—and placed *before* the defense or attack mechanism:

1. **Asset & security goal:** state the exact property protected or targeted (e.g., data confidentiality, tool-call integrity, policy adherence, privacy budget).
2. **Adversary goal:** define concrete attacker success criteria so evaluation metrics match the threat model.
3. **Adversary capabilities & access:** specify black-box, gray-box, or white-box access; query/compute budgets; inference-time vs training-time control; and observable outputs (tokens, logits, timings).
4. **Adversary knowledge (Kerckhoffs's principle):** assume the adversary knows the complete defense algorithm, prompts/architecture, and public hyperparameters; only explicit cryptographic keys or protected secrets stay hidden.
5. **Trust boundaries & Trusted Computing Base (TCB):** enumerate which components are trusted (runtime, verifier, key store), which inputs are untrusted, and where checks execute.
6. **Explicit out-of-scope / non-goals:** state excluded attacks (e.g., side channels, compromised host OS, model-weight exfiltration) and why the remaining model is still operationally meaningful.

## Method and System Design

Draft every mechanism component using the **`Need -> Mechanism -> Property`** contract:

1. **Need:** tie the component directly to a failure mode established in the Introduction or Threat Model.
2. **Mechanism:** give the exact operation, data flow, equation, or algorithm step so an expert can reimplement it. Define every symbol on first use (and add a notation table when using 6+ symbols).
3. **Property:** state what invariant, complexity bound, or failure reduction this component delivers—and what trade-off (latency, memory, false positives) it introduces.
4. **Missing details:** never fabricate hyperparameters, thresholds, prompt wording, or proof steps. Insert explicit `[TODO: confirm hyperparameter / threshold / proof step]` markers for the author to fill.

## Experiments and Evaluation

Structure evaluation around testable questions rather than a tour of tables:

- **Claim-first prose:** start every subsection or paragraph with the empirical takeaway, referencing the supporting table or figure parenthetically—never write `"Table 1 shows..."` or `"Figure 2 reports..."` as the grammatical subject.
  - *Weak:* `Table 2 shows the accuracy and latency of all methods on Benchmark X.`
  - *Strong:* `Gated routing cuts p95 latency by 38% while matching baseline accuracy within 0.4 points on Benchmark X (n=1,200; Table~\ref{tab:main}).`
- **Setup transparency:** state datasets, splits, exact baseline versions, tuning/compute/query budgets, repeat count ($K$), and metric definitions up front. If using an automated/LLM judge, report human-agreement validation (sample size, inter-rater agreement, disagreement direction).
- **1-to-1 ablations:** every mechanism component introduced in Method must have a matching ablation under matched compute and tuning budgets.
- **Adaptive attacks & failure analysis:** for any defense, evaluate an adaptive adversary explicitly tailored to the defense's mechanism alongside benign utility and overhead. For every paper, include a concrete failure or error analysis showing where the method loses or saturates.

## Limitations, Ethics, and CVD

Write a concrete, non-defensive boundary section:

- **Limitations:** list specific conditions where the method degrades, assumptions that remain untested, and resource/scale ceilings. Avoid generic disclaimers ("more work is needed").
- **Ethics & dual-use:** note human-subject/IRB approval or authorization where relevant, dataset licensing/privacy checks, and steps taken to avoid exposing live systems to harm.
- **Coordinated Vulnerability Disclosure (CVD):** for security discoveries, report the disclosure date, vendor or maintainer notification status, remediation state, and any responsible-release constraints.

## Conclusion

Answer **"so what?"** in 1–2 tight paragraphs:

- State the bounded lesson or design principle established by the evidence—never recycle the Abstract in past tense.
- Keep key scope bounds attached to the final takeaway and close with 1–2 concrete open questions that follow directly from the measured limits.

## Citation and Figure Placement

- **Citations:** cite only verified keys from the project's `.bib` file. Check that each cited work actually makes the claim attributed to it. Mark missing or unverified citations as `[TODO: verify citation for ...]`.
- **Figure & table placement:** introduce every float in prose near its placement using `\ref` / `\cref` (or Markdown links) and write captions that stand alone (what is compared, key takeaway, sample size/repeats, and critical condition).
- **Plotting handoff:** pass data figures to `gigio-figures` (`mode="paper"`, `width="paper-col"` for 3.25 in two-column, `width="paper-full"` for 6.875 in full width, or `width="paper-1col"` for 5.5 in single-column, with `pdf=True`). During early LaTeX drafting before plots are finalized, use `\figplaceholder` or `\FigPlan` from `assets/latex_figure_helpers.tex` and strip all placeholders before submission.
