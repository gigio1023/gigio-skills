# Package ownership and source migration

## Claude Delegate

[claude-delegate](../skills/additional/claude-delegate/) joins the additional set on 2026-12-30, bringing the catalog to 61 packages (15 minimal, 46 additional). It runs a scoped task in a separate Claude Code process, on the plain login or on another account or provider through a local `claude-as` wrapper, and covers status, resume and stop with one Python script. [codex-delegate](../skills/additional/codex-delegate/) still owns Codex runs, and [orchestrate-subagents](../skills/minimal/orchestrate-subagents/) owns subagents inside a session.

## Move Agent Work

[move-agent-work](../skills/additional/move-agent-work/) joins the additional set on 2026-12-30, bringing the catalog to 60 packages (15 minimal, 45 additional). It moves coding-agent work between a computer and a server or cloud environment in either direction, for any harness. It separates what can move (files, conversation, running process, environment, control), points to the official pages of eight harnesses, and gives a Git, handoff file and tmux route that works with all of them. [session-handoff](../skills/minimal/session-handoff/) still owns writing the handoff file, and [move-claude-sessions-to-another-account](../skills/additional/move-claude-sessions-to-another-account/) still owns switching accounts on one host. Install it by name with `--skill move-agent-work`.

## Gigio Slack

[gigio-slack](../skills/additional/gigio-slack/) joins the additional set on 2026-12-30, bringing the catalog to 59 packages (15 minimal, 44 additional). It drafts Slack messages in the user's own voice, with a Korean and an English mode and the bullet syntax each Slack route needs. The voice comes from the user's recent messages at run time, so the package holds only general habits and invented examples. [clear-writing](../skills/minimal/clear-writing/) still owns documents, general prose edits and messages elsewhere. Install it by name with `--skill gigio-slack`.

## Gigio Decks

[gigio-decks](../skills/additional/gigio-decks/) joins the additional set on 2026-12-28, bringing the catalog to 58 packages (15 minimal, 43 additional). It makes a slide deck PDF that is shared in a company messenger and read alone: page grammar, a storyline for a reader without context, a figure form chosen per question, a disclosure pass before delivery, and a Python kit that fails the build on text that does not fit and renders page images. [gigio-figures](../skills/minimal/gigio-figures/) still owns a single chart or diagram and [results-report](../skills/minimal/results-report/) what a report of results may claim. It needs Chromium, so it stays outside the minimal set. Install it by name with `--skill gigio-decks`.

Since 2026-12-30 a deck also declares its argument: `slides.py` needs a `POINT` with the question, the answer, the reasons and their pages, and what changes. An older deck still renders but exits 1 until `POINT` is added, and slashed pairs such as `7/21` now fail in favor of a percentage with its sample size. Decks also gain message pages, drawn with `S.message(...)`: no figure, a large title and nested bullets. A deck of 8 or more body pages needs at least one, and the overview on page 1 can no longer be a heavy page. Korean text that ends in -다 or a polite ending now fails, because Korean slides are written in 개조식. Since 2027-01-01 the kit defaults to a light editorial paper theme (`slidebase.py`, `slidecharts.py`, `slidekit.py`) with a three-act opening for research decks: a concise `S.cover` brief mode (research, purpose, findings; classic `kpis` stays supported), an `S.index` roadmap on page 2, publication-figure overview primitives (`panel`, `pill`, `token_strip`, `bracket`), and an anti-cramming density note.

## Reframe Task

[reframe-task](../skills/additional/reframe-task/) grew out of the former `domain-lens`. It separates open goals from competing explanations and rewrites the request using field concepts and earlier project evidence. Calling it by name for project work now saves useful findings in the project's existing documentation, with `docs/field-guide.md` as a fallback. It checks the route from the applicable `AGENTS.md` or equivalent instructions through the index to the evidence, adding a short pointer where needed. Existing collections can keep their layout. Explicit requests to save and project recording instructions also apply. Implicit selection alone permits lookup. Read-only and chat-only requests leave files untouched. Project naming, prior art, research proposals, and evaluation protocols retain their existing owners.

## Five-pillar research, training, evaluation, and paper suite upgrade on 2026-12-25

