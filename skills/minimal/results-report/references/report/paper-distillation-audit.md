# Research Paper Distillation, Claim-Evidence & Reviewer Audit

Use this reference when turning measured results into an academic paper draft, workshop submission, technical whitepaper, or peer-review rebuttal (Peyton Jones, Kent Beck, Swales CARS, Lipton & Steinhardt, Carlini).

## 1. Story Architecture (Write Early as a Debugging Tool)

- **One Ping (Peyton Jones):** Isolate the single central idea a reader should remember a year later. If the draft carries two unrelated ideas, split or cut the weaker one. Draft the Title, Abstract, Page-1 Teaser Figure, Intro, Threat Model, and empty Table shells *mid-project* so missing ablations surface early.
- **Kent Beck's 4-Sentence Abstract:** (1) State the problem; (2) State why it matters; (3) Your startling result/insight (with a concrete number); (4) Implication of that result.
- **Swales CARS Introduction:** *Move 1* Establish territory (what the field currently assumes) -> *Move 2* Establish niche (concrete contradiction, flaw, or bottleneck) -> *Move 3* Occupy niche (numbered **Contributions Contract** with forward links to Sections/Tables/Figures). Put Related Work *after* the reader understands your mechanism.
- **Maximal Version (Carlini):** Before submitting, preemptively run the 2-3 obvious follow-up controls or ablations a skeptical reviewer will immediately ask for.

## 2. Claim-Evidence Matrix & Anti-Pathology Scrub

Map every claim in Title, Abstract, Intro, and Conclusion 1-to-1 against its backing artifact:

| Draft Claim | Exact Evidence (Table/Fig/Theorem) | Threat-Model / Scope Condition | Match Verdict |
| --- | --- | --- | --- |
| ... | ... | ... | Exact / Narrow / Cut |

Scrub all four Lipton & Steinhardt (2019) pathologies:
1. Separate verified causal explanation from speculation explicitly.
2. Attribute empirical gains via controlled ablations under matched tuning/compute budgets.
3. Strip decorative **Mathiness** disconnected from actual mechanisms.
4. Replace **Suitcase Words** ("understands", "reasoning", "safe", "provably secure") with the exact measured operation and scope.

## 3. Pre-Submission 5-Reviewer-Archetype Red-Team & Rebuttal Rules

Audit the draft explicitly from all five skeptical personas before submission (and pair with `research-framing/scripts/check_research_state.py --draft`):
1. **Time-Starved Skimmer:** Can a reader grasp problem, method, and headline result from Abstract + Fig. 1 + bold captions alone?
2. **Threat-Model / Assumption Pedant:** Are all 6 threat-model elements, Kerckhoffs assumptions, adaptive attacks, and Threats to Validity airtight?
3. **Baseline / SOTA Chaser:** Are baselines tuned fairly and justified mechanistically rather than by popularity?
4. **Territorial Specialist:** Does concept-centric Related Work clearly contrast our axes against the closest 3-5 works?
5. **Constructive Champion:** Is there a clean summary of why the core claim survives every objection?

**Rebuttal Discipline:** Write for a **dual audience** (Reviewers + Area Chair). Lead with a brief consensus summary, quote fatal objections verbatim, answer decision-flipping points first with new targeted ablations/numbers rather than promises, and commit exact manuscript edits.
