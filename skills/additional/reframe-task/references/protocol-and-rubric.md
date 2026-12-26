# Protocol Reference, Worked Examples, and Durable Brief Template

Use this reference to calibrate depth across both primary-field-only tasks and tasks where a genuine lateral discipline unlocks a hidden dimension, and to structure persistent domain briefs cleanly.

## Contents

- [Quality bar for every section](#quality-bar-for-every-section)
- [Worked example 1 — Primary-field sub-branch depth (lateral fields omitted)](#worked-example-1--primary-field-sub-branch-depth-lateral-fields-omitted)
- [Worked example 2 — Primary field + genuine lateral discipline (3D / interactive craft)](#worked-example-2--primary-field--genuine-lateral-discipline-3d--interactive-craft)
- [Durable domain brief template](#durable-domain-brief-template)

## Quality bar for every section

| Section | Pass bar | Fail sign |
| --- | --- | --- |
| **0. Local KB + problem split** | Checks existing repo guides/rejections first (preserving on-disk casing); splits genuinely multi-way symptoms with observable signs | Re-recommends discarded options, assumes hardcoded `docs/`, or skips split on ambiguous input |
| **1. Primary field map** | Maps internal sub-branches/schools first, then unpacks load-bearing concepts, theories, failure modes, and verified anchors at proportional depth | Flat glossary dump with no branch map, unverified links, or artificially cramped/bloated fixed counts |
| **2. Lateral fields (optional)** | **Omitted when unnecessary**; when a genuine hidden dimension exists, mines real theories/terms deeply and marks where the transfer breaks | Mandatory forced metaphors ("like an orchestra") when primary-field depth already answers the task |
| **3. Top-practitioner lens** | Names rawest unfiltered artifact, separates settled vs. contested, gives an executable or controlled-observation check + concrete blind spots | Cites summaries, presents heuristics as law, or leaves "looks good" as the only check |
| **4. Handoff & persistence** | Matches flow (stops with probe on framing-only; carries forward when embedded in a larger ask); mirrors exact repo hierarchy/casing/index rules | Refuses to proceed when user asked to frame-and-run, or creates `docs/` beside `Docs/` |

---

## Worked example 1 — Primary-field sub-branch depth (lateral fields omitted)

**User input (casual mid-project ask):** *"I want to audit this open-source network daemon for real security bugs, not lint warnings. Before I start grepping, lay out the branches and concepts I should actually think through."*

### 0. Local KB check + problem split

*(First check existing repo threat models, security policies, or prior audit notes.)* This ask could aim at two distinct scopes:

1. **Vulnerability discovery & root-cause auditing** (finding exploitable flaws across trust boundaries) — *sign:* you want novel bugs and variant classes in the daemon itself.
2. **Hardening & compliance review** (checking flags, TLS ciphers, and dependency CVEs) — *sign:* you want baseline deployment hygiene rather than logic/memory bugs.

**Selected frame:** #1 (**trust-boundary vulnerability discovery**), since the user explicitly ruled out shallow lint/hygiene checks.

### 1. Primary field map — Vulnerability Research sub-branches

| Sub-branch inside Security / VR | Role here | Core focus |
| --- | --- | --- |
| **Attack-surface & trust-boundary modeling** | **Central (start here)** | Untrusted input entry points, privilege transitions, parser boundaries |
| **Dynamic fuzzing & coverage-guided mutation** | **Central** | Feeding malformed protocol/state sequences to crash or violate invariants |
| **Program analysis & taint tracking** | **Central** | Tracing untrusted bytes from network read to dangerous sinks (memory, exec, auth) |
| **Variant analysis & root-cause classes** | **Often overlooked** | Turning one historical CVE or parser bug into a repo-wide structural query |
| **Exploit primitives & weird machines** | **Later (after bug found)** | Proving reachability/impact beyond a DoS crash |
| **Supply-chain / SBOM / config compliance** | **Defer** | Out of scope for deep daemon logic bugs |

**Load-bearing concepts & theories (grouped by priority):**

1. **Trust boundary & attacker-controlled surface** — Every point where bytes cross from a lower-privilege external actor into privileged parsing or state mutation.
   - *Maps to:* deciding where to audit instead of randomly grepping the whole repo.
   - *Failure mode without it:* Spending days auditing internal helper functions that only receive trusted config while missing pre-auth packet parsers.
   - *Anchor:* Adam Shostack, *Threat Modeling: Designing for Security* (2014).
   - *Levers:* Enumerate unauthenticated network/IPC entry points first; rank by privilege level and parser complexity.
2. **Parser differentials & state-machine desynchronization** — Security checks and downstream handlers disagreeing on how the same input is parsed (framing, encoding, canonicalization, auth state transitions).
   - *Maps to:* real protocol/logic bugs that static linters never catch.
   - *Failure mode without it:* Checking individual functions in isolation misses multi-step protocol bugs (e.g., post-auth command accepted during handshake).
   - *Anchor:* LangSec (Bratus et al., *Language-Theoretic Security*) — verify link in live runs.
   - *Levers:* Map the protocol's state transitions explicitly and test out-of-order, duplicated, and half-closed frames.
3. **Structure-aware & stateful fuzzing** — Mutating inputs according to protocol grammar and session state with sanitizers enabled (ASan/UBSan/MSan), rather than random byte flips.
   - *Maps to:* finding deep bugs past checksum/header gates.
   - *Failure mode without it:* Naive fuzzers stall at the first length/magic-byte check and report "0 crashes" on buggy parsers.
   - *Anchor:* libFuzzer / AFL++ structure-aware fuzzing docs — verify link in live runs.
   - *Levers:* Build one thin harness directly around the frame decoder + state dispatcher with sanitizers on.
4. **Variant analysis (root-cause class hunting)** — Studying past CVEs and security commits in this daemon (and sibling daemons) to extract the recurring mistake pattern and search for unfixed twins.
   - *Maps to:* highest signal-to-effort way to find real bugs in mature codebases.
   - *Failure mode without it:* Starting blind misses the exact coding patterns and historical blind spots that already produced vulnerabilities here.
   - *Anchor:* Project Zero / Trail of Bits root-cause & variant-analysis writeups.
   - *Levers:* Pull the last 20 security-related commits/advisories, classify each root cause, and sweep all sibling handlers.

*Secondary terms:* `TOCTOU`, `integer truncation / sign extension`, `negative-space audit coverage`, `oracle / sanitizer invariant`, `delta debugging (PoC minimization)`.

### 2. Lateral fields

*Omitted — the primary security/VR sub-branches already cover the full technical problem space; importing an outside analogy here would add noise rather than insight.*

### 3. Top-practitioner lens & blind spots

- **Rawest starting material:** Pre-auth socket/IPC read loops, protocol parser source, and `git log` of past security fixes—not the architecture diagram in `README.md`.
- **Settled vs. contested:** *Settled:* sanitizers + structure-aware fuzzing beat unguided code reading on complex parsers; historical fix diffs are prime variant seeds. *Contested:* how much symbolic execution pays off relative to targeted fuzzing + manual state-machine review on stateful network daemons.
- **Verification check / oracle:** A minimal deterministic reproducer (packet script or fuzz corpus seed) triggering an invariant violation or sanitizer crash against the unmodified daemon binary.
- **Blind spots:** (1) Auth/session reset paths after error returns, (2) non-default compile flags or optional protocol extensions, (3) logging/metrics paths that touch untrusted bytes without bounds checks.

### 4. Handoff & immediate first probe

> **Sharpened brief:** Map all unauthenticated network/IPC entry points and the last 20 security-relevant commits in this daemon first. Rank parser and state-transition handlers by attack surface, then build one minimal sanitizer-instrumented harness around the highest-risk pre-auth parser while sweeping sibling handlers for historical bug variants. Leave disclosure/filing scope decisions to me.
>
> **Immediate first probe:** List every socket/IPC read call and pre-auth handler entry point alongside `git log --grep='fix\|vuln\|overflow\|auth\|crash' -n 30` to pick the single highest-leverage target module before reading any other code.

---

## Worked example 2 — Primary field + genuine lateral discipline (3D / interactive craft)

**User input:** *"Our 3D workshop interior has high-res textures and dozens of props, yet screenshots still look like a sterile plastic movie set instead of a lived-in room."*

### 0. Local KB check + problem split

*(First check existing art guides, concept docs, or previously rejected lookdev studies.)* This felt symptom splits into:

1. **Material / lighting response failure** — *sign:* wood, metal, and ceramic share uniform highlight widths even in close-up stills.
2. **Spatial & compositional sterility** — *sign:* materials hold up close, but wide shots feel staged or museum-like.
3. **Scale & camera distortion** — *sign:* furniture proportions or FOV make life-size objects read as miniatures.

**Selected frame:** #1 + #2 combined (**material specular differentiation + lived-in spatial storytelling**).

### 1. Primary field map — Real-Time 3D Environment Art sub-branches

| Sub-branch inside 3D Environment Art | Role here | Core focus |
| --- | --- | --- |
| **Lookdev & PBR material response** | **Central** | Roughness dynamic range, specular contrast, micro-bevels |
| **Lighting & exposure balance** | **Central** | Contact shadows (AO), key-to-fill ratio, local exposure |
| **Level composition & detail hierarchy** | **Central** | Primary/secondary/tertiary forms, visual rest areas |
| **Asset optimization / LOD / performance** | **Defer** | Keep frame budget visible, but diagnose realism first |

**Core concepts & failure modes:**

1. **Roughness contrast & specular response** — Real materials scatter light at sharply different highlight widths (oiled wood, bare metal, matte plaster), and wear changes roughness more visibly than color.
   - *Maps to:* "plastic movie set even with high-res textures."
   - *Failure mode without it:* Uniform mid-range roughness (`0.4–0.6`) makes every surface look like coated plastic.
   - *Anchor:* Pharr, Jakob & Humphreys, *PBR Book*; Burley (SIGGRAPH 2012, Disney Principled BRDF).
   - *Levers:* Inspect the grayscale roughness buffer across adjacent materials before editing albedo.
2. **Primary / secondary / tertiary hierarchy & rest areas** — Balancing silhouette (primary), functional parts (secondary), and contact wear (tertiary) while keeping 30–40% of surfaces visually quiet.
   - *Maps to:* cluttered-yet-flat wide shots.
   - *Failure mode without it:* High-frequency detail everywhere kills depth readability.
   - *Anchor:* Environment-art composition references (e.g., Wucius Wong, *Principles of Form and Design*).
   - *Levers:* Concentrate wear at contact zones (handles, edges, floor scuffs) and clear visual noise from background planes.
3. **Local exposure & contact shadows** — Balancing window daylight against indoor bounce and grounding resting objects with tight ambient occlusion.
   - *Maps to:* props looking "pasted on" or floating.
   - *Failure mode without it:* Flat fill light detaches props from tables by a few millimeters visually.
   - *Anchor:* Akenine-Möller et al., *Real-Time Rendering*.
   - *Levers:* Check table-surface contact grounding at close camera height before adding more light sources.

*Secondary terms:* `texel density`, `chamfered/beveled edges (avoiding razor 90° CG corners)`, `scale cues`, `SSAO/GTAO`.

### 2. Lateral fields (genuine hidden dimension: human habitation & visual perception)

Because a "lived-in room" is ultimately read by a human observer interpreting **traces of human activity and architectural age**—not just shaders—two adjacent disciplines unlock concepts pure 3D shader work misses:

- **Environmental psychology & cinematography set dressing**
  - *Why it connects:* Both study how humans infer recent human presence in seconds without explicit narration.
  - *Core concepts & theories:* **Behavioral residue** (Sam Gosling, *Snoop* — physical traces of ongoing tasks, working clearance where hands actually reach, half-finished actions rather than evenly spaced shelf clutter); **dressing for action** and **practical lighting** (film production design — lighting motivated by real fixtures and staging a room for the occupant's last 10 minutes).
  - *Where the transfer breaks:* Film cheats geometry and lights for a single fixed camera; an interactive 3D space must hold up from 360° player movement, close inspection, and interactive drawer/door states.
- **Architecture & building archaeology**
  - *Why it connects:* Real rooms accumulate modifications over time along circulation paths and structural joints.
  - *Core concepts & theories:* **Shearing layers** (Stewart Brand / Frank Duffy — structure, surfaces, fixtures, and loose objects age at different speeds), **reach envelopes & circulation paths**, **built-in joinery** (purpose-built storage fitting architectural recesses rather than freestanding boxes).
  - *Where the transfer breaks:* Pure historical realism can create visual clutter that hides gameplay affordances and confuses players about which objects are interactive.

### 3. Top-practitioner lens & blind spots

- **Rawest starting material:** Unprocessed viewport captures (lit color + grayscale roughness + lighting-only buffer) from **3 locked cameras** (doorway entry, workbench close-up, low contact angle) beside 3–5 real photographs of working rooms under similar daylight—not stylized concept art.
- **Settled vs. contested:** *Settled:* flat roughness, missing contact shadows, and razor-sharp 90° edges immediately read as CG plastic. *Contested:* how much photographic clutter aids immersion before hurting interactive readability and frame cost.
- **Controlled observational check (oracle):** Locked-camera before/after renders under identical lighting and FOV + a 10-second walk-through clip verifying (a) grayscale roughness separation, (b) contact grounding, and (c) unprompted identification of interactive objects without UI labels.
- **Blind spots:** (1) Razor-sharp 90° mesh edges, (2) inconsistent real-world object scale flipping the room into "miniature" perception, (3) over-cluttering interactive targets.

### 4. Handoff & immediate first probe

> **Sharpened brief:** Capture three locked cameras (entry, workbench close-up, contact angle) in lit color and grayscale roughness buffer, check physical dimensions against real reference heights, and prototype reversible lookdev + behavioral-residue changes on **one workbench corner only** before touching the rest of the room. Leave overall mood and time-of-day lighting direction to me.
>
> **Immediate first probe:** Dump the grayscale roughness buffer and lighting-only view for the workbench close-up camera alongside one real reference photo to isolate whether the plastic read comes from flat roughness, missing contact shadows, or lighting ratio before re-authoring any asset.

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
- **Selected frame:** <Term + 1-line rationale; rejected candidates>
- **Rawest starting material:** <Exact artifact / log / capture / reference>
- **Verification check / oracle:** <Executable test or controlled observational check>

## Primary Field Branches & Core Concepts

| Sub-branch | Core Concept / Theory | Plain Meaning | Failure Mode Without It | Anchor & Levers |
| --- | --- | --- | --- | --- |

*Secondary index:* `term-1`, `term-2`, `term-3`

## Lateral Fields (include only when genuinely illuminating)

| Connected Field | Why It Connects | Transferred Concepts / Theories | Where Transfer Breaks |
| --- | --- | --- | --- |

## Settled vs. Contested

- **Settled:** ...
- **Contested:** ...

## Blind Spots, Reversibility & First Probe

- **Blind spots:** ...
- **Reversible defaults vs. hard-to-reverse choices:** ...
- **Immediate first probe:** ...
```
