# Gigio Skills

[![skills.sh](https://skills.sh/b/gigio1023/gigio-skills)](https://skills.sh/gigio1023/gigio-skills)

54 reusable [Agent Skills](https://agentskills.io/) for research and evaluation, software delivery, writing, and work with coding agents such as Claude Code, Codex, and Cursor. The skills live in two install sets: the **minimal set** is the default install, and the **additional set** is installed on request. [`npx skills`](https://github.com/vercel-labs/skills) copies the skills you choose into the agents you choose.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/figures/readme/repo-overview.dark.png">
  <img src="docs/figures/readme/repo-overview.light.png" width="720" alt="The gigio-skills repository holds skills/minimal with 32 skills installed by default, skills/additional with 17 skills installed on request, docs, and AGENTS.md. npx skills installs the chosen skills into Claude Code, Codex, Cursor, and other agents. Each skill is one folder with SKILL.md and optional references, scripts, and assets.">
</picture>

A skill is one folder. `SKILL.md` holds the description an agent reads to decide when to run the skill, plus its instructions; `references/`, `scripts/`, and `assets/` are loaded only for the decision that needs them. Each skill works on its own, so an ordinary task does not have to start a project workflow.

[Install sets](#install-sets) · [Install](#install) · [Where to start](#where-to-start) · [Catalog](#skill-catalog) · [Related repositories](#related-repositories) · [Development](#development)

## Install sets

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/figures/readme/install-sets.dark.png">
  <img src="docs/figures/readme/install-sets.light.png" width="720" alt="A skill package goes to skills/minimal only when it owns recurring work in the maintainer's own work, is picked by an ordinary request rather than only by name, and runs without an extra tool, account, or harness. Failing any test sends it to skills/additional. Examples: credo-paper-plan and credo-release are the paper track; credo-taste, credo-journal, and small-model-handoff are invoked by name; codex-delegate, 1password-cli, and toss-portfolio-state are bound to a harness or account.">
</picture>

- **Minimal set** `skills/minimal/`: 37 skills that cover the maintainer's recurring work. A minimal skill never requires an additional or external skill; it may mention one "when installed".
- **Additional set** `skills/additional/`: 20 skills for the paper track, evaluation on spot GPUs, GPU rental accounting, vulnerability reporting, release notes, by-name workflows, harness-specific delegation, and personal tools.
- **A set decides availability only.** Once installed, each skill's description and invocation settings decide when it runs. The minimal set reflects the maintainer's work, so choose sets and skills by your own.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/figures/readme/minimal-set.dark.png">
  <img src="docs/figures/readme/minimal-set.light.png" width="720" alt="The 32 minimal skills by kind of work. Research and evaluation: praxis-direction, design-exploration, idea-critique, design-doc, literature-research, internal-source-research, ml-experiment, evaluation-design, evaluation-operations, evaluation-audit. Project continuity: find-unknowns, interview, work-plan, session-handoff, terminology. Development and delivery: coding-standards, bug-diagnosis, load-testing, review-panel, git-worktree-setup, commit-and-push, draft-pr, write-issue. Writing and language: copydesk, write-notion. Design and visualization: frontend-design, insight-dashboard. Agents and harnesses: orchestrate-subagents, model-routing, prompting-guide, skill-builder, install-skill-pack.">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/figures/readme/additional-set.dark.png">
  <img src="docs/figures/readme/additional-set.light.png" width="720" alt="The 17 additional skills by kind of work. Research and evaluation: credo-taste, credo-paper-plan, credo-journal, credo-release. Development and delivery: pr-review-comment. Writing and language: english-prompt-review, vuln-report. Design and visualization: mermaid-diagrams. Agents and harnesses: codex-delegate, cursor-cli-delegation, zcode-cli, small-model-handoff, read-agent-sessions. Personal tools: 1password-cli, pdf-page-count, reddit-search, toss-portfolio-state.">
</picture>

## Install

Node.js 22.20 or newer is required by Skills CLI 1.7. Name your agents with `--agent`; the CLI's `--all` targets every skill and every supported agent, which is usually broader than intended.

Install the minimal set:

```bash
npx --yes skills add 'https://github.com/gigio1023/gigio-skills/tree/main/skills/minimal' \
  --skill '*' --agent claude-code codex cursor --global --yes
```

Use `skills/additional` in the same URL for the additional set, or `'gigio1023/gigio-skills#main'` for all 54 skills. Quote the `'*'` so the shell does not expand it.

Install selected skills by name:

```bash
npx --yes skills add 'gigio1023/gigio-skills#main' \
  --skill copydesk work-plan --agent claude-code codex --global --yes
```

Browse the pack, update installed skills, and check what is installed:

```bash
npx --yes skills add 'gigio1023/gigio-skills#main' --list
npx --yes skills update --global --yes
npx --yes skills list --global
```

Omit `--global` for a project-local install. `update` refreshes only skills already tracked; rerun `add` to install new ones. This pack's `frontend-design` shares its name with Anthropic's official `frontend-design` skill: install one of them, or keep both by renaming one through `install-skill-pack`.

## Where to start

An agent picks a skill from its description, so this table is for a person choosing what to install or invoke by name.

| Kind of work | Start with | Then |
| --- | --- | --- |
| Research or product direction | `praxis-direction`; `credo-taste` by name for a paper | `interview`, `design-exploration` |
| Clarify what you want | `interview`; `find-unknowns` for a quick pass | `work-plan`, `design-doc` |
| A system with no design yet | `design-exploration` | `idea-critique`, `design-doc` |
| A chosen concept | `design-doc` | `work-plan`, `coding-standards` |
| Code | `coding-standards` | `review-panel`, `draft-pr`, `commit-and-push` |
| Training or comparing models | `ml-experiment` | `evaluation-design`, `evaluation-operations` |
| Measuring quality | `evaluation-design` | `evaluation-operations`, `evaluation-analysis`, `evaluation-audit`, `insight-dashboard` |
| Analyzing eval results | `evaluation-analysis` | `results-report`, `evaluation-audit`, `insight-dashboard` |
| Reporting measured results: evals, latency, capacity, cost | `results-report` | `evaluation-analysis`, `load-testing`, `copydesk` |
| Evaluations on spot GPUs | `spot-gpu-evaluation` | `evaluation-operations` |
| Rented GPUs, owned hosts, and API spend | `gpu-rental` | `spot-gpu-evaluation` |
| Load or a failing system | `load-testing`, `bug-diagnosis` | `design-doc` when the fix changes a design |
| Documents, Notion pages, issues, PRs | `copydesk`, `write-notion`, `write-issue`, `draft-pr` | `review-panel` |
| A release note for a new version | `release-notes` | `draft-pr` for the GitHub release, `write-notion` |
| Delegation, prompts, skills | `orchestrate-subagents`, `lead-delegate`, `model-routing`, `prompting-guide`, `skill-builder` | `codex-delegate`, `small-model-handoff` |
| Continuing or handing off work | `work-plan`, `session-handoff` | `read-agent-sessions` |

## Skill catalog

Grouped by kind of work, in the same order as the figures above. Open a group to see what each skill does.

<details>
<summary><b>Research and evaluation</b>: 12 minimal, 5 additional</summary>

| Skill | Set | Use it to |
| --- | --- | --- |
| [praxis-direction](skills/minimal/praxis-direction/) | minimal | Sharpen an agenda into one bet, run the failure-mode pass on a new system, or set up the praxis profile |
| [design-exploration](skills/minimal/design-exploration/) | minimal | Open the design space for a model- or agent-based system: its root question, mechanisms, and concepts that differ in their bet |
| [idea-critique](skills/minimal/idea-critique/) | minimal | Steelman and attack one idea, then name the measurement that would decide it |
| [design-doc](skills/minimal/design-doc/) | minimal | Write or update a design document with interfaces, a verification split, a decision log, and an experiment queue |
| [literature-research](skills/minimal/literature-research/) | minimal | Read papers for a purpose, check prior art, survey models or datasets, and map mechanisms for a problem |
| [internal-source-research](skills/minimal/internal-source-research/) | minimal | Work out a Slack thread, Notion page, or Linear issue from its channel, attachments, and links, check its claims, and report what needs you |
| [ml-experiment](skills/minimal/ml-experiment/) | minimal | Design, run, or interpret training, adaptation, serving, or reproduction experiments |
| [evaluation-design](skills/minimal/evaluation-design/) | minimal | Design what an eval measures: failure modes, cases, labels, judges, and comparison conditions |
| [evaluation-operations](skills/minimal/evaluation-operations/) | minimal | Operate multi-run evaluation or training campaigns with durable attempt and result records |
| [evaluation-analysis](skills/minimal/evaluation-analysis/) | minimal | Analyze eval result rows: grain and outcome checks, clustered and paired intervals, and per-category multiplicity |
| [evaluation-audit](skills/minimal/evaluation-audit/) | minimal | Give a launch, hold, or report verdict on a built eval, judge, harness, or result |
| [results-report](skills/minimal/results-report/) | minimal | Write or review a report of measured results: what each claim rests on, data traps with computed numbers, charts, and a plain headline |
| [credo-taste](skills/additional/credo-taste/) | additional | Choose a research direction or judge whether a result could become a paper; invoked by name |
| [credo-paper-plan](skills/additional/credo-paper-plan/) | additional | Plan a paper's argument, claim-evidence map, prior work, and figures, or a reply to peer reviews |
| [credo-journal](skills/additional/credo-journal/) | additional | Record research ideas, predictions, and hindsight; invoked by name |
| [credo-release](skills/additional/credo-release/) | additional | Check a paper before submission or release |
| [spot-gpu-evaluation](skills/additional/spot-gpu-evaluation/) | additional | Run LLM and agent evaluations on spot GPUs: placement, restart path, restarter and holds, durable results, and preemption-aware scoring |

</details>

<details>
<summary><b>Project continuity</b>: 6 minimal</summary>

| Skill | Set | Use it to |
| --- | --- | --- |
| [find-unknowns](skills/minimal/find-unknowns/) | minimal | Run a quick blind-spot pass for what you have not considered, in any domain |
| [interview](skills/minimal/interview/) | minimal | Answer batched question rounds until the next action is clear |
| [work-plan](skills/minimal/work-plan/) | minimal | Write, execute, or review a plan through the next decision |
| [session-handoff](skills/minimal/session-handoff/) | minimal | Write one file a successor agent executes: state, next actions, and open questions |
| [work-status](skills/minimal/work-status/) | minimal | Report where ongoing work stands against its goal: each track's stage, blocked point and cause, direction, and next action, from live sources |
| [terminology](skills/minimal/terminology/) | minimal | Apply a project's recorded terms and settle contested names |

</details>

<details>
<summary><b>Development and delivery</b>: 8 minimal, 1 additional</summary>

| Skill | Set | Use it to |
| --- | --- | --- |
| [coding-standards](skills/minimal/coding-standards/) | minimal | Structure, write, verify, and test code in any language, with a Python reference |
| [bug-diagnosis](skills/minimal/bug-diagnosis/) | minimal | Find and verify the root cause of a code or system failure |
| [load-testing](skills/minimal/load-testing/) | minimal | Run and interpret load and capacity tests of a service or model endpoint |
| [review-panel](skills/minimal/review-panel/) | minimal | Review an artifact with separate reviewers from different model families and judge findings by evidence |
| [git-worktree-setup](skills/minimal/git-worktree-setup/) | minimal | Isolate repository work in a worktree while preserving existing changes |
| [commit-and-push](skills/minimal/commit-and-push/) | minimal | Commit and push the requested changes |
| [draft-pr](skills/minimal/draft-pr/) | minimal | Publish, update, or merge a pull request |
| [write-issue](skills/minimal/write-issue/) | minimal | Write and consolidate tracker issues around useful outcomes |
| [pr-review-comment](skills/additional/pr-review-comment/) | additional | Validate review findings against a PR diff and post them as maintainer-style inline comments |

</details>

<details>
<summary><b>Writing and language</b>: 3 minimal, 3 additional</summary>

| Skill | Set | Use it to |
| --- | --- | --- |
| [copydesk](skills/minimal/copydesk/) | minimal | Write, revise, and review documents in natural Korean and precise English; the entry point for any reader-facing text |
| [write-notion](skills/minimal/write-notion/) | minimal | Create and revise Notion pages that read without the work's context, in current Notion Markdown, without losing existing content |
| [meeting-notes](skills/minimal/meeting-notes/) | minimal | Turn a transcript or dictation into meeting notes with corrected names, sensitive talk removed, decisions, and action items, reviewed before publishing |
| [english-prompt-review](skills/additional/english-prompt-review/) | additional | Rewrite an English prompt naturally and explain nuance in your native language |
| [vuln-report](skills/additional/vuln-report/) | additional | Write and check vulnerability reports, advisories, and evidence packages for each disclosure venue |
| [release-notes](skills/additional/release-notes/) | additional | Write a team release note comparing two versions with reconciled counts and as-is and to-be charts, as PDF, HTML, or a GitHub release body |

`copydesk` supplies the shared writing principles that `draft-pr`, `write-issue`, and `write-notion` apply. See its [synthetic examples](skills/minimal/copydesk/references/synthetic-examples.md), [sharing and delivery](skills/minimal/copydesk/references/sharing-and-delivery.md) reference, and the [public writing sources](docs/writing-sources.md).

</details>

<details>
<summary><b>Design and visualization</b>: 2 minimal, 1 additional</summary>

| Skill | Set | Use it to |
| --- | --- | --- |
| [frontend-design](skills/minimal/frontend-design/) | minimal | Build and verify user-visible frontend work, from bug fixes to redesigns |
| [insight-dashboard](skills/minimal/insight-dashboard/) | minimal | Decide what a dashboard compares: metrics, denominators, filters, rankings, and explanatory text |
| [mermaid-diagrams](skills/additional/mermaid-diagrams/) | additional | Write readable, parser-safe Mermaid diagrams and validate their rendering |

</details>

<details>
<summary><b>Agents and harnesses</b>: 6 minimal, 5 additional</summary>

| Skill | Set | Use it to |
| --- | --- | --- |
| [orchestrate-subagents](skills/minimal/orchestrate-subagents/) | minimal | Coordinate delegated work and synthesize its evidence |
| [lead-delegate](skills/minimal/lead-delegate/) | minimal | Keep planning and judgment in the lead and hand whole tasks to child sessions: brief, report, and acceptance on evidence |
| [model-routing](skills/minimal/model-routing/) | minimal | Choose subagent models and effort; GPT research uses Sol 6.1, complex judgment uses Astra |
| [prompting-guide](skills/minimal/prompting-guide/) | minimal | Write, review, and migrate prompts, skills, and goal prompts for Claude Fable, Claude Opus, or GPT-6 |
| [skill-builder](skills/minimal/skill-builder/) | minimal | Turn real workflows into skills, including ones that work across Claude Code and Codex |
| [install-skill-pack](skills/minimal/install-skill-pack/) | minimal | Review and globally install skills from a chosen repository and revision |
| [codex-delegate](skills/additional/codex-delegate/) | additional | Delegate a whole task from a non-Codex host to Codex with durable launch, resume, and handoff |
| [cursor-cli-delegation](skills/additional/cursor-cli-delegation/) | additional | Delegate planning, implementation, or review through Cursor CLI |
| [zcode-cli](skills/additional/zcode-cli/) | additional | Configure API-key access, select a Zcode model and reasoning options, run a task, and resume its session |
| [small-model-handoff](skills/additional/small-model-handoff/) | additional | Package a settled step for a less capable executor; invoked by name |
| [read-agent-sessions](skills/additional/read-agent-sessions/) | additional | Find and read stored Codex, Claude Code, Zcode, or Hermes sessions for another agent |

</details>

<details>
<summary><b>Personal tools</b>: 5 additional</summary>

| Skill | Set | Use it to |
| --- | --- | --- |
| [1password-cli](skills/additional/1password-cli/) | additional | Use the local macOS 1Password CLI for vault, secret, OTP, and environment workflows |
| [gpu-rental](skills/additional/gpu-rental/) | additional | Keep a ledger of rented and owned GPUs and inference API spend: ownership, spend to date, burn, start and stop records, and placement |
| [pdf-page-count](skills/additional/pdf-page-count/) | additional | Count PDF pages and check page limits |
| [reddit-search](skills/additional/reddit-search/) | additional | Find Reddit threads and read full comment trees through the Arctic Shift archive |
| [toss-portfolio-state](skills/additional/toss-portfolio-state/) | additional | Export a read-only Toss Invest portfolio snapshot |

</details>

## Related repositories

These repositories are versioned on their own and are not installed with this pack. Each README has its install steps.

| Repository | Skills | Adds |
| --- | --- | --- |
| [Gigio Figures](https://github.com/gigio1023/gigio-figures) | `gigio-figures` | One look for every figure and chart in Notion, artifacts, PDF, and repository docs: forms by claim, one accent with gray comparisons, captions, and 2x PNG rendering |
| [Game Studio](https://github.com/gigio1023/game-studio) | `game-direction`, `game-production`, `game-review` | Direction, production, and review across a game's lifecycle |
| [Godot Best Practice](https://github.com/gigio1023/godot-best-practice) | `godot-best-practice` | Godot implementation and review grounded in the project's engine version |
| [Unity Game Development](https://github.com/gigio1023/unity-game-dev-skill) | `unity-game-dev` | Unity gameplay implementation and review |
| [Astro Dev](https://github.com/gigio1023/astro-dev-skill) | `astro-dev` | Version-aware Astro implementation and migration |

Useful external skills: [kepano/obsidian-skills](https://github.com/kepano/obsidian-skills) for Obsidian vaults, [find-skills](https://github.com/vercel-labs/skills/tree/main/skills/find-skills) for discovering skills, and [shadcn-ui/ui](https://github.com/shadcn-ui/ui/tree/main/skills) for shadcn/ui work. Browse more on [skills.sh](https://skills.sh/) or with `npx --yes skills find`.

## Development

Each bundled skill's source is `skills/<install-set>/<skill-name>/`. [AGENTS.md](AGENTS.md) holds the authoring, set-placement, and validation rules, and [skill-builder](skills/minimal/skill-builder/SKILL.md) guides skill authoring. Keep Markdown prose as natural paragraphs without hard wrapping.

Inspect a checkout without creating a tracked install:

```bash
npx --yes skills add . --list
```

Before publishing, check that each `SKILL.md` name matches its folder, every referenced path exists, the catalog points to the right skill, and the listing finds 54 unique names.

| Topic | Document |
| --- | --- |
| Former names, moves, and merges, including gigio-pack and research-credo absorbed on 2026-10-12 | [docs/migration.md](docs/migration.md) |
| Catalog, source, and installation boundaries | [docs/repo-structure.md](docs/repo-structure.md) |
| Vocabulary decisions | [terminology.md](terminology.md) |
| How `model-routing` divides work with orchestration skills | [docs/routing-skills.md](docs/routing-skills.md) |
| Why `codex-delegate` is designed as it is | [docs/codex-delegate-decision-log.md](docs/codex-delegate-decision-log.md) |
| Writing skill composition and migration | [docs/writing-skills.md](docs/writing-skills.md) |
| Figure sources for this README | [docs/figures/readme/](docs/figures/readme/) |

## License

MIT, see [LICENSE](LICENSE). Files with their own license notice, such as those in `skills/minimal/copydesk/`, keep its terms, and ideas adapted from other projects are credited in each skill's source notes. Prompt clauses quoted from Anthropic's documentation in `skills/minimal/prompting-guide/references/fable/` are marked and linked there; they remain Anthropic's and are not covered by this license.
