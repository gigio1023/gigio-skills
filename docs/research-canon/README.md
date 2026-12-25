# Research Canon: Visualization, Writing & Team Reporting

A permanent, source-verified knowledge base underpinning `gigio-figures`, `clear-writing`, `results-report`, and `write-notion`. Use these files to name the exact concept behind a failure, study verified studio and AI-lab design languages, and plan disciplined skill upgrades without guessing from scratch.

## Contents

| File | Scope | Volume |
| --- | --- | --- |
| [ai-labs-visual-references.md](ai-labs-visual-references.md) | 20 live HTTP-200 verified visual teardowns across **Anthropic** (`anthropic.com`, `transformer-circuits.pub`), **OpenAI** (`openai.com/index`, Vega-Lite v6 `DotcomChart` config), and **Google / DeepMind** (`distill.pub`, `pair.withgoogle.com`, `deepmind.google`) | 20 references, exact CSS/token/layout anatomy, 7 cross-lab principles, 4 research-vs-engineering contrasts |
| [frontend-and-editorial-viz-references.md](frontend-and-editorial-viz-references.md) | 20 verified teardowns across **Stripe, Linear, Vercel Geist, Notion, Cloudflare, Figma**, interactive explainer masters (**Ciechanowski, Sam Rose, Bret Victor, Nicky Case, Josh Comeau, Rauno Freiberg, Observable**), and data-journalism studios (**FT, Economist, NYT Upshot, Pudding, OWID, Datawrapper**) | 20 references + 8 studio principles AI agents routinely miss |
| [pixel-verified-visual-teardown.md](pixel-verified-visual-teardown.md) | Direct pixel inspection of 12 rendered public pages/graphics across **Anthropic, DeepMind, Stripe, Vercel, Linear, Datawrapper, Distill, Ciechanowski, and Financial Times** (excluding gated anti-bot pages honestly) | 12 pixel audits, 7 cross-lab invariants, 3 absent anti-patterns |
| [practitioner-playbook.md](practitioner-playbook.md) | Unified 10-second symptom-to-concept triage table, copy-paste AI steering briefs for visualization/long-form/team readouts, and automated verification commands | End-to-end daily practitioner manual |
| [visualization-theory-canon.md](visualization-theory-canon.md) | Formal grammars, graphical perception, quantitative integrity & uncertainty display, narrative/interactive/architecture views, color/typography/grid engineering, and practitioner critique checklists | 6 diagnostic layers, 50+ named concepts, symptom-to-theory index |
| [writing-and-longform-canon.md](writing-and-longform-canon.md) | Rhetoric & pragmatics, document architecture (Diátaxis, Minto, Horn, Alley), long-form prose craft (Flower & Hayes, Williams, Hayakawa, Pinker, Zinsser, Sword), Korean technical prose craft, and empirical AI-slop literature | 5 domains, 35 named concepts, symptom-to-concept matrix |
| [team-reporting-and-eng-comm-canon.md](team-reporting-and-eng-comm-canon.md) | Elite org practices (**Amazon, Google, Stripe, Anthropic/OpenAI/DeepMind, Linear/Basecamp/GitLab, Rust/K8s/ADR**), decision-theoretic & measurement concepts, async channel-to-artifact matrix, review modes, and pre-mortem/red-team/decision-rights protocols | 21 industry practices, 11 decision/measurement concepts, 7-gate checklist |
| [research-ops-and-skill-architecture.md](research-ops-and-skill-architecture.md) | SWE-vs-research epistemology (Cynefin, Strong Inference, Two-Speed Research Engineering), cognitive/portfolio control (Little's Law, Verification Debt, Kill Criteria, 4-Tier State), and agent harness/context engineering (CoALA, Skill Shadowing, L1 budgets, 6-layer placement) | 3 foundational canons + 6-layer placement decision matrix |
| [ai-and-security-research-craft.md](ai-and-security-research-craft.md) | Primary-source AI research craft (Hamming, Schulman, Nanda, Steinhardt, Karpathy, Wei, Olah, Peyton Jones, Lipton), security & AI-security craft (Paxson, Savage, Anderson, Carlini, Tramèr, Arp, Project Zero, Kettle, Dullien, Trail of Bits), 2024–2026 public research-skill & AI-scientist ecosystem teardown, and Top-20 primary reading roadmap | End-to-end AI + security research craft & ecosystem signal-vs-slop canon |
| [llm-training-eval-and-paper-craft.md](llm-training-eval-and-paper-craft.md) | 2024–2026 LLM/VLM training & post-training engineering (SFT/LoRA/OPD/VLM, GRPO/Dr. GRPO/DAPO/GSPO/CISPO/RLVR, train–inference mismatch, distributed stability & exact resume), evaluation statistical rigor (`degenerate_se`, `pass^k`, Manski bounds, Refuting Verifier), and the unified 3+1 academic paper pipeline | 5-pillar training, eval rigor, and paper craft canon |

## Baseline Audit: Current Skills vs. Full Canon

Auditing `skills/minimal/{gigio-figures,clear-writing,results-report}` and `skills/additional/write-notion` against the canon above surfaces **four resolved cross-skill contradictions** and **five prioritized improvement waves**.

### Cross-skill contradictions resolved in this branch

| Contradiction found | Resolution applied |
| --- | --- |
| Chart title/caption placement conflicted across `gigio-figures` (editorial inside image), `results-report/references/sources.md` (no title inside image), `clear-writing/references/report-design-concepts.md` (above/below only), and `write-notion/examples/checklist-audit.md` | Unified around `gigio-figures` mode rules: `editorial` carries title, reading key, and conditions inside the image with zero prose duplication; `paper` uses a numbered caption on the page with data-only canvas. |
| `write-notion` banned `**Label**:` bold bullet openers while `clear-writing/references/document-patterns.md` recommended bold for lead-in labels | Unified: reserve bold for at most one decisive phrase/metric per section on shared pages and avoid starting every bullet with `**Label**:`. |
| `docs/writing-skills.md` still listed `gigio-figures` as installed separately | Updated to reflect bundled `skills/minimal/gigio-figures/` v3 and linked this research canon. |
| Standalone `Evidence` / `Limitations` placement differed between working reports (`results-report`) and shared pages (`write-notion`) | Explicitly separated by reader role: full working reports keep dedicated Evidence/Limits sections; shared pages fold claim-changing conditions beside the claim and collapse secondary tables into 1-level toggles. |

### 5-Wave Upgrade Completion & Formative Blind Behavioral Check

All five waves are implemented, verified on macOS and Linux (`check_skills.py`, `validate_skill.py` across `claude-code`, `claude-api`, and `codex`, unit/contract tests across `gigio-figures`, `clear-writing`, and `results-report`, and 390 px headless Chromium explorer renders), and checked with a **formative blind A/B evaluation** using an independent frontier model as blind judge on randomized anonymized drafts (`Draft X`/`Y` and `P`/`Q`):

| Wave | Status | Delivered Artifacts |
| --- | --- | --- |
| **Wave 1** | **Done** | [pixel-verified-visual-teardown.md](pixel-verified-visual-teardown.md) (12 pixel-inspected captures), 5 runnable golden bespoke starters (`skills/minimal/gigio-figures/scripts/starters.py` with exact proportional geometry and unit reconciliation), and 390 px 3-view interactive HTML template (`assets/explorer-starter.html` with trace-derived timeline spans). |
| **Wave 2** | **Done** | `tokens.json` v3.1.0 with CVD- and APCA-verified `dark` mode (`#141413`, pairwise OKLab CVD distance `>= 10.85` across normal/protan/deutan/tritan), `colormath.apca_contrast`, `render.py` multi-state/width finding persistence + head error trap + alpha-composited & SVG-rect background contrast + `tabular-nums`, `viz_theme.paper_grid` + vector PDF export + `delta_bars` + threshold-partitioned `quantile_dotplot`, and dark-mode heatmap contrast fixes. |
| **Wave 3** | **Done** | `skills/minimal/clear-writing/references/long-form-craft.md` (linked directly from `clear-writing/SKILL.md`, with Diátaxis diagnostic + composite-doc exemption, Hayakawa source-preserving ladder, Williams topic strings, Gibson Korean `관형절 중첩` unpacking + accurate `은/는` vs `이/가` guidance, Toulmin warrant, unresolved-cause example, `SciSlop` macro-redundancy, and 6-point long-form cold-reader rubric). |
| **Wave 4** | **Done** | Conditional 3-mode team review header (`FYI / Feedback / Sign-off`), denominator funnel, worked mathematically reconciled `Working Report → Shared Team Page` example (`skills/minimal/results-report/references/report/working-to-shared-example.md`), and scoped cross-artifact linter `check_report_figures.py` + unit tests. |
| **Wave 5** | **Done** | Formative blind A/B check across 3 synthetic tasks (no-skill baseline vs. upgraded skills) + dual independent red-team architecture/code review + pruning of overcorrections + [practitioner-playbook.md](practitioner-playbook.md). |

#### Formative Blind A/B Check (Independent Frontier Judge, Randomized Order)

*Evaluation scope & limits:* Formative development check across 3 synthetic tasks (not a held-out generalization benchmark). Both arms used identical synthetic briefs and generator models; outputs were anonymized (`X`/`Y` in Round 1, flipped `P`/`Q` in Round 2) and scored 1–5 across four task-specific criteria (max 20) by a separate frontier model with zero visibility into skill files.

| Task | Baseline (No Skill) | Upgraded Skills | Formative Outcome & Follow-Up Pruning |
| --- | :---: | :---: | --- |
| **1. Team Notion Evaluation Figure** (`gigio-figures` v3.1) | 12 / 20 | **18 / 20** | **+6 pts.** Eliminated 2×2 dashboard clutter, red hatching, mixed `%`/count axes, and off-scale hidden timeouts. Follow-up added glyph-uniqueness & chronological run-order rules (`idioms.md`) and fixed marker-only colors, Unicode minus, quantile threshold partitioning, and multi-state render persistence. |
| **2. Korean Long-Form Technical Essay** (`clear-writing` + `long-form-craft.md`) | 14 / 20 | **18 / 20** | **+4 pts.** Eliminated translationese, formulaic listicle transitions, and unsupported additions; improved concrete-first causal arc and earned ending. |
| **3. Korean Shared Team Notion Readout** (`results-report` + `write-notion`) | 17 / 20 (R1) · 11 / 20 (R2) | 12 / 20 (R1) → **18 / 20 (R2)** | **R1 surfaced real overcorrections (−5 pts) → pruned → R2 +7 pts preference (5, 5, 4, 4).** Pruned bold taxonomy tags (`(**측정됨**)`), backticked plain numbers, opaque `60%`/`Type 2` labels, 7-column table squeeze, and author homework in open questions. Note: baseline score also varied between rounds (17 vs 11), so R2 shows a clean Round-2 preference after pruning rather than a controlled single-edit ablation. |
