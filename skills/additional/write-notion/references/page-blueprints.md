# Notion Page Blueprints

Use these blueprints when drafting or restructuring one of the six recurring page types. Adapt section names to sibling pages in the same database, and delete any section that would hold nothing specific to this page. Keep each page focused on one topic and one reader task.

## Contents

- [Shared team page vs. personal study page](#shared-team-page-vs-personal-study-page)
- [1. Meeting notes](#1-meeting-notes)
- [2. Research or survey](#2-research-or-survey)
- [3. Design or RFC](#3-design-or-rfc)
- [4. Progress report](#4-progress-report)
- [5. Evaluation results](#5-evaluation-results)
- [6. Comparative analysis](#6-comparative-analysis)

## Shared team page vs. personal study page

Reader intent sets block density, not a single universal prose-or-bullet rule.

| Dimension | Shared team page (default) | Personal study or reference page |
| --- | --- | --- |
| Primary goal | Fast alignment, decision, or handoff for busy teammates | Deep retention and later lookup for the owner |
| Visible top level | Concise bullets (≤2 levels), headline chart or table, 1–2 sentence causal bridges only | Short summary bullets and key formulas or rules |
| Long explanations | Cut or link to the full source; keep only decision-relevant points | Allowed inside 1-level toggles below each summary bullet |
| Secondary evidence | 1-level toggles or links beside the claim; no standalone Evidence/Limitations dump | 1-level toggles for worked examples, proofs, or source excerpts |

### Compact review and decision header (shared pages)

Match the optional one-line header above the opening `<callout>` to the actual review mode in **plain stakeholder words** (use maturity `30/60/90` and `Type 1/Type 2` reversibility internally to choose the framing, never leaking opaque jargon or inventing rollout deadlines on an FYI readout):

- **FYI:** `**FYI:** <finding and consequence; no action needed>`
- **Feedback:** `**Feedback requested:** <proposal and unresolved trade-off>`
- **Sign-off (only when proposing an operational action or formal decision):** `**Review:** Sign-off requested (<owner> · <deadline>) · **Rollback:** <reversibility and concrete guardrail, if operational> · **Default:** Wait for explicit approval (unless pre-authorized)`

On shared team pages:
- Keep the opening `<callout>` to 2–4 crisp lines (never a single 200-character sentence), naming the headline finding or proposal, causal mechanism, key delta, and any decision-changing gap or discrepancy upfront.
- Avoid `- **Label:**` bold openers on every bullet, bold parenthetical taxonomy tags like `(**측정됨**)`, and code backticks around plain numbers or counts (`3건`, `$4.80`). Reserve bold for at most 2–3 focal phrases or metrics per section (excluding the one-line header).
- When comparing 2–3 systems across 4+ metrics, put **metrics as rows** (`<= 5` columns) so Notion's reading column stays clean without horizontal squeezing.
- State exact seeds, commit hashes, and filenames once inside a collapsed `<toggle>` rather than repeating them across three sections.

## 1. Meeting notes

When `meeting-notes` is installed, run transcript repair, sensitive-content filtering, and draft approval there first, then publish with this Notion layout.

- **Placement:** Row in the team's meeting-notes database with Date, Type, and Attendees in database properties (never repeated in the page title).
- **First screen:** One `<callout>` listing the agreed decisions and their impact in 2–4 concise bullets, immediately followed by the action-items table (`Owner | Task | Due`).
- **Visible sections:**
  - `## Decisions` (only if too detailed for the opening callout; keep tentative proposals clearly labelled as proposals, not decisions).
  - `## Action items` (simple table or concise checklist; name unassigned owners explicitly; move existing person mentions rather than inventing new pings).
  - `## Open questions` (one line per unresolved item stating what still needs a decision).
- **Collapse in 1-level toggles:** `<toggle heading="h3">Discussion context` for brief background that explains why a decision went one way, grouped by topic rather than speaker order.
- **Cut:** Hollow opening summaries ("meeting to share updates and gather opinions"), attendance lists already in properties, raw transcript quotes, and transcript-repair notes ("names verified against Slack").

## 2. Research or survey

When `literature-research` or `internal-source-research` is installed, synthesize claims and contradictions there first.

- **Placement:** Row in the team's docs or research database with Topic, Status, and Date properties.
- **First screen:** One `<callout>` stating the main answer or recommendation, followed by a synthesis table comparing the surveyed systems, papers, or records on 3–5 shared criteria.
- **Visible sections:**
  - `## Key findings` (3–6 short bullets grouped by reader question, each linking directly to its primary source beside the claim).
  - `## Gaps and implications` (what the evidence does not settle and what action follows for the team).
  - `## Open questions` (what follow-up check would change the takeaway).
- **Collapse in 1-level toggles:** `<toggle heading="h3">Source-by-source notes` and `<toggle heading="h3">Search scope and reading list`.
- **Cut:** Chronological "first I searched X, then I checked Y" search logs, unlinked local file paths, and summaries of sources that do not affect any finding.

## 3. Design or RFC

When `design-doc` is installed, let it own the architectural decisions, interfaces, and verification contracts; use this blueprint for Notion structure.

- **Placement:** Row in the team's design or docs database with Status (`Proposed`, `Accepted`, `Superseded`), Owner, and Area properties.
- **First screen:** One `<callout>` naming the problem, chosen approach, current status, and time or scope constraint (appetite), followed immediately by one figure of a recorded run, or of one record before and after.
- **Visible sections:**
  - `## Goals and non-goals` (short parallel bullets; non-goals state plausible features explicitly excluded, not negated truisms like "should not crash").
  - `## Proposed design` (short bullets per component plus brief 1–2 sentence causal notes on key invariants and failure handling; link to live code or specs instead of pasting full schemas or long code listings).
  - `## Alternatives considered` (simple comparison table showing each serious option's trade-offs and why the chosen design wins under the stated goals).
  - `## Risks and open questions` (cross-cutting concerns such as security, latency, or rollback, plus unresolved questions that block sign-off).
- **Collapse in 1-level toggles:** `<toggle heading="h3">API sketch and data shapes` and `<toggle heading="h3">Migration and rollout steps`.
- **Cut:** Copy-pasted full interface files or SQL schemas that rot quickly, long prose walls walking through obvious boilerplate, and speculative future-phase wishlists.

## 4. Progress report

When `work-status` is installed, verify live status against the goal there first.

- **Placement:** Row in the team's status or updates database with Period, Project, and Status properties (no date prefix in the title if the Period or Date property records it).
- **First screen:** One `<callout>` giving overall status (`On track`, `At risk`, `Blocked`), the single biggest change since the last update, and any decision needed from readers, followed by a compact milestone or metric table (`Workstream | Status | Current vs. target | Next milestone`).
- **Visible sections:**
  - `## Blockers and decisions needed` (each item names the blocker, owner, impact, and concrete ask or deadline).
  - `## Key changes since last update` (3–5 outcome bullets describing user-visible or measurable progress rather than activity logs).
  - `## Next period plan` (concrete deliverables and target dates).
- **Collapse in 1-level toggles:** `<toggle heading="h3">Completed tasks and PR log` and `<toggle heading="h3">Detailed metric breakdown`.
- **Cut:** Raw commit/PR number lists in the visible body, activity padding ("worked on X"), and defensive disclaimers that hide whether the schedule is slipping.

## 5. Evaluation results

When `results-report` is installed, let it own denominators, traps, intervals, and claim strength words; when `gigio-figures` is installed, let it own encoding, drawing, and figure checks.

- **Placement:** Row in the team's evaluation or docs database with Subject, Dataset or Benchmark, and Date properties.
- **First screen:** One `<callout>` stating the headline finding/answer, what produced it, the condition it depends on, and the claim strength (such as "observed in one run" or "held across 3 runs"; reserve launch/hold verdicts for `evaluation-audit`), followed by the headline comparison chart and two lines on how the test was built: the data, the base setup, and what changed.
- **Visible sections:**
  - `## Key takeaways` (3–5 concise bullets explaining what moved, why, and any caveat that changes interpretation folded directly into the claim line).
  - `## Comparison table` (full published model or configuration names in column 1—never internal aliases or truncated sizes—with comparable metrics side by side and explicit units).
  - `## Next actions and open questions` (what to ship, investigate, or re-measure next).
- **Collapse in 1-level toggles:** `<toggle heading="h3">Evaluation setup and parameters` (exact versions, model IDs, sample counts, dates) and `<toggle heading="h3">Per-item results and error breakdown`.
- **Cut:** Standalone "Evidence", "Limitations", or "Artifacts" sections on shared pages, statistical test names or bracketed intervals on the first screen, prose paragraphs reciting numbers already shown in a chart, and repeated ratio clutter inside bars.

## 6. Comparative analysis

When `design-exploration` is installed, use it to sharpen the options and identify what evidence would reverse the choice.

- **Placement:** Row in the team's docs or decisions database with Decision Status and Owner properties.
- **First screen:** One `<callout>` stating the recommended option, the single decisive reason, and what condition would flip the choice, immediately followed by the weighted or side-by-side criteria matrix (`Option | Criterion 1 | Criterion 2 | Cost or effort | Main trade-off`).
- **Visible sections:**
  - `## Why this option wins` (2–4 concise bullets tying the top criteria directly to observed differences).
  - `## What would change the choice` (concrete thresholds or missing measurements that would favor a runner-up).
  - `## Open questions` (remaining checks before committing).
- **Collapse in 1-level toggles:** `<toggle heading="h3">Option deep dives` (one short sub-block per option) and `<toggle heading="h3">Raw measurements and pricing calculations`.
- **Cut:** Long narrative essays repeating each option's marketing brochure, bloated table cells containing full paragraphs, and hidden internal nicknames for compared options.