The catalog now holds 56 packages (15 minimal, 41 additional) after a five-pillar consolidation reviewed across three model families:

- **Training (`llm-training` added to `minimal`, `AUT`)**: Splits hands-on LLM/VLM weight-update engineering (decontamination, assistant-only loss masks, global token normalization under gradient accumulation, `cu_seqlens`/`mRoPE` packing with autograd isolation checks, LoRA/OPD/VLM adaptation, DPO/SimPO/GRPO/Dr. GRPO/DAPO/GSPO/CISPO/RLVR, two-point Step-0/Step-1 train–inference rollout parity and prefix-cache invalidation, FSDP2/NCCL/exact DCP resume, `/dev/shm` `RemoveIPC` node hygiene, and stdlib `scripts/preflight_train.py` with 4-state `PASS`/`WARN`/`FAIL`/`NOT_RUN` output) out of [ml-experiment](../skills/minimal/ml-experiment/), which now focuses on factorial/ablation design, attribution, and standalone serving comparisons.
- **Evaluation & Engineering**: Fixed six reproduced defects in [evaluation-analysis](../skills/additional/evaluation-analysis/) (`degenerate_se` null p-values with optional exact sign-test bound `2^(1-C)` and `C < 6` warning, explicit `--ok-status`/`--system-fail-status`+`--system-fail-score`/listwise `--exclude-status` with Manski sensitivity bounds, Wilson intervals for independent `K=1` binary rates, conflicting-duplicate rejection, identical-subset `_noise_split`, overflow-free `pass@k`/`pass^k`, multi-pair Holm, optional `--cost`/`--latency`, and an inlined Pre-Report Hold Gate). Upgraded [evaluation-audit](../skills/additional/evaluation-audit/) (timeout and chronological/group split alignment, cross-family Refuting Verifier `CONFIRMED`/`REFUTED`/`UNRESOLVED`, adaptive-attack and Arp P1–P10 gates, host-isolated evaluators), [evaluation-operations](../skills/additional/evaluation-operations/), [load-testing](../skills/additional/load-testing/), [design-doc](../skills/additional/design-doc/), and [work-plan](../skills/additional/work-plan/), and fixed dangling `insight-dashboard` pointers in [results-report](../skills/minimal/results-report/).
- **Unified 3+1 Paper Pipeline**: Upgraded [credo-paper-plan](../skills/additional/credo-paper-plan/) (multi-venue ML + Security/SaTML archetypes, 7 editorial questions, 5-reviewer adversarial critique, post-rejection triage), added MIT-original [paper-writing](../skills/additional/paper-writing/) (section contracts, table-bound claim calibration keeping material scope limits and adverse findings, `assets/latex_figure_helpers.tex`, and `scripts/check_paper_draft.py`), patched [gigio-figures](../skills/minimal/gigio-figures/) with `pdf.fonttype: 42`/`ps.fonttype: 42` and print-column presets (`paper-col`, `paper-full`, `paper-1col`), upgraded [credo-release](../skills/additional/credo-release/) (7-surface numerical drift, `.bib`/DOI/arXiv grounding, expanded `scripts/check_tex.py` with float/bib/blind/template/PDF-font checks), added a `.tex` qualifier guardrail to [clear-writing](../skills/minimal/clear-writing/), and added multi-API search & scoop-sweep guidance to [literature-research](../skills/minimal/literature-research/).
- **L1 Budget & Manual-Only Parity**: Converted 14 additional/on-request skills (`evaluation-audit`, `evaluation-operations`, `load-testing`, `design-doc`, `work-plan`, `idea-critique`, `praxis-direction`, `credo-paper-plan`, `paper-writing`, `credo-release`, `meeting-notes`, `session-handoff`, `read-agent-sessions`, `pr-review-comment`) to paired Claude+Codex `manual-only`, compressed auto-invoked descriptions, and added `MINIMAL_AUT_DESC_CAP` and `MINIMAL_AUT_TOTAL_CAP` guards to `tools/check_skills.py`.

## First-principles research suite redesign and L1 budget diet on 2026-12-25

