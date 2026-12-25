# Protocol Reference, Worked Examples, and Durable Brief Template

Use this reference to calibrate density across both technical/research tasks and creative/interactive tasks, distinguish real threshold concepts from glossary fluff, and structure persistent domain briefs when a multi-session topic warrants saving.

## Contents

- [Quality bar for every section](#quality-bar-for-every-section)
- [Worked example 1 — Engineering / ML](#worked-example-1--engineering--ml)
- [Worked example 2 — 3D / Interactive Craft](#worked-example-2--3d--interactive-craft)
- [Durable domain brief template](#durable-domain-brief-template)

## Quality bar for every section

| Section | Pass bar | Fail sign |
| --- | --- | --- |
| **0. Local KB + problem split** | Checks existing repo guides/rejections first; splits genuinely different problem classes with an observable sign | Re-recommends already-rejected options, splits wording trivia, or skips split on a multi-way symptom |
| **1. Threshold concepts** | 4–6 decision-changing concepts, each tied to a concrete failure mode, verified anchor, trade-offs, and agent ask | 12+ textbook definitions with no mapping to the user's artifact or unverified links |
| **2. Cross-field analogies** | Maps relational structure *and* states where the analogy breaks | Decorative metaphors ("like an orchestra") with no failure boundary |
| **3. Top-practitioner lens** | Names rawest unfiltered artifact, separates settled vs. contested, gives an executable or controlled-observation check | Cites summaries, presents heuristics as law, or leaves "does it look good?" as the only check |
| **4. Blind spots** | 2–3 silent confounders or constraints missing from the prompt | Generic reminders ("don't forget edge cases") |
| **5. Handoff** | Actionable rewritten prompt separating reversible prototypes from irreversible decisions + one immediate first probe | Open-ended reading list that invites endless vocabulary loops |

---

## Worked example 1 — Engineering / ML

**User input:** *"I want a monitor that warns us when our search ranking gets worse after a model update, without spamming Slack with false alarms."*

### 0. Problem split

1. **Online change-point detection** (post-deploy silent degradation on live traffic) — *sign:* regressions appear after rollout or due to query drift, not just offline swaps.
2. **Offline interleaving / counterfactual evaluation** (pre-deploy ranking gate) — *sign:* you want to block bad models before traffic ever sees them.
3. **Alert fatigue / false-discovery control** (statistical threshold on noisy daily metrics) — *sign:* the metric already exists, but repeated peeking triggers false alarms.

**Selected frame:** #1 + #3 (**sequential online regression detection for ranking**) because the request asks for a live post-update monitor with false-alarm control. Redirect if you want a pre-deploy gate (#2).

### 1. Threshold concepts (ranked by decision leverage)

1. **Always-valid p-values / sequential testing** — Hypothesis tests whose false-positive rate stays bounded even under continuous dashboard peeking rather than a fixed sample size.
   - *Maps to:* "warns us after an update without spamming false alarms."
   - *Failure mode without it:* Running a fixed-horizon t-test hourly inflates a nominal 5% false-alarm rate above 30% (*peeking problem*).
   - *Anchor:* Johari et al., *Always Valid Inference* (Operations Research, 2022) — confirm URL in live runs.
   - *Levers & ask:* Trade detection speed against false-alarm rate; ask an agent to "implement a mixture sequential probability ratio test (mSPRT) or group-sequential boundary instead of a rolling z-test."
2. **Sample Ratio Mismatch (SRM)** — A chi-square check verifying traffic split ratios match the configured allocation before inspecting any quality metric.
   - *Maps to:* comparing old vs. new ranker behavior after rollout.
   - *Failure mode without it:* A logging bug or bot filter drops 2% of new-model traffic and fabricates a phantom regression.
   - *Anchor:* Fabijan et al., *Diagnosing Sample Ratio Mismatch in Online Controlled Experiments* (KDD, 2019).
   - *Levers & ask:* "Add a hard SRM chi-square gate (`p < 1e-4`) that halts quality alerts and flags instrumentation drift first."
3. **Position bias & click-model debiasing** — Users click top slots because of rank position, not pure relevance; raw CTR conflates relevance with layout.
   - *Maps to:* measuring whether "search ranking gets worse" from live clicks.
   - *Failure mode without it:* A UI snippet change shifts clicks down one slot and triggers a fake model-regression alert.
   - *Anchor:* Joachims et al., *Unbiased Learning-to-Rank with Biased Feedback* (WSDM, 2017).
   - *Levers & ask:* "Track inverse-propensity-weighted (IPW) NDCG or query-reformulation / abandonment rate alongside raw top-3 click share."
4. **CUSUM / EWMA control charts** — Cumulative-sum or exponentially weighted detectors that catch small, persistent shifts faster than single-window thresholds.
   - *Maps to:* catching a subtle 1–2% drop without reacting to single-hour traffic spikes.
   - *Failure mode without it:* Point-in-time z-score alerts either miss steady drift or fire on transient noise bursts.
   - *Anchor:* E. S. Page, *Continuous Inspection Schemes* (Biometrika, 1954).
   - *Levers & ask:* "Replay 30 days of historical logs to calibrate drift `k` and threshold `h` to at most one false alarm per quarter."

*Secondary terms:* `Team Draft interleaving`, `CUPED variance reduction`, `zero-result rate`, `guardrail vs. OEC metric`, `seasonality decomposition`.

### 2. Cross-field analogies

- **Statistical Process Control (manufacturing QA)** — *Carries over:* separating common-cause noise from special-cause shift via CUSUM/EWMA and calibrating Average Run Length (`ARL0`). *Where it breaks:* factory parts are roughly stationary and i.i.d.; search traffic has sharp diurnal/weekly seasonality and correlated user sessions. *Borrow back:* `ARL0`, `ARL1`, `control limits`.
- **Radar / Signal Detection Theory (electrical engineering)** — *Carries over:* choosing an explicit operating point on a precision-delay-false-alarm frontier rather than defaulting to `p < 0.05`. *Where it breaks:* search lacks an instantaneous ground-truth label; delayed clicks and query-mix shifts distort the noise floor. *Borrow back:* `constant false-alarm rate (CFAR)`, `operating point`, `detection delay`.

### 3. Top-practitioner lens

- **Rawest starting material:** Raw per-query impression + click + timestamp logs for 30+ days (including past regressions or synthetic injections), not pre-aggregated daily CTR charts.
- **Settled vs. contested:** *Settled:* fixed-horizon tests fail under continuous peeking; SRM runs before metric alerts. *Contested:* whether click surrogates beat LLM-judged offline query panels for long-tail relevance drift.
- **External oracle:** Inject synthetic rank swaps (e.g., swapping positions 1↔3 on 5% of queries) into historical logs and measure real detection delay (`ARL1`) alongside historical false-alarm rate (`ARL0`).

### 4. Unmentioned blind spots

1. **Query-mix shift vs. ranker regression**: Breaking news shifts query mix without any model bug; stratify head/torso/tail queries.
2. **Logging / pipeline latency**: Late-arriving click events look like a sudden CTR crash at the trailing edge of a live window.
3. **Unit of randomization**: Clicks inside one session are correlated; per-click variance understates noise and spikes false alarms.

### 5. Rewritten prompt + first probe

> **Rewritten prompt:**
> Inspect 30 days of raw search impression/click logs (grouped by user session, excluding incomplete trailing latency windows). Add an SRM health check and slice head vs. tail query mix. Prototype two reversible detector candidates—(a) session-clustered CUSUM on abandonment + top-3 IPW click share and (b) seasonality-adjusted EWMA—and benchmark both against 1%/3%/5% synthetic position 1↔3 swaps and clean historical days. Report measured `ARL0` and `ARL1`; leave the tolerable alert cadence and Slack routing policy for me to choose.
>
> **Immediate first probe:** Pull 14 days of raw session-level logs, plot hourly session volume and click-completeness lag, and check whether past deploys show SRM or trailing-window artifacts.

---

## Worked example 2 — 3D / Interactive Craft

**User input:** *"Our 3D workshop interior has high-resolution textures and dozens of props, yet screenshots still look like a sterile plastic movie set instead of a lived-in room."*

### 0. Local KB check + problem split

*(First check any existing project art direction / field guide / rejected lookdev studies.)* This felt symptom splits into three distinct causes:

1. **Material / lighting response failure** (everything looks plasticky) — *sign:* wood, metal, and ceramic share similar highlight widths even in close-up still frames.
2. **Spatial & compositional sterility** (props feel placed rather than used) — *sign:* materials look believable up close, but wide shots feel staged or toy-like.
3. **Scale & camera distortion** (room reads as a miniature diorama) — *sign:* furniture proportions or focal length compress depth until life-size objects look tiny.

**Selected frame:** #1 + #2 combined (**material specular differentiation + lived-in environmental storytelling**) because high-res textures are already present while the room still reads as "plastic movie set." Redirect if the miniature look dominates in wide shots (#3).

### 1. Threshold concepts (ranked by decision leverage)

1. **Roughness contrast & specular response** — Different real materials scatter light at sharply different highlight widths (bare metal, oiled wood, matte plaster, dusty glass), and wear alters roughness more visibly than color.
   - *Maps to:* "looks like a plastic movie set even with high-res textures."
   - *Failure mode without it:* Uniform mid-range roughness (`0.4–0.6`) across assets makes stone, painted wood, and fabric all read as coated plastic.
   - *Anchor:* Physically Based Rendering (Pharr, Jakob & Humphreys, *PBR Book*) / Disney Principled BRDF notes (Burley, SIGGRAPH 2012) — verify link in live runs.
   - *Levers & ask:* Adjust roughness-map dynamic range vs. adding more geometry; ask an agent to "inspect the roughness buffer in grayscale across wood, metal, and plaster in the same shot and widen material contrast before touching albedo."
2. **Behavioral residue** — Physical traces of ongoing human activity (open tools, clearance space where hands actually reach, half-finished tasks) rather than decorative clutter.
   - *Maps to:* "dozens of props, yet still feels sterile."
   - *Failure mode without it:* Evenly spaced, aligned props ("museum shelf placement") make a crowded room feel more artificial, not more lived-in.
   - *Anchor:* Sam Gosling, *Snoop* (environmental psychology) / GDC environment-art talks on lived-in spaces — verify exact talk URL in live runs.
   - *Levers & ask:* Cluster props around 2–3 specific tasks with working clearance vs. scattering props across every flat surface.
3. **Primary / secondary / tertiary detail hierarchy (and rest areas)** — Organizing visual density from silhouette (primary), functional parts (secondary), to fasteners/wear (tertiary), while preserving empty surfaces so detail can read.
   - *Maps to:* cluttered-yet-flat wide screenshots.
   - *Failure mode without it:* High-frequency texture noise everywhere removes eye rest and flattens depth hierarchy.
   - *Anchor:* Level-art composition guides (e.g., *Principles of Form and Design*, Wucius Wong; game-studio environment composition standards).
   - *Levers & ask:* "Keep 30–40% of wall/table area visually quiet and concentrate tertiary wear only at contact zones (handles, edges, floor scuffs)."
4. **Local exposure & contact shadows** — How bright windows balance against indoor bounce light, and how small ambient occlusion shadows anchor objects to the surfaces supporting them.
   - *Maps to:* props looking "pasted on" or flatly lit.
   - *Failure mode without it:* Missing contact shadows or flat ambient fill makes resting objects appear to float a few millimeters above tables.
   - *Anchor:* Real-time rendering & cinematography lighting fundamentals (e.g., *Real-Time Rendering*, Akenine-Möller et al.).
   - *Levers & ask:* "Compare contact-shadow grounding at table-surface eye level and check whether window blow-out vs. interior fill compresses mid-tones."

*Secondary terms:* `texel density`, `beveled edges (no razor 90-degree corners)`, `shearing layers`, `scale cues`, `ambient occlusion (SSAO/GTAO)`.

### 2. Cross-field analogies

- **Cinematography & set dressing (film production design)** — *Carries over:* dressing a room for a specific character's *last 10 minutes* (behavioral residue) and checking specular highlight separation under key light rather than uniform work lighting. *Where it breaks:* film cheats geometry for one fixed camera angle; interactive 3D must hold up when the player walks around, looks behind props, and opens drawers. *Borrow back:* `practical lights`, `dressing for action`, `edge light`.
- **Architecture & building archaeology** — *Carries over:* reading wear and modifications along real circulation paths, reach envelopes, and construction joints (*shearing layers*). *Where it breaks:* historical authenticity alone can create visual noise that hides interactive gameplay affordances. *Borrow back:* `circulation path`, `reach envelope`, `built-in joinery`.

### 3. Top-practitioner lens

- **Rawest starting material:** Unprocessed engine viewport captures (color + grayscale roughness + lighting-only buffer) from **three fixed cameras** (doorway entry, close-up workbench surface, low-angle contact check) side-by-side with 3–5 real photographs of working rooms under similar daylight—not stylized concept art.
- **Settled vs. contested:** *Settled:* uniform roughness and missing contact shadows immediately trigger the "plastic/floating" cue; razor-sharp 90° edges betray CG meshes. *Contested:* how much photographic clutter helps immersion before it hurts interactive object readability and frame budget.
- **Controlled observational check (external oracle):** Lock 3 fixed cameras and render **before vs. after** with identical lighting and FOV; inspect both static stills and a 10-second walk-through clip, checking (a) grayscale roughness separation, (b) contact grounding at close range, and (c) whether a fresh viewer can identify interactive objects without UI prompts.

### 4. Unmentioned blind spots

1. **Sharp CG edges**: Real wood and metal catch micro-highlights on slightly worn chamfers; mathematically sharp 90° box edges read as synthetic regardless of texture resolution.
2. **Real-world scale consistency**: A mug 1.3× too large next to a standard table height subconsciously flips the scene into "toy scale."
3. **Interactive affordance vs. realism**: Over-weathering or crowding interactive items makes players stop trying to touch anything.

### 5. Rewritten prompt + first probe

> **Rewritten prompt:**
> Capture our workshop scene from three locked cameras (entryway wide shot, workbench close-up, and surface-contact angle) in both lit color and grayscale roughness buffer. Check physical dimensions against real-world reference heights and flag uniform-roughness surfaces, razor-sharp edges, or missing contact shadows. Prototype reversible lookdev and set-dressing adjustments on **one workbench corner only**—widening roughness contrast across wood/metal/plaster, anchoring contact shadows, and regrouping props into one unfinished task with clear working space—and show locked-camera before/after comparisons. Leave overall aesthetic mood (clean vs. heavily weathered) and core lighting time-of-day decisions for me.
>
> **Immediate first probe:** Dump the grayscale roughness buffer and lighting-only view for the workbench close-up camera alongside one real reference photo to see whether the "plastic" look comes from flat roughness, missing contact shadows, or lighting ratio before re-authoring any assets.

---

## Durable domain brief template

Before persisting any brief, match the repository's real layout instead of assuming a default path:

| Check | Inspect first | Avoid |
| --- | --- | --- |
| **Destination & hierarchy** | `AGENTS.md`, `CLAUDE.md`, `README.md`, and sibling research/doc trees | Inventing a parallel top-level folder when a doc/research home exists |
| **Directory & file casing** | Exact on-disk spelling of parent dirs and sibling files (`Docs/` vs `docs/`, `PascalCase` vs `kebab-case` vs `snake_case`, `YYYY-MM-DD-` prefixes) | Creating `docs/` beside `Docs/` (breaks case-sensitive Linux/Git) or mixing casing styles |
| **Structure & metadata** | Frontmatter, heading depth, language, and link style of 1–2 recent sibling notes | Dropping an English template into a Korean guide (or vice versa) with mismatched frontmatter |
| **Index registration** | Whether sibling notes are linked in `README.md`, a topic index, or a lookup manifest | Leaving an orphan note unlinked when the directory maintains an index |
| **Write scope & ambiguity** | `.gitignore`, project edit restrictions, or multiple competing doc roots | Guessing between two competing homes—stay read-only and propose the path |

When no existing repository template applies, use this compact one-page layout (adapting language and headings to the project):

```markdown
# Domain Brief: <Topic>

- **Date:** YYYY-MM-DD
- **Local KB checked:** <Existing guides / previously rejected options, or "none">
- **Selected problem frame:** <Term + 1-line rationale; rejected candidate frames>
- **Rawest starting material:** <Exact artifact / log / capture / reference>
- **Verification check / oracle:** <Executable test or controlled observational check>

## Threshold Concepts

| Concept | Plain Meaning | Failure Mode Without It | Primary Anchor | Levers & Agent Ask |
| --- | --- | --- | --- | --- |

*Secondary index:* `term-1`, `term-2`, `term-3`

## Cross-Field Map

| Neighboring Field | Carries Over | Where Analogy Breaks | Borrowed Terms |
| --- | --- | --- | --- |

## Settled vs. Contested

- **Settled:** ...
- **Contested:** ...

## Blind Spots, Reversibility & First Probe

- **Blind spots:** ...
- **Reversible defaults vs. irreversible choices:** ...
- **Immediate first probe:** ...
```
