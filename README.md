# Gigio Skills

[![skills.sh](https://skills.sh/b/gigio1023/gigio-skills)](https://skills.sh/gigio1023/gigio-skills)

61 [Agent Skills](https://agentskills.io/) for software engineering, AI research, LLM/VLM training, evaluation, papers, writing, and figures. Choose the skills that help with the decision at hand. Each package has its own `SKILL.md` and can load supporting material as needed.

[Install sets](#install-sets) · [Install](#install) · [Where to start](#where-to-start) · [Skill catalog](#skill-catalog) · [Migration](docs/migration.md) · [Related repositories](#related-repositories) · [Development](#development)

## Install sets

| Install set | Skills | Scope |
| --- | ---: | --- |
| [Minimal](skills/minimal/) | 15 | Nine general skills and six for AI engineering, training, and research |
| [Additional](skills/additional/) | 46 | Optional methods, paper pipeline, publishing workflows, and integrations |

The recommended default is the minimal set. Either group within it also works independently. Installation makes a skill available. Its description, invocation settings, and the request determine when it runs.

## Install

The examples use the [Skills CLI](https://github.com/vercel-labs/skills) with Node.js 22.20 or newer. Replace the names after `--agent` with your target agents. Omit `--global` for a project install. For an existing installation, check the [migration notes](docs/migration.md) before changing sources or removing older copies.

### General skills only (9)

```bash
npx --yes skills@1.10.1 add 'gigio1023/gigio-skills#main' \
  --agent claude-code codex cursor --global --yes \
  --skill coding-standards bug-diagnosis orchestrate-subagents \
    internal-source-research read-agent-sessions session-handoff \
    clear-writing gigio-figures results-report
```

### AI skills only (6)

```bash
npx --yes skills@1.12.2 add 'gigio1023/gigio-skills#main' \
  --agent claude-code codex cursor --global --yes \
  --skill research-framing design-exploration literature-research evaluation-design ml-experiment llm-training
```

### Full minimal set (15)

```bash
npx --yes skills@1.12.2 add 'gigio1023/gigio-skills#main' \
  --agent claude-code codex cursor --global --yes \
  --skill coding-standards bug-diagnosis orchestrate-subagents \
    internal-source-research read-agent-sessions session-handoff \
    clear-writing gigio-figures results-report \
    research-framing design-exploration literature-research evaluation-design ml-experiment llm-training
```

### Optional skills and inventory

List the remote catalog, add two optional skills, and check the global installation.

```bash
npx --yes skills@1.10.1 add 'gigio1023/gigio-skills#main' --list
npx --yes skills@1.10.1 add 'gigio1023/gigio-skills#main' \
  --agent claude-code codex cursor --global --yes \
  --skill evaluation-analysis evaluation-audit
npx --yes skills@1.10.1 list --global
```

For an in-place update of a tracked skill, use its name, for example `npx --yes skills@1.10.1 update clear-writing --global`. Use `add` to select a new skill or refresh a changed source path.

## Where to start

- **A change to a large codebase.** Use `bug-diagnosis` to isolate a failure or `coding-standards` to implement a known change. Use `orchestrate-subagents` if parts can proceed independently.
- **A change to an AI system.** Use `design-exploration` to compare alternatives, `evaluation-design` to decide what would distinguish them, or `ml-experiment` to run a comparison. A useful result may be a counterexample or unresolved disagreement.
- **A research claim.** Use `literature-research` to trace prior work. For an existing result, `results-report` connects claims to measurements. Optional paper skills cover argument structure and submission review.

## Skill catalog

### General work

| Skill | Install set | Purpose |
| --- | --- | --- |
| [coding-standards](skills/minimal/coding-standards/) | minimal | Implement and verify changes against repository conventions and caller-visible behavior |
| [bug-diagnosis](skills/minimal/bug-diagnosis/) | minimal | Reproduce a failure and distinguish competing explanations with a targeted check |
| [orchestrate-subagents](skills/minimal/orchestrate-subagents/) | minimal | Split independent tasks, bound a handoff, and review the returned evidence |
| [internal-source-research](skills/minimal/internal-source-research/) | minimal | Trace a claim through the original records, attachments, and linked sources |
| [read-agent-sessions](skills/minimal/read-agent-sessions/) | minimal | Recover a prior decision or its evidence from stored conversations on request |
| [session-handoff](skills/minimal/session-handoff/) | minimal | Give a successor the current state, open questions, and next actions |
| [clear-writing](skills/minimal/clear-writing/) | minimal | Diagnose documents through five lenses, shape short messages, reports, and long-form prose in Korean and English, and check drafts cold |
| [gigio-figures](skills/minimal/gigio-figures/) | minimal | Apply a nine-question design language, compare encodings, and render/audit editorial, dark, paper, and interactive explorer figures |
| [results-report](skills/minimal/results-report/) | minimal | Explain measured differences, denominators, uncertainty, and limits on the claims |

### AI engineering and research

| Skill | Install set | Purpose |
| --- | --- | --- |
| [design-exploration](skills/minimal/design-exploration/) | minimal | Compare technical approaches and identify evidence that could change the choice |
| [research-framing](skills/minimal/research-framing/) | minimal | Frame AI or security problems with Heilmeier, 6-element threat models, Steinhardt de-risking probes, and a 10-flag research-theater audit |
| [literature-research](skills/minimal/literature-research/) | minimal | Run targeted Keshav 3-pass reading, concept-centric matrices, code forensics, and scoop checks without brute-force paper scraping |
| [evaluation-design](skills/minimal/evaluation-design/) | minimal | Design cases, criteria, adaptive security evaluations, confounder audits, and refuting-verifier gates |
| [ml-experiment](skills/minimal/ml-experiment/) | minimal | Design or interpret ablations, reproductions, and standalone serving comparisons with defensive checks and Lakatos reviews |
| [llm-training](skills/minimal/llm-training/) | minimal | Debug, configure, and preflight LLM/VLM weight updates across SFT, LoRA, DPO, GRPO, RLVR, packing, distributed stability, and train–inference parity |

### Design and evaluation

| Skill | Install set | Purpose |
| --- | --- | --- |
| [praxis-direction](skills/additional/praxis-direction/) | additional | Choose a technical direction and examine how a proposed system might fail |
| [idea-critique](skills/additional/idea-critique/) | additional | Find the strongest case for and against an idea and the evidence that could decide it |
| [design-doc](skills/additional/design-doc/) | additional | Maintain a single design decision or document interfaces and evidence for a larger design |
| [evaluation-operations](skills/additional/evaluation-operations/) | additional | Track attempts and results across evaluation or training runs |
| [evaluation-analysis](skills/additional/evaluation-analysis/) | additional | Check the unit of analysis and compare outcomes with paired or clustered intervals |
| [evaluation-audit](skills/additional/evaluation-audit/) | additional | Give a launch, hold, or report verdict on a built eval, judge, harness, or result |
| [spot-gpu-evaluation](skills/additional/spot-gpu-evaluation/) | additional | Plan placement, recovery, and scoring for evaluations on preemptible GPUs |

### Research papers

| Skill | Install set | Purpose |
| --- | --- | --- |
| [credo-taste](skills/additional/credo-taste/) | additional | Choose a research direction or judge whether a result could become a paper when invoked by name |
| [credo-paper-plan](skills/additional/credo-paper-plan/) | additional | Plan a paper's argument, Claim-Evidence Map, multi-venue threat/eval slots, figures, 5-reviewer critique, post-rejection triage, and rebuttals (`manual-only`) |
| [paper-writing](skills/additional/paper-writing/) | additional | Draft and claim-calibrate academic paper sections in LaTeX or Markdown from a Claim-Evidence Map with draft linting (`manual-only`) |
| [credo-journal](skills/additional/credo-journal/) | additional | Record research ideas, predictions, and hindsight when invoked by name (`manual-only`) |
| [credo-release](skills/additional/credo-release/) | additional | Run pre-submission, camera-ready, and arXiv checks across 7-surface numerical drift, `.bib`/DOI hygiene, anonymity, floats, and PDF fonts (`manual-only`) |

### Planning and project context

| Skill | Install set | Purpose |
| --- | --- | --- |
| [reframe-task](skills/additional/reframe-task/) | additional | Reframe goals with field concepts and earlier findings. Calling it by name saves useful project findings and links them from project instructions |
| [interview](skills/additional/interview/) | additional | Check for blind spots or ask focused questions to resolve a decision |
| [work-plan](skills/additional/work-plan/) | additional | Write, execute, or review a plan through the next decision |
| [work-status](skills/additional/work-status/) | additional | Compare current evidence with the goal and identify blockers and next actions |
| [terminology](skills/additional/terminology/) | additional | Resolve disputed terminology in the existing project glossary |

### Development and delivery

| Skill | Install set | Purpose |
| --- | --- | --- |
| [load-testing](skills/additional/load-testing/) | additional | Run and interpret load and capacity tests of a service or model endpoint |
| [review-panel](skills/additional/review-panel/) | additional | Collect independent reviews and weigh the evidence when invoked by name |
| [git-worktree-setup](skills/additional/git-worktree-setup/) | additional | Isolate repository work in a worktree while preserving existing changes |
| [draft-pr](skills/additional/draft-pr/) | additional | Commit, push, open a PR, or merge within the requested scope |
| [write-issue](skills/additional/write-issue/) | additional | Write and consolidate tracker issues around useful outcomes |
| [pr-review-comment](skills/additional/pr-review-comment/) | additional | Validate review findings against a PR diff and post them as maintainer-style inline comments |

### Writing and visualization

| Skill | Install set | Purpose |
| --- | --- | --- |
| [write-notion](skills/additional/write-notion/) | additional | Structure, write, or revise scannable Notion pages and verify the saved blocks |
| [gigio-slack](skills/additional/gigio-slack/) | additional | Draft Slack messages in the user's own voice, in Korean or English, with bullets that Slack renders as lists |
| [meeting-notes](skills/additional/meeting-notes/) | additional | Extract decisions and action items and prepare meeting notes for review |
| [korean-gov-report](skills/additional/korean-gov-report/) | additional | Write a Korean government-style briefing report and build it as an A4 PDF |
| [vuln-report](skills/additional/vuln-report/) | additional | Write and check vulnerability reports, advisories, and evidence packages for each disclosure venue |
| [release-notes](skills/additional/release-notes/) | additional | Explain changes between versions and reconcile counts for release notes |
| [insight-dashboard](skills/additional/insight-dashboard/) | additional | Define dashboard metrics, denominators, comparisons, and filters |
| [mermaid-diagrams](skills/additional/mermaid-diagrams/) | additional | Write readable, parser-safe Mermaid diagrams and validate their rendering |
| [gigio-decks](skills/additional/gigio-decks/) | additional | Make a light editorial slide deck PDF for a reader without a presenter, opening with a brief cover, index, and overview figure, with layout checks and page images |

### Agents and tools

| Skill | Install set | Purpose |
| --- | --- | --- |
| [prompting-guide](skills/additional/prompting-guide/) | additional | Adapt prompts and skill instructions to the target model and task |
| [skill-builder](skills/additional/skill-builder/) | additional | Turn real workflows into skills, including ones that work across Claude Code and Codex |
| [install-skill-pack](skills/additional/install-skill-pack/) | additional | Review and install selected skills and compare actual packages for each agent |
| [coordinator](skills/additional/coordinator/) | additional | Keep a lead session in a standing coordinator role that routes, verifies, and archives child sessions |
| [move-agent-work](skills/additional/move-agent-work/) | additional | Move agent work between this computer and a server or cloud in either direction, with an index of each harness's official pages |
| [move-claude-sessions-to-another-account](skills/additional/move-claude-sessions-to-another-account/) | additional | Move running Claude Code sessions on a Linux host to another signed-in account and resume them |
| [codex-delegate](skills/additional/codex-delegate/) | additional | Delegate a whole task from a non-Codex host to Codex with durable launch, resume, and handoff |
| [claude-delegate](skills/additional/claude-delegate/) | additional | Delegate a whole task to a separate Claude Code run on a chosen account or provider, with status, resume, and stop |
| [cursor-cli-delegation](skills/additional/cursor-cli-delegation/) | additional | Delegate planning, implementation, or review through Cursor CLI |
| [zcode-cli](skills/additional/zcode-cli/) | additional | Run and resume ZCode tasks with the user's permissions, check capacity and verify results |

### Other integrations

| Skill | Install set | Purpose |
| --- | --- | --- |
| [1password-cli](skills/additional/1password-cli/) | additional | Handle explicit local CLI requests with a limited disclosure scope |
| [gpu-rental](skills/additional/gpu-rental/) | additional | Track GPU ownership, rental periods, placement, and API costs |
| [reddit-search](skills/additional/reddit-search/) | additional | Check a specific reply or compare threads with dated evidence and coverage limits |
| [toss-portfolio-state](skills/additional/toss-portfolio-state/) | additional | Export a read-only Toss Invest portfolio snapshot |

## Related repositories

These repositories are versioned on their own and are not installed with this pack. Each README has its install steps.

| Repository | Skills | Adds |
| --- | --- | --- |
| [Game Studio](https://github.com/gigio1023/game-studio) | `game-direction`, `game-production`, `game-review` | Direction, production, and review across a game's lifecycle |
| [Godot Best Practice](https://github.com/gigio1023/godot-best-practice) | `godot-best-practice` | Godot implementation and review grounded in the project's engine version |
| [Unity Game Development](https://github.com/gigio1023/unity-game-dev-skill) | `unity-game-dev` | Unity gameplay implementation and review |
| [Astro Dev](https://github.com/gigio1023/astro-dev-skill) | `astro-dev` | Version-aware Astro implementation and migration |

Useful external skills: [kepano/obsidian-skills](https://github.com/kepano/obsidian-skills) for Obsidian vaults, [find-skills](https://github.com/vercel-labs/skills/tree/main/skills/find-skills) for discovering skills, and [shadcn-ui/ui](https://github.com/shadcn-ui/ui/tree/main/skills) for shadcn/ui work. Browse more on [skills.sh](https://skills.sh/) or with `npx --yes skills find`.

## Development

Each bundled skill's source is `skills/<install-set>/<skill-name>/`. [AGENTS.md](AGENTS.md) holds the authoring, set-placement, and validation rules, and [skill-builder](skills/additional/skill-builder/SKILL.md) guides skill authoring. Keep Markdown prose as natural paragraphs without hard wrapping.

Inspect a checkout without creating a tracked install:

```bash
npx --yes skills@1.10.1 add . --list
```

Before publishing, check that each `SKILL.md` name matches its folder, every referenced path exists, the catalog points to the right skill, `uv run --no-project python tools/check_skills.py` (or system `python3 tools/check_skills.py` when `uv` is unavailable) passes, and the listing finds 61 unique names.

| Topic | Document |
| --- | --- |
| Former names, moves, and merges, including gigio-pack and research-credo absorbed on 2026-10-12 | [docs/migration.md](docs/migration.md) |
| Catalog, source, and installation boundaries | [docs/repo-structure.md](docs/repo-structure.md) |
| Vocabulary decisions | [terminology.md](terminology.md) |
| Delegation and host model settings | [docs/routing-skills.md](docs/routing-skills.md) |
| Why `codex-delegate` is designed as it is | [docs/codex-delegate-decision-log.md](docs/codex-delegate-decision-log.md) |
| Writing skill composition and migration | [docs/writing-skills.md](docs/writing-skills.md) |
| Visualization, writing, and team-reporting research canon (40 lab references + 100+ concepts) | [docs/research-canon/README.md](docs/research-canon/README.md) |

## License

MIT, see [LICENSE](LICENSE). Files with their own license notice, such as those in `skills/minimal/clear-writing/`, keep its terms, and ideas adapted from other projects are credited in each skill's source notes. Prompt clauses quoted from Anthropic's documentation in `skills/additional/prompting-guide/references/fable/` are marked and linked there; they remain Anthropic's and are not covered by this license.