[research-framing](../skills/minimal/research-framing/) joins the minimal AI set (54 packages total: 14 minimal, 40 additional), replacing legacy brute-force 200-300 paper counting (`research-patterns`) with problem-first Heilmeier framing, 6-element threat modeling, AI vs. Top-4 security venue alignment, Steinhardt failure-rate de-risking (`log(1/s)/t` + Dumb/Oracle headroom bracket), a 10-flag Research Theater circuit breaker, targeted suspected-slop checks, and a deterministic `check_research_state.py` linter. [literature-research](../skills/minimal/literature-research/) was rebuilt from 117 lines down to a concise core centered on SoK/break-paper-first reading, Keshav 3-pass + code forensics on 3-5 anchors, concept-centric matrices, and scoop checks (moving library storage mechanics to `references/library-preservation.md`). [evaluation-design](../skills/minimal/evaluation-design/) adds Carlini/Tramèr adaptive attacks & Attack Unit Tests, Arp et al. P1-P10 ML-in-security confounder audits, Trail of Bits-style refuting-verifier gates, and host-isolated immutable evaluators; [ml-experiment](../skills/minimal/ml-experiment/) adds Explore/Understand/Confirm separation, Karpathy defensive checks, qualitative error taxonomies, and Lakatos progressive-vs-degenerating checks; [coding-standards](../skills/minimal/coding-standards/) distinguishes disposable Speed-1 probes from Speed-2 hardened harnesses; [bug-diagnosis](../skills/minimal/bug-diagnosis/) adds Trail of Bits / Project Zero / Kettle security root-cause and 4-step variant-analysis auditing; [results-report](../skills/minimal/results-report/) links a Stage 5 paper-distillation, Claim-Evidence Matrix, and 5-reviewer red-team audit. Thirteen by-name, admin, harness-specific CLI, billed-infrastructure, and rare specialist additional skills (`codex-delegate`, `coordinator`, `git-worktree-setup`, `gpu-rental`, `install-skill-pack`, `korean-gov-report`, `move-claude-sessions-to-another-account`, `prompting-guide`, `reddit-search`, `skill-builder`, `spot-gpu-evaluation`, `write-issue`, `zcode-cli`) now set both `disable-model-invocation: true` in `SKILL.md` and `policy.allow_implicit_invocation: false` in `agents/openai.yaml`; `tools/check_skills.py` enforces Claude/Codex manual-flag parity.

## Gigio Figures absorbed and writing/eval updates on 2026-12-25

[gigio-figures](../skills/minimal/gigio-figures/) joins the minimal general set (bringing the catalog to 53 packages: 13 minimal, 40 additional) with a v3.1 design-language architecture: nine diagnostic design questions, encoding comparison for findings, four modes (`editorial`, `dark`, `paper`, `explorer`), subject-consistent CVD/APCA-verified tokens (`assets/tokens.json`), optional Matplotlib/SVG helpers (`viz_theme.py`, `figkit.py`), golden bespoke/explorer starters, and reader-defect auditing across Matplotlib, SVG, and HTML (`audit_figure.py`, `render.py`). [clear-writing](../skills/minimal/clear-writing/) adds five ordered diagnostic lenses, [report design concepts](../skills/minimal/clear-writing/references/report-design-concepts.md), [long-form craft](../skills/minimal/clear-writing/references/long-form-craft.md), speech-act message framing, causal/construction-first reports, drafter-briefing rules, and anti-paraphrase Korean checks. [evaluation-design](../skills/minimal/evaluation-design/) and [ml-experiment](../skills/minimal/ml-experiment/) share a conditional [run gate](../skills/minimal/evaluation-design/references/run-gate.md) consumed by [results-report](../skills/minimal/results-report/), which now defaults to counts/per-run views with intervals only when a verdict turns on them and adds a cross-artifact report-figure linter. [write-notion](../skills/additional/write-notion/) aligns figure framing, conditional 3-mode review headers, internal real-name rules, bold restraint, and toggle table read-back checks.

## New account move skill on 2026-12-24

[move-claude-sessions-to-another-account](../skills/additional/move-claude-sessions-to-another-account/) joins the additional set, bringing the catalog to 52 packages and the additional set to 40. It moves running Claude Code sessions on a Linux host to another signed-in account and resumes them. [session-handoff](../skills/minimal/session-handoff/) still owns a written handoff about one task, and [read-agent-sessions](../skills/minimal/read-agent-sessions/) still owns finding an earlier conversation. Install it by name with `--skill move-claude-sessions-to-another-account`.

