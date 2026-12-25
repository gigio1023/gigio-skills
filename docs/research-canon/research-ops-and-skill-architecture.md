# Research Operations, Epistemology & Agent Harness Canon

A permanent conceptual reference explaining why web/backend software-engineering workflows misfire on AI/ML and security research, why parallel AI agents create cognitive fragmentation, and how to partition instructions, skills, state files, and deterministic harnesses across global and project scopes.

---

## 1. SWE vs. Research Epistemology

Most open-source agent skill packs encode a **Complicated-domain delivery loop** (fixed spec, clean modular code, deterministic binary CI oracle, merged PR). AI/ML and security research operate primarily in a **Complex or Adversarial discovery loop** (unknown mechanism, disposable probes, noisy or delayed oracles, falsified hypotheses).

| Concept | Primary Sources | Operational Meaning |
| --- | --- | --- |
| **Cynefin Framework** | Kurtz & Snowden (2003); Snowden & Boone (2007) | Separates Clear/Complicated (`Sense-Analyze-Respond`) from Complex (`Probe-Sense-Respond`). Imposing upfront analysis specs on Complex research produces plan theater. |
| **Wicked Problems** | Rittel & Webber (1973) | Problem formulation emerges through intervention, with no intrinsic stopping rule and better/worse judgments rather than true/false specs. |
| **Discovery vs. Delivery** | Cagan (2018); Torres (2021) | Discovery optimizes risk and uncertainty reduction; Delivery optimizes reliable shipped output. Mixing the two stalls exploration or ships fragile systems. |
| **Strong Inference & Falsification** | Platt (1964); Popper (1959); Lakatos (1970) | Maintain competing hypotheses and run the cheapest discriminating experiment that eliminates at least one. Track whether a research programme's protective belt is *progressive* (new corroborated predictions) or *degenerating* (ad hoc patches). |
| **EDA vs. CDA & HARKing** | Tukey (1977, 1980); Kerr (1998); Nosek et al. (2018) | Exploratory Data Analysis freely inspects raw outputs to form hypotheses; Confirmatory Analysis locks protocol and metrics before inspecting outcomes. Never confuse exploratory probes with confirmatory proof. |
| **Test Oracle Problem & Criteria Drift** | Weyuker (1982); Barr et al. (2015); Shankar et al. (2024) | Many ML and security properties lack a deterministic pass/fail oracle, and human reviewers revise grading criteria after inspecting real outputs (*Criteria Drift*). |
| **Four-Validity Framework** | Shadish, Cook & Campbell (2002) | Separate Statistical Conclusion, Internal (causality/confounders/leakage), Construct (metric matches concept), and External (generalization) validity. |
| **Value of Information (VOI)** | Howard (1966) | A run is worth executing only when expected improvement in a downstream decision exceeds compute plus human verification time. |
| **Hidden Technical Debt (CACE) & Research Debt** | Sculley et al. (2015); Olah & Carter (2017) | Statistical entanglement (*Change Anything Changes Everything*) and accumulated explanatory/provenance friction (*Research Debt*) outweigh code-style debt in research. |
| **Two-Speed Research Engineering** | Beck (Spikes); Fowler (Sacrificial Arch); Metz (*The Wrong Abstraction*); Karpathy (2019) | **Speed 1 (Exploratory Probe):** flat, copy-on-write, disposable scripts maximizing time-to-signal without premature DRY abstractions or implementation-mirroring unit tests. **Speed 2 (Hardening):** strict SWE contracts on surviving components and on the **measurement, evaluation, and sandbox harness** ("protect the harness, not the prototype"). |
| **Security & AI-Safety Additions** | Shostack (2014); Carlini et al. (2019); Dullien (2020); Zeller & Hildebrandt (2002); Bean et al. (NeurIPS 2025) | Adaptive worst-case adversaries, attack surface and weird-machine modeling, structured **negative-space audit coverage** (preventing duplicate dead-end audits), PoC minimization (delta debugging) + RCA + variant analysis, and benchmark contamination checks. |

---

## 2. Cognitive Load, Portfolio Control & 4-Tier Research State

AI coding and research agents drive the marginal cost of generation toward zero while leaving **human verification, sensemaking, and theory building** fixed (**Theory of Constraints**, Goldratt 1984). By **Little's Law** ($W = L / \lambda$), multiplying concurrent AI tracks ($L$) against a fixed or switch-degraded human review rate ($\lambda$) makes every track's cycle time explode.

| Concept | Primary Sources | Failure Mode & Mitigation |
| --- | --- | --- |
| **Working Memory (~4 chunks) & Attention Residue** | Cowan (2001); Leroy (2009); Leroy & Glomb (2018) | Exceeding 3-4 active tracks drops mental state; switching without a 1-minute *ready-to-resume plan* leaves residue contaminating the next track. |
| **Interruption Recovery & Zeigarnik Effect** | Mark et al. (2005, 2008); Masicampo & Baumeister (2011) | Returning to deep work averages ~23 min; unclosed loops intrude until captured in a concrete next-step plan. Separate **Maker blocks** from **Agent dispatch/review windows** (Graham 2009). |
| **Cognitive Load & Extended Mind** | Sweller (1988, 2019); Clark & Chalmers (1998); Pirolli & Card (1999) | Unstructured append-only chat logs ("Transcript Swamp") fail Extended Mind endorsement and retrieval criteria, bloating *extraneous load* at the expense of *germane load*. |
| **Verification Debt & Theory Building** | Naur (1985); Bainbridge (1983); Parasuraman & Manzey (2010); Lee et al. (CHI 2025) | Unverified AI outputs accumulate faster than human comprehension (*Verification Debt* / *Comprehension Debt*), triggering *Automation Bias* and the *Confidence Paradox*. |
| **Explore/Exploit & Pre-Committed Kill Criteria** | March (1991); Klein (2007); Reinertsen (2009); Duke (2022) | Cap active human-supervised tracks at **2 Exploit + 1 Explore**, log overflow ideas in a parking lot, and require pre-committed `(signal, budget/date)` kill triggers plus a 20-minute weekly portfolio triage. |

