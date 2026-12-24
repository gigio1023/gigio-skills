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

## Baseline Audit: Current Skills vs. Full Canon

Auditing `skills/minimal/{gigio-figures,clear-writing,results-report}` and `skills/additional/write-notion` against the canon above surfaces **four resolved cross-skill contradictions** and **five prioritized improvement waves**.

### Cross-skill contradictions resolved in this branch

| Contradiction found | Resolution applied |
| --- | --- |
| Chart title/caption placement conflicted across `gigio-figures` (editorial inside image), `results-report/references/sources.md` (no title inside image), `clear-writing/references/report-design-concepts.md` (above/below only), and `write-notion/examples/checklist-audit.md` | Unified around `gigio-figures` mode rules: `editorial` carries title, reading key, and conditions inside the image with zero prose duplication; `paper` uses a numbered caption on the page with data-only canvas. |
| `write-notion` banned `**Label**:` bold bullet openers while `clear-writing/references/document-patterns.md` recommended bold for lead-in labels | Unified: reserve bold for at most one decisive phrase/metric per section on shared pages and avoid starting every bullet with `**Label**:`. |
| `docs/writing-skills.md` still listed `gigio-figures` as installed separately | Updated to reflect bundled `skills/minimal/gigio-figures/` v3 and linked this research canon. |
| Standalone `Evidence` / `Limitations` placement differed between working reports (`results-report`) and shared pages (`write-notion`) | Explicitly separated by reader role: full working reports keep dedicated Evidence/Limits sections; shared pages fold claim-changing conditions beside the claim and collapse secondary tables into 1-level toggles. |

### 5-Wave Upgrade Completion & Blind Behavioral Evaluation

All five waves are implemented, tested on macOS and Linux (`23/23` unit tests + `check_skills.py` + `18/18` `validate_skill.py` checks across `claude-code`, `claude-api`, and `codex`), and verified through a blind A/B evaluation graded by an independent model (`Gemini Carbon High`) on randomized anonymized drafts:

| Wave | Status | Delivered Artifacts |
| --- | --- | --- |
| **Wave 1** | **Done** | [pixel-verified-visual-teardown.md](pixel-verified-visual-teardown.md) (12 pixel-inspected lab captures), 5 runnable golden bespoke starters (`skills/minimal/gigio-figures/scripts/starters.py`), and 390 px 3-view interactive HTML template (`assets/explorer-starter.html`). |
| **Wave 2** | **Done** | `tokens.json` v3.1.0 with CVD- and APCA-verified `dark` mode (`#141413`, pairwise OKLab CVD distance `>= 10.85` across normal/protan/deutan/tritan), `colormath.apca_contrast`, `render.py` `tabular-nums` check, `viz_theme.paper_grid` + vector PDF export + `delta_bars` + `quantile_dotplot`, and regression fixes for marker-only plots and Unicode minus. |
| **Wave 3** | **Done** | `skills/minimal/clear-writing/references/long-form-craft.md` (Diátaxis 4-quadrant split gate, Hayakawa ladder, Williams topic strings, Gibson Korean `관형절 중첩` unpacking + `은/는` vs `이/가`, Toulmin warrant, Oh et al. `SciSlop` macro-redundancy, 3 Korean/English worked studies, and 6-point long-form cold-reader rubric). |
| **Wave 4** | **Done** | Plain-language team review/rollback header contract, denominator funnel, flip count, Amazon weasel-word ban, worked `Working Report → Shared Team Page` example (`skills/minimal/results-report/references/report/working-to-shared-example.md`), and cross-artifact linter `check_report_figures.py` + unit tests. |
| **Wave 5** | **Done** | Independent blind behavioral A/B across 3 representative tasks (no-skill baseline vs. upgraded skills) + pruning of Round-1 team-reporting overcorrections + [practitioner-playbook.md](practitioner-playbook.md). |

#### Blind A/B Behavioral Evaluation Results (`Gemini Carbon High`, anonymized randomized order)

| Task | Baseline (No Skill) | Upgraded Skills | Outcome & Skill Pruning Applied |
| --- | :---: | :---: | --- |
| **1. Team Notion Evaluation Figure** (`gigio-figures` v3.1) | 12 / 20 | **18 / 20** | **+6 pts win.** Eliminated 2×2 dashboard clutter, red hatching, mixed `%`/count axes, and off-scale hidden timeouts. Added glyph-uniqueness & chronological run-order rules in `idioms.md` plus marker-color / Unicode-minus fixes in `audit_figure.py` & `viz_theme.py`. |
| **2. Korean Long-Form Technical Essay** (`clear-writing` + `long-form-craft.md`) | 14 / 20 | **18 / 20** | **+4 pts win.** Eliminated translationese (`동시 독자들`), formulaic listicle transitions, and unverified formula slips; improved concrete-first causal arc and earned ending. |
| **3. Korean Shared Team Notion Readout** (`results-report` + `write-notion`) | **17 / 20** (Round 1) | 12 / 20 (Round 1) → **Pruned v2 verified** | **Round 1 caught real overcorrections (−5 pts):** bold parenthetical taxonomy tags (`(**측정됨**)`), plain numbers wrapped in code backticks, cramped 7-column table, opaque `60%`/`Type 2` labels, and delegating raw-log reconciliation to the Lead. Pruned all 5 defects out of `structure.md` & `page-blueprints.md`, added `backtick_number_spam` + `rubric_badge_spam` checks to `check_report_figures.py`, and confirmed `0` `bold_overuse` and `0` report-figure findings on the regenerated Round-2 draft. |