## Writer renamed to clear-writing on 2026-12-17

The general writer `copydesk` is now [clear-writing](../skills/minimal/clear-writing/). The old name described an editing desk; the package now first decides what kind of document the reader needs and what its first screen answers, then edits sentences. The source path moved from `skills/minimal/copydesk/` to `skills/minimal/clear-writing/`, and the scripts, the writing profile, and the license notices moved with it. Other skills, the README catalog, and the instruction templates now name `clear-writing`; records of earlier decisions keep the name in use at the time.

The Skills CLI tracks the old name and path, so `skills update` does not follow the rename. During a separately requested refresh, install `clear-writing` by name, verify it in each harness, change the Claude Code import to `@~/.agents/skills/clear-writing/references/writing-profile.md`, refresh the Codex copy with `uv run --no-project python ~/.agents/skills/clear-writing/scripts/sync_profile.py ~/.codex/AGENTS.md` (fallback: `python3`), and only then remove `copydesk`.

## ZCode CLI on 2026-12-16

The [ZCode CLI skill](../skills/additional/zcode-cli/) follows the host's model and effort settings. For users who have chosen full access, it passes `--mode yolo` unless the current request specifies another mode or restriction. If the launcher has no capacity, the skill returns a prompt for later use. After an interrupted task, it checks existing work and the saved session before resuming.

## New coordinator skill on 2026-12-16

[coordinator](../skills/additional/coordinator/) joins the additional set, bringing the catalog to 51 packages and the additional set to 39. It owns the standing role of a lead session that routes work to child sessions, keeps a session ledger, verifies results and archives finished sessions. [orchestrate-subagents](../skills/minimal/orchestrate-subagents/) keeps packets, the dispatch loop and result merging, and points a standing coordinator role to `coordinator` when installed. Install it by name with `--skill coordinator`.

## Install sets and merged skills on 2026-12-12

