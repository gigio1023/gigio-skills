# Terminology

Use the English names and contextual meanings recorded here in the pack's skills, references, and documentation. Detailed entries live under `docs/terminology/`; preserve their usage conditions and scope.

## Common rules

- Names follow the harness documentation or paper that owns the concept. Explanations use plain English, the working language of this pack's skills.
- A word found in model-written prose is not evidence of usage. Check official documentation, maintainer writing, or papers before adopting a noun, and record the source.
- A decision to retire a word is an editorial choice for this pack's reader-facing prose. It is recorded with its date, scope, reason, and exceptions in [anti-patterns](docs/terminology/anti-patterns.md); it does not claim the word is wrong in another field.

## Representative terms

| Term | Concise meaning and scope | Reference |
| --- | --- | --- |
| subagent | An agent a lead spawns to handle a delegated task; the running instance. Claude Code, Codex, Cursor, and Anthropic's engineering writing all use it. | [R001](docs/terminology/references.md#r001), [R003](docs/terminology/references.md#r003), [R005](docs/terminology/references.md#r005), [R013](docs/terminology/references.md#r013) |
| subagent definition | The configured record that fixes a subagent's model, effort, tools, and instructions. Say "agent file" when pointing at its path. Codex calls the same thing a custom role or agent type. | [R002](docs/terminology/references.md#r002), [R004](docs/terminology/references.md#r004) |
| task | The unit of work a lead delegates; "delegated task" on first use when the parent task is also in view. | [R001](docs/terminology/references.md#r001), [R003](docs/terminology/references.md#r003) |
| dispatch | The act of handing a task to a subagent. Distinguish requested settings from values the host actually confirms. | [R010](docs/terminology/references.md#r010), [R011](docs/terminology/references.md#r011), [R021](docs/terminology/references.md#r021) |
| route | A standing assignment of a class of work to a model at an effort. Say "assignment" for one spawn's decision. The routing literature's word. | [R008](docs/terminology/references.md#r008), [R009](docs/terminology/references.md#r009) |
| tier | A difficulty class in a routing policy. The host sets any such policy. Keep model class and service tier distinct. | [R010](docs/terminology/references.md#r010), [R011](docs/terminology/references.md#r011), [R021](docs/terminology/references.md#r021) |
| install set | A package directory. `minimal` contains the general and AI groups. `additional` contains optional skills. Invocation depends on each skill's description and settings. | [R016](docs/terminology/references.md#r016), [R021](docs/terminology/references.md#r021) |
| role | Codex's noun for a named subagent configuration: the `[agents.<name>]` table and the role files under `agents/`. Use it in Codex-specific text. | [R004](docs/terminology/references.md#r004) |
| coordinator, child session | A lead session in a standing role that routes work to separate child sessions and subagents and checks their results. A child session is a separate session the user can open and steer; a subagent returns within the lead's turn. | [R013](docs/terminology/references.md#r013), [R022](docs/terminology/references.md#r022) |
| item, sample | In eval result analysis, an item is one scored case and a sample is one graded answer to it. Inspect calls the item a `Sample` and repetitions epochs; this pack's design and audit skills say case and repetition. | [R018](docs/terminology/references.md#r018), [R019](docs/terminology/references.md#r019), [R020](docs/terminology/references.md#r020) |

## Scope of reframing

[Reframing](skills/additional/reframe-task/) uses field concepts to express a clearer question, following [pstack's usage](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/reframe/SKILL.md). A [project field guide](skills/additional/reframe-task/SKILL.md#project-knowledge) connects everyday questions to concepts, evidence, and decisions that later work can reuse. It can link to an existing glossary while the [terminology skill](skills/additional/terminology/) handles which names the project adopts.

## Index

- [Detailed terms](docs/terminology/terms.md)
- [Anti-patterns](docs/terminology/anti-patterns.md)
- [References](docs/terminology/references.md)

## Integration references

- [ZCode API keys](skills/additional/zcode-cli/references/cli-contract.md#supplied-api-keys) cover provider profiles, authentication and quota differences.
- [ZCode model selection](skills/additional/zcode-cli/references/cli-contract.md#model-selection) explains how to verify the provider, model ID and reasoning level.
- [ZCode permissions and results](skills/additional/zcode-cli/references/cli-contract.md#permissions-and-results) cover full access, explicit restrictions and completion checks.