### Four-Tier Research State Architecture

1. **Tier 0 — Ephemeral Exhaust:** Raw chat transcripts, agent traces, throwaway probe scripts. Disposable by default; never the record of truth.
2. **Tier 1 — Living State Card (`STATE.md`, <=1 screen per active track):** Materialized view overwritten in place with 6 fields: mode (`Speed-1` / `Speed-2`), core hypothesis, verified current belief (tagging unverified agent outputs `[UNVERIFIED]`), cheapest next discriminating test (highest VOI), kill/pivot criteria, ready-to-resume pointer, and a concise 1-line decision log.
3. **Tier 2 — Evergreen Canon:** Concept-indexed, human-verified cross-project knowledge (Matuschak; Luhmann; Marwick Research Compendium).
4. **Tier 3 — Cold Archive:** Frozen project snapshot + 3-line epitaph (verdict, stop reason, final artifact link), removed from the active working tree.

---

## 3. Agent Harness, Context Engineering & 6-Layer Skill Placement

Mapped onto **CoALA** memory types (Sumers et al. 2024: Working, Episodic, Semantic, Procedural) and empirical context laws:

- **Context Rot & Positional Decay:** Chroma Research (2025) and Liu et al. (2024, *Lost in the Middle*) show recall degrades well inside large windows; **IFScale** (Jaroslawicz et al. 2025) and **ManyIFEval** (Harada et al. 2024) show instruction compliance drops as simultaneous rules grow past ~100-200 constraints.
- **Drew Breunig's 4 Failure Modes (2025):** *Context Poisoning*, *Distraction*, *Confusion*, and *Clash* (contradictory rules stacked across global and project files).
- **Skill Shadowing & L1 Listing Caps:** Databricks Research (2026, arXiv:2605.24050) shows up to -21% performance drop as skill libraries grow due to semantic routing interference (*Skill Shadowing*); Alibaba *SkillRouter* (2026) documents a 31-44 pp L1 metadata blindspot in overlapping registries; **SkillsBench** (Li et al. 2026) shows focused 2-3 module skills outperform bloated bundles and self-generated skills. Claude Code caps L1 skill listings at ~1-2% of context (~15-16k chars) and Codex at ~2%; exceeding the cap silently drops or truncates descriptions.
- **`AGENTS.md` Paradox:** Generic repo summaries inflate cost >20% without accuracy gain (ETH Zurich, Feb 2026), while compact pointers to non-obvious invariants and commands outperform passive skill recall (Vercel, Jan 2026; OpenAI "map, not encyclopedia").
- **Guides & Sensors (Fowler / Böckeler 2025-2026):** Move zero-tolerance invariants out of prose into deterministic scripts, linters, and `PreToolUse`/`Stop` hooks.

### Six-Layer Placement Decision Matrix

| Layer | CoALA Memory | Put Here | Guardrail |
| --- | --- | --- | --- |
| **1. Global `CLAUDE.md` / `AGENTS.md`** | Universal Semantic | Cross-repo invariants (hardware caps, privacy boundaries, language/time defaults) | <=50 lines; zero repo specifics, zero formatting style rules |
| **2. Global Auto-Trigger Core Skills** | Core Procedural | High-frequency, non-overlapping cross-project methods (research, eval, writing, figures, debugging) | Keep global auto pool <=15-22 skills (~6-9k chars) so adding a project never overflows the ~15k L1 cap |
| **3. Global Manual-Only Skills** | On-Demand Procedural | Admin tools, rare specialist formats, harness-specific CLIs, billed infrastructure | Set **both** `disable-model-invocation: true` in `SKILL.md` **and** `policy.allow_implicit_invocation: false` in `agents/openai.yaml` (0 L1 chars) |
| **4. Project-Local Skills & `AGENTS.md` Map** | Scoped Semantic/Procedural | Domain workflows (vuln campaigns, benchmark paper rules, web UI frameworks) and compact command maps | Commit inside repo `.agents/skills/`; avoid shadowing via global copies |
| **5. Living Project State Files** | Semantic + Episodic | `STATE.md`, `GOAL-ALIGNMENT.md`, `results.tsv`, `LEDGER/`, decision logs | Read JIT; never embed mutable state in `SKILL.md` |
| **6. Deterministic Harness** | External Computational Sensors/Guides | Gate scripts, linters, schema/leakage validators, `PreToolUse`/`Stop` hooks | Enforce non-negotiable invariants deterministically instead of repeating prose |