The [catalog](../README.md#skill-catalog) now has 50 packages. The recommended minimal set contains eight general skills and four AI skills. Choose either group or all 12 with the [install commands](../README.md#install). The other 38 skills remain available by name.

### Package replacements

| Previous package | Current owner | Scope |
| --- | --- | --- |
| `commit-and-push` | [draft-pr](../skills/additional/draft-pr/) | Stop after the requested Git or PR action |
| `find-unknowns` | [interview](../skills/additional/interview/) | Check for blind spots without requiring a question round |
| `lead-delegate` | [orchestrate-subagents](../skills/minimal/orchestrate-subagents/) | Delegate a whole task and assess the evidence returned |
| `small-model-handoff` | [orchestrate-subagents](../skills/minimal/orchestrate-subagents/) | Hand off a bounded step with its constraints and acceptance criteria |
| `english-prompt-review` | [clear-writing](../skills/minimal/clear-writing/) | Revise an English prompt and explain wording choices |
| `model-routing` | [Host configuration](routing-skills.md) | Keep explicit choices and inherit unspecified settings |
| `frontend-design` | Project conventions | Choose a design system or external skill for the project |
| `pdf-page-count` | [Standalone script](../tools/count_pdf_pages.py) | Run `uv run --no-project python tools/count_pdf_pages.py --help` (fallback: `python3`) from a checkout |

### Source path changes

- `read-agent-sessions` moved from `skills/additional/` to `skills/minimal/`. Read stored conversations only when requested.
- 21 skills retained their names and moved from `skills/minimal/` to `skills/additional/`.
  - `design-doc`, `draft-pr`
  - `evaluation-analysis`, `evaluation-audit`, `evaluation-operations`
  - `git-worktree-setup`, `idea-critique`, `insight-dashboard`, `install-skill-pack`, `interview`, `load-testing`
  - `meeting-notes`, `praxis-direction`, `prompting-guide`, `review-panel`
  - `skill-builder`, `terminology`, `work-plan`, `work-status`, `write-issue`, `write-notion`.

### Existing installations

1. List installed skills with `npx --yes skills@1.10.1 list --global`. Check the source and destination of each affected copy, especially if a different publisher offers the same name. Preserve local edits before replacing a copy.
2. Run the selected [install command](../README.md#install). Use the same source and agents with `--skill` followed by the names of any optional skills you still need. Re-add moved skills to refresh their tracked paths.
3. Verify the installed files and links as well as the recorded source. Update explicit invocations in project instructions. A smaller selection does not remove previous installations. Remove a retired copy only after confirming its source and the availability of any replacement you need.

## Earlier migrations

Since 2026-10-12 this repository is the single pack: Gigio Pack and Research Credo were imported, their skills merged here, and both repositories archived (see [the 2026-10-12 mapping](#merges-renames-and-new-skills-on-2026-10-12)). The sections below record earlier moves between the three repositories in date order, and their ownership statements describe the arrangement at that time.

## Incoming from Gigio Pack

The following names and their helper resources move from Gigio's `skills/<name>/` into this repository's `skills/development/<name>/`:

- `orchestrate-subagents`
- `small-model-handoff`
- `fable5-model-routing`
- `git-worktree-setup`
- `commit-and-push`
- `draft-pr`
- `python-coding-standards`

The migration starts from Gigio main at `ada2fa6`. Earlier package history remains in Gigio. Orchestration and bounded handoff wording is adjusted to support the current decision round without requiring a fully fixed project plan.

## Outgoing to Research Credo

| Current source | Destination source |
| --- | --- |
| `skills/development/evaluation-operations/` | research-credo `skills/evaluation-operations/` |
| `skills/productivity/internal-source-research/` | research-credo `skills/internal-source-research/` |

The names and resources are preserved, including the reader-record refinements from the writer branch. No duplicate discoverable compatibility packages remain here. Research methods are independent of whether their result changes code.

## Renamed and removed on 2026-09-23

The owner stopped using GPT-5.6 models, and OpenAI publishes one prompting guide for the GPT-6 family.

| Before | After |
| --- | --- |
| `skills/development/gpt6-astra-prompting-guide/` | `skills/development/gpt6-prompting-guide/`, covering GPT-6 Astra and Sol |
| `skills/development/gpt56-sol-prompting-guide/` | Removed; GPT-6 Sol prompts use `gpt6-prompting-guide` |
| `gpt6-astra-model-routing` Codex roles `terra-scout`, `luna-clerk` | `sol-scout`, `sol-clerk`, both on `gpt-6-sol` |

The Skills CLI tracks installed skills by path, so an update does not rename them. After this change merges, install `gpt6-prompting-guide`, confirm it is discovered, and remove the old global names only when the owner asks: `npx --yes skills remove --global gpt6-astra-prompting-guide gpt56-sol-prompting-guide --yes`. Codex role files already copied to `~/.codex/agents/` keep their old names until they are replaced.

## Merged on 2026-09-29

`python-docstrings` was merged into `python-coding-standards`. Docstring and comment work reads the same repository conventions, carries the same review-versus-change authority boundary, and runs the same checks as any other Python change, and the coding-standards skill already owned "explain what the code cannot show". The merged description carries the docstring triggers ("docstring 추가", "주석 보강", "문서화해줘" on Python source).

| Before | After |
| --- | --- |
| `skills/development/python-docstrings/SKILL.md`, `references/contract-patterns.md`, `references/review-checklist.md` | `skills/development/python-coding-standards/references/docstrings-and-comments.md` |
| `skills/development/python-docstrings/scripts/verify_doc_only_diff.py`, `scripts/smoke_test.sh` | `skills/development/python-coding-standards/scripts/` (the guard now parses without type comments, normalizes `...` and `pass` bodies, and finds directives anywhere in a comment) |

After this change merges, update `python-coding-standards` and remove the old global name only when the owner asks: `npx --yes skills remove --global python-docstrings --yes`.

## Astra defaults and writing integration, 2026-10-06

The GPT routing defaults in this section were superseded on 2026-10-24 by the policy below.

GPT work defaulted to Astra. GPT-6.1 Sol was reserved for fixed mechanical collection or execution with no semantic decisions. Source selection, summaries, diagnosis, implementation, writing, and review stayed with Astra even when their scope was bounded. `codex-delegate` used the same default and applied the routing policy to authorized internal subagents.

| Previous asset or behavior | Replacement |
| --- | --- |
| `sol-scout`, `sol-builder` Codex roles | `astra-scout`, `astra-builder` |
| `sol-clerk` on GPT-6 Sol | `sol-clerk` on GPT-6.1 Sol, mechanical work only |
| Unnamed Codex workers on Sol | Astra workers |
| `fable-lean-builder` with reduced effort | `fable-builder` with session effort |
| One fixed writing revision rule | New writing, local correction, or broad revision from the request |
| STE sentence and connective limits in the writing profile | Meaning-preserving clarity with language-appropriate sentences |

Changing these files does not change an active session. During an explicitly requested installation, reconcile previously copied role files with the selected role set, preserve unrelated custom definitions, and verify the actual model and effort at dispatch. A legacy role that remains installed can still pin an old model. Existing delegated runs retain their recorded model and lifecycle evidence when resumed; choose a new mission when a different lead model is needed.

`clear-writing` incorporates useful STE-inspired English clarity principles. The external `asd-ste100` skill is neither modified nor required. Update the installed clear-writing package before refreshing any user-scope writing-profile copy with `sync_profile.py`. The source profile and repository instruction template change together; publication alone does not replace the live user files.

## Publication and installation

Merge the Research Credo destination first, then this change, then the Gigio source removals. The merged writer was installed and verified before the slop-aware-writing repository was archived on 2026-09-24. Review destination contents before removing source packages.

Publishing PRs does not install them. During a separately requested refresh, use `install-skill-pack` to select the available destination revision, add the moved names, and verify tracked repository/path metadata and the intended harness destinations. A same-name installed directory alone does not prove migration; old source metadata cannot follow a moved path automatically. Preserve customizations, avoid duplicate names, and never uninstall first or hand-edit installer locks.

The writer is `clear-writing`, renamed from `copydesk` on 2026-12-17; `copydesk` was renamed from `technical-report-writing` on 2026-09-24 (reinstall under the new name and remove the old package); `share-internal-doc` was merged into it on 2026-09-24 as `references/sharing-and-delivery.md` and retired from Gigio Pack. `slop-aware-writing` and `korean-clarity` are merged into the writer; their repository was archived on 2026-09-24 and remains the MIT license source. See [writing composition](writing-skills.md).

## Install sets on 2026-10-12

Bundled packages moved from `skills/development/` and `skills/productivity/` into two install sets. `skills/minimal/` holds the default install and `skills/additional/` the on-request install. The packages imported from Gigio Pack (`3b206a1`) and Research Credo (`6217cd0`) on the same day were placed directly into these sets. `gigio-project-setup` was not imported as a package; its duty moved into `work-plan` in the merge below.

The Skills CLI tracks each installed package by repository and path, so `skills update` does not follow the move. During a separately requested refresh, use `install-skill-pack` with an explicit mapping from each installed name and tracked source to its new path, install the new paths by name, verify tracked metadata and harness destinations, and only then remove packages still attributed to retired sources.

## Merges, renames, and new skills on 2026-10-12

| Former names | Current name | Set | Change |
| --- | --- | --- | --- |
| `gigio-write-plan`, `gigio-execute-plan`, `gigio-review-results`, `gigio-project-setup` | `work-plan` | minimal | Write, execute, review, and project-context modes, each opened only on request; old plan files keep working |
| `deep-interview` | `interview` | minimal | Independent questions asked together in rounds; measurement questions become investigation items |
| `use-terminology`, `curate-terminology` | `terminology` | minimal | Read-only lookup first, curation only for gaps, disputes, or requests |
| `fable5-model-routing`, `gpt6-astra-model-routing` | `model-routing` | minimal | Dispatcher over two unchanged family policies; agent and role files keep their models and effort |
| `fable5-prompting-guide`, `opus5-prompting-guide`, `gpt6-prompting-guide` | `prompting-guide` | minimal | Dispatcher over three unchanged family guides |
| `cross-harness-skills` | `skill-builder` | minimal | Absorbed as conditional references |

New in the minimal set: `design-exploration`, `idea-critique`, `design-doc`, and `bug-diagnosis`. `literature-research` gains a mechanism-map mode, and `find-unknowns` is realigned to scan broadly for what neither side has noticed, lead with its own view, and ask the consequential questions together. The writing profile's "First screen" heading is now "Opening". Concepts adapted from mattpocock/skills (`49dd158`, MIT License, Copyright (c) 2026 Matt Pocock) are rewritten and credited in each skill's source notes.

The repository was renamed from `gigio1023/agent-skills` to `gigio1023/gigio-skills` on the same day. GitHub redirects the old URL, but packages installed from it keep the old source in the Skills CLI lock until they are reinstalled from the new name.

Descriptions named their former names until 2026-10-12; since then former names live only in this document, and a request that uses one is routed by the tables here. Installed copies under the former names are not updated by `skills update`; during a requested refresh, install the current names, verify them, then remove the former names. Codex role files and agent definitions already installed from the routing skills keep working, but their text names the former routing skill until they are reinstalled.

## Coding standards, review, and load testing on 2026-10-12

| Former name or set | Current name or set | Change |
| --- | --- | --- |
| `python-coding-standards` | `coding-standards` | Language-agnostic code and test principles; Python moves to `references/python/` |
| `insight-dashboard`, `frontend-design` in additional | minimal | Report and dashboard front ends are recurring work |
| None | `review-panel` | Separate reviewers, usually from different model families, with findings judged by evidence |
| None | `load-testing` | Load and capacity tests of services and model endpoints |

`interview` now applies the unknowns lens inside an interview (the user's current understanding, a first-round blind-spot scan, tacit criteria shown as options), while `find-unknowns` stays the quick standalone pass. During a requested refresh, install the current names, verify them, then remove `python-coding-standards`.

## Listing budget and goal prompts on 2026-10-12

| Former name or text | Current | Change |
| --- | --- | --- |
| `goal-prompting` in additional | `prompting-guide/references/goal-mode/` | Goal mode guidance is a reference the prompting guide loads on request; the package is removed |
| "Formerly …" clauses in descriptions | This document | Former names left the descriptions |
| Ten descriptions over 1,000 characters or carrying former names | Shortened under the description rule in `AGENTS.md` | What the skill does, the phrases that call it, and a NOT clause |

Claude Code lists skills within about 1% of the model's context window and Codex within 2%. When the listing overflows, Claude Code drops the descriptions of the least-used skills and Codex shortens descriptions and then omits skills. The pack's descriptions totaled 31,483 characters across 48 skills before this change. During a requested refresh, reinstall the changed skills, verify them, then remove `goal-prompting`.

## Vulnerability reporting on 2026-10-14

| Former name or set | Current name or set | Change |
| --- | --- | --- |
| None | `vuln-report` in additional | Vulnerability reports, advisories, and their evidence packages, with rules sourced from a survey of published reports, maintainer policies, and record formats |

`clear-writing` keeps general writing; `vuln-report` owns report structure, evidence, severity and range decisions, and disclosure for security findings. It sits in the additional set because the minimal-set test in `AGENTS.md` asks whether a kind of the maintainer's work recurs without an owner, and that has not been asserted for security reporting. Install it by name when needed.

## ZCode CLI on 2026-10-14

`zcode-cli` joined the additional install set for CLI discovery, authorized API key setup, model selection, task execution and session continuation. The original release selected a fixed default model. `read-agent-sessions` retained responsibility for reading stored conversations from another agent.

## Spot GPU evaluation on 2026-10-19

| Former name or set | Current name or set | Change |
| --- | --- | --- |
| None | `spot-gpu-evaluation` in additional | Operating LLM and agent evaluations on preemptible or spot GPU instances: placement, restart path, restarter and holds, guest lifecycle units, durable publication, preemption-aware scoring, monitoring, and cost |

`evaluation-operations` keeps campaign state across runs, `ml-experiment` keeps training and serving-configuration comparisons, and `load-testing` keeps capacity under load; the new skill owns the node-level operation of an evaluation on capacity the provider can reclaim. It sits in the additional set because it needs a cloud account with spot GPU capacity, which an installer may lack. Install it by name when needed.

## GPT research and decision routing, 2026-10-24

GPT-6.1 Sol now handles ordinary research, source selection, collection, organization, and cited summaries. Astra handles consequential judgment, decision synthesis, complex work, and final review. The GPT policy in `model-routing` owns this division, including workers inside `codex-delegate` missions; the mission lead still defaults to Astra.

| Previous asset or behavior | Current behavior |
| --- | --- |
| Unnamed workers on Astra | Sol 6.1, with explicit Astra selection for complex work and decisions |
| `astra-scout` for all research | `sol-scout` for ordinary research; `astra-scout` for difficult investigation and decision synthesis |
| Sol restricted to mechanical execution | Restriction retained only for `sol-clerk` or a deliberately selected mechanical contract |
| GPT role effort defaults | Still `xhigh` |

A skill refresh updates instructions and bundled assets. To activate the Codex role files, use the configuration installation procedure in `model-routing`, preserve unrelated settings, and replace a legacy GPT-6 Sol `sol-scout` with the current Sol 6.1 asset. Existing sessions and resumed missions keep their recorded settings.

## Release notes on 2026-11-01

| Former name or set | Current name or set | Change |
| --- | --- | --- |
| None | `release-notes` in additional | Team release notes for a new version of a taxonomy, standard, dataset, API, library, or product: a version diff whose data file is the only source of the note's numbers, as-is and to-be comparisons with restrained charts, and PDF, HTML, and GitHub release Markdown rendered from one source with number and design checks |

`clear-writing` keeps general documents, the writing profile, and its production routes; the new skill owns the release-note form, the version diff, and the checks that tie every printed number to the data file. `draft-pr` and `write-notion` keep publication. It sits in the additional set because it renders through Playwright's Chromium or WeasyPrint, a tool the installer may lack. Install it by name when needed.

## Evaluation analysis on 2026-11-04

| Former name or set | Current name or set | Change |
| --- | --- | --- |
| None | `evaluation-analysis` in minimal | Analysis of per-sample eval result rows: key and grain checks, outcome classes and denominators, item-level scores from K samples, clustered and paired intervals for rates and model differences, per-category Holm and Benjamini-Hochberg over a declared family, and the data and prediction noise split, with a standard-library script |

`evaluation-design` keeps what an eval measures and the sizing of a run, `evaluation-audit` keeps the verdict and its "headline recomputes" check, `evaluation-operations` keeps campaign state, `ml-experiment` keeps the design of training and serving comparisons, and `insight-dashboard` keeps how a view presents the numbers. Before this change no skill owned the statistics of a finished result table, and the `1/sqrt(nR)` planning rule in `evaluation-design` and `evaluation-audit` was the only stated interval; both references now call it a lower bound that ignores item clusters and the correlation of repetitions, and point to the new skill. It sits in the minimal set because analyzing eval results recurs in the maintainer's work without another owner, an ordinary request selects it, and its script needs only Python's standard library. Install it on the next refresh of the minimal set.

## Lead delegation on 2026-11-21

| Former name or set | Current name or set | Change |
| --- | --- | --- |
| None | `lead-delegate` in minimal | A lead session keeps planning and judgment and hands whole tasks to child sessions that own them end to end: what each side holds, the brief, the one-time report with evidence lines, acceptance checks, and per-harness session mechanics for Claude Code and Codex. |

`orchestrate-subagents` keeps the choice of unit, packets, the dispatch loop, and merging results inside one session. `model-routing` keeps model and effort policy; the role table in `lead-delegate` is a default that a routing policy or user instruction overrides. `codex-delegate` keeps the launch, watch, and recovery of a detached Codex run.

## GPU rental on 2026-12-02

| Former name or set | Current name or set | Change |
| --- | --- | --- |
| None | `gpu-rental` in additional | A ledger for rented GPUs, owned GPU hosts, and inference API spend: attribution of resources to their creator, spend to date and burn, start and stop records, cleanup proposals that wait for approval, checks before renting, placement on owned hosts, and Token Factory usage estimates |

`spot-gpu-evaluation` keeps the operation of an evaluation on capacity the provider can reclaim, including holds and the restarter; `gpu-rental` links to it for stopping spot nodes and owns the account-level view across providers. Provider plugins keep their own operations, such as Runpod's cost audit and pod lifecycle. It sits in the additional set because it needs cloud accounts and a local profile, which an installer may lack.
