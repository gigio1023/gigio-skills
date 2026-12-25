# Venue Architecture, Editorial Questions, and Critique

Use this reference when shaping a paper's structural slots for its venue archetype, stress-testing the argument before drafting, or triaging a rejected manuscript.

## Contents

- [1. Multi-venue paper archetypes](#1-multi-venue-paper-archetypes)
- [2. Security and SaTML architectural slots](#2-security-and-satml-architectural-slots)
- [3. Seven editorial architecture questions](#3-seven-editorial-architecture-questions)
- [4. Pre-submission critique and 5-reviewer adversarial lens](#4-pre-submission-critique-and-5-reviewer-adversarial-lens)
- [5. Post-rejection triage](#5-post-rejection-triage)

## 1. Multi-venue paper archetypes

Choose the archetype that matches what the evidence actually proves, not the venue label you wish to claim.

| Archetype | Core burden of proof | Required structural slots | Common structural trap |
| --- | --- | --- | --- |
| **ML/AI Method or System** | Isolates why the mechanism beats strong, fairly tuned baselines under a matched compute/data/query budget | Problem & bottleneck -> Mechanism (`Need -> Mechanism -> Property`) -> Controlled ablations -> Cost/overhead -> Failure regimes | Attributing gains to a named component when multiple settings changed at once |
| **Security Attack / Break** | Demonstrates a realistic violation of a stated security goal without implausible attacker assumptions | Target & threat model -> Exploit mechanism -> Scope, success rate & transferability -> Countermeasure sketch -> Ethics / CVD | Attacking a toy misconfiguration or omitting disclosure/harm boundaries |
| **Security / Safety Defense** | Holds against an adaptive attacker who knows the defense while preserving benign utility and practical overhead | **Mandatory 6-element Threat Model** (with Kerckhoffs) -> Defense design -> **Adaptive attack evaluation** -> Benign utility & overhead -> Bypass/failure analysis | Evaluating only static attacks, hiding false-positive costs, or relying on obscurity |
| **Benchmark / Resource** | Fills a concrete measurement gap with verified labels, low contamination, and reproducible baselines | Measurement gap -> Collection & filtering pipeline -> Validation / inter-rater agreement -> Baseline spread -> Licensing & maintenance | Releasing a large corpus without showing where existing benchmarks fail or validating labels |
| **Empirical / Measurement / Re-examination** | Tests a consequential claim or folk belief and rules out rival explanations | Claim under test -> Measurement design & validity controls -> Main findings -> Rival explanations & sensitivity -> Conditions where prior belief holds | Reporting correlations as causes or extrapolating beyond sampled conditions |
| **Systematization of Knowledge (SoK)** | Organizes a fragmented area along crisp axes that resolve misconceptions or expose concrete gaps | Inclusion scope -> Unifying taxonomy/axes -> Concept-centric comparison matrix -> Resolved contradictions -> Open problems | Chronological paper-by-paper summaries with no falsifiable organizing principle |
| **Theory** | Proves a stated guarantee or lower bound under explicit assumptions and clarifies tightness | Formal model & assumptions -> Main theorems -> Proof ideas / tightness -> Boundary where assumptions break (optional empirical check) | Hiding strong assumptions inside informal prose or adding decorative math disconnected from claims |

## 2. Security and SaTML architectural slots

Security, privacy, and adversarial-ML venues (IEEE S&P, USENIX Security, ACM CCS, NDSS, IEEE SaTML) treat four slots as non-negotiable structural gates rather than optional appendices:

1. **Threat Model (6 mandatory elements, placed before design):**
   - *Asset & security goal:* exact property protected (confidentiality, integrity, availability, policy compliance, privacy bound).
   - *Adversary goal:* concrete outcome that counts as attacker success.
   - *Adversary capabilities & access:* query budget, black-box/gray-box/white-box access, training-time vs inference-time control, API outputs observed.
   - *Adversary knowledge (Kerckhoffs's principle):* assume the adversary knows the defense algorithm, architecture, and public parameters; only explicit cryptographic keys or protected secrets remain hidden.
   - *Trust boundaries & Trusted Computing Base (TCB):* which components are trusted, which inputs are untrusted, and where enforcement sits.
   - *Explicit out-of-scope / non-goals:* attacks intentionally excluded and why they do not collapse the realistic deployment scenario.
2. **Adaptive Attack & Evaluation Validity:**
   - Every defense must face an adaptive adversary tailored directly to its mechanism (e.g., gradient/EoT/BPDA or defense-aware optimization, prompt-level bypasses aware of the filter), not only canned static benchmarks.
   - Explicitly document threats to internal validity (confounders, leakage, tuning asymmetry), construct validity (proxy vs real security goal, judge agreement), and external validity (model/domain scope).
3. **Ethics, Menlo Report & Coordinated Vulnerability Disclosure (CVD):**
   - Ground ethical review in the Menlo Report principles: *Respect for Persons*, *Beneficence*, *Justice*, and *Respect for Law and Public Interest*.
   - State authorization or IRB status where human subjects or live systems are involved, harm-minimization steps, and the exact CVD timeline (vendor notice date, patch status, embargo status) for discovered vulnerabilities.
4. **Artifact Availability & Artifact Evaluation (AE):**
   - Specify early what will be released (code, scripts, seeds, trained checkpoints, benchmark subset), under what license, what hardware/time reproduction requires, and what is withheld for safety/legal reasons with a clear justification.

## 3. Seven editorial architecture questions

Answer all seven before moving from outline to section drafting. Any weak answer is an architectural defect to fix now, not a prose task to defer.

1. **Research tension:** What specific prior assumption, bottleneck, or failure creates tension, and why does resolving it matter to the reader?
2. **Contribution delta (method name stripped):** If you delete your system or method name everywhere, what concrete mechanism, finding, or guarantee remains beyond the closest prior work?
3. **Claim-evidence match:** Does every claim in Title, Abstract, Introduction, and Conclusion map 1-to-1 to a completed artifact at the exact strength stated (causal, generality, improvement, theoretical, qualitative)?
4. **Meaningful comparison:** Across all baselines, what is held fixed versus varied, and are compute, tuning, data, and query budgets matched or transparently accounted for?
5. **Conditions beside conclusions:** Do scope limits, threat-model bounds, denominators, and failure regimes stay immediately beside headline conclusions instead of being exiled to an appendix?
6. **Demonstrated vs planned vs released scope:** Are completed experiments, planned follow-up runs, and publicly releasable artifacts kept strictly distinct so no plan reads like a result?
7. **Bounded lesson:** What concrete design rule, diagnostic finding, or falsifiable insight can a practitioner or researcher act on without overgeneralizing beyond the measured setting?

## 4. Pre-submission critique and 5-reviewer adversarial lens

### Fresh-context strongest rejection argument (Carlini)

Before submitting, run a critique with a reader who sees **only the draft files** (never the chat history, author intent notes, or agent summary): use a fresh subagent if available, or perform a strict file-only reread.

- Require the reader to commit to **one strongest rejection argument** a skeptical reviewer could use to sink the paper.
- **No numerical scores** (scores invite averaging and hide the decisive flaw).
- Break that rejection argument into atomic points and mark each: **answered by current text**, **partly answered**, or **unresolved**.
- When an advocate and skeptic disagree, surface the exact **crux** the Introduction and main experiment must win instead of splitting the difference.

### Five-reviewer adversarial lens

Inspect the outline or full draft from all five distinct reviewer postures so no blind spot survives to peer review:

1. **Time-Starved Skimmer:** Reads only Title, Abstract, Figure 1, bold captions, and section headers in 5 minutes. Can they state the problem, mechanism, headline result, and main caveat without reading body paragraphs?
2. **Threat-Model / Assumption Pedant:** Checks all 6 threat-model elements, Kerckhoffs compliance, adaptive attacks, statistical units, and threats to validity. Where could an attacker or hidden assumption trivialize the result?
3. **Baseline / SOTA Chaser:** Scrutinizes comparator selection, hyperparameter/compute parity, and missing obvious controls. Is the baseline strong and mechanistically relevant, or a strawman?
4. **Territorial Specialist:** Checks concept-centric Related Work against the closest 3–5 prior papers. Did we mischaracterize an earlier method, rename an existing idea, or omit a direct competitor?
5. **Constructive Champion:** Looks for the sharpest 3-sentence summary they can quote in PC discussion to defend acceptance. If a sympathetic reviewer cannot summarize why the core claim survives objections, the narrative is not ready.

## 5. Post-rejection triage

When a paper is rejected, diagnose the dominant failure mode **before** touching prose or picking the next venue. Do not treat a structural or empirical failure as a copy-editing task.

| Failure mode | Diagnostic signal in reviews | Required action before resubmission |
| --- | --- | --- |
| **Weak premise / wrong problem** | Independent reviewers question why the setting matters, call the threat model unrealistic, or see no consequential delta even if all numbers held | Pause drafting and return to `research-framing` to re-anchor the problem, threat model, or venue fit—or stop the track |
| **Missing comparison / control** | Reviewers accept the premise but ask for a stronger baseline, adaptive attack, matched-budget ablation, or missing dataset slice | Design and run the smallest discriminating experiment that closes the gap; update the Claim-Evidence Map before rewriting |
| **Rival explanation** | Reviewers propose a plausible confounder (extra compute, prompt formatting, judge bias, data leakage, selection effect) that also explains the numbers | Run a targeted diagnostic ablation to separate the mechanisms, or narrow the causal claim across Title, Abstract, and Conclusion |
| **Communication / structure failure** | Reviewers misread a result the paper actually proved, missed an existing control buried in an appendix, or could not isolate the core delta | Rebuild the Claim-Evidence Map, Introduction, and Figure 1 around the missed crux; use `paper-writing` to redraft the affected sections |
