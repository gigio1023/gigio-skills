---
name: skill-builder
description: >
  Create, revise or audit agent skill packages and their invocation settings for Claude Code, the Claude API and Codex. Use for "make this a skill", "audit my skills", "fix skill discovery", "이거 스킬로 만들어줘", "스킬 점검해줘", "스킬이 안 불려". NOT for installing packages (install-skill-pack) or editing a standalone prompt (prompting-guide).
disable-model-invocation: true
---

# Skill Builder

Identify the result, the intended caller, the target harness and the requested scope. An audit returns findings. For a change, edit the owning source and affected references together. Check [repository sources and deployed copies](references/local-skill-layout.md) before editing a local installation.

## Evidence and scope

Start with a working artifact, an explicit preference, a documented contract or a correction. When using session history or completed work, follow [workflow extraction](references/workflow-extraction.md). Count a request copied into three delegated sessions once. Repeated agent notes alone do not establish a preference.

Choose the smallest change that addresses the cause. Improve an existing skill that owns the outcome. Create one for a distinct task a caller needs to find. A project rule belongs in project instructions, a service operation in its tool, and a mandatory check in an enforceable hook. Preserve the judgment the caller needs when the usual procedure fails.

## Invocation and execution

Put the distinguishing trigger and deliverable first in the description. Include a nearby exclusion where real requests overlap. Keep the decision, evidence needed, authority boundary, fallback and completion condition in SKILL.md. Link optional references at the decision where they matter. Resolve resources from the package, document dependencies and side effects, and store changing user data outside it. For multiple hosts, check [cross-harness authoring](references/cross-harness.md).

Separate two kinds of evaluation input. A missed selection needs the original task without the skill name, a close request that should select something else, and evidence that the skill was available for implicit invocation. A correction after confirmed loading needs the original inputs, the observed output and the specific decision the user corrected. If loading is unknown, keep the cause open. For requested comparisons, use [Anthropic’s skill-creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator) when available. Keep trigger checks separate from comparisons of outputs with and without the skill. Use synthetic or authorized examples and keep evaluation records outside the package.

## Verification and publication

Run the following from this skill's directory (the wrapper prefers `uv` with `PyYAML==6.0.3` and falls back to system `python3` 3.10+ with PyYAML when `uv` is unavailable). The [validation contract](references/validation.md) covers the default portable check and the optional `--target claude-code`, `--target claude-api` and `--target codex` profiles.

```bash
bash scripts/validate_skill.sh <path-to-target-package>
```

Run changed scripts and templates on real or fixed inputs, including failure paths. After changing the validator, run `bash scripts/smoke_test.sh`. Static checks establish package structure. Use observed task outcomes or requested model trials to assess behavior.

Before publishing, review the full [publication scope](references/workflow-extraction.md#keep-confidential-work-out-of-public-packages), including untracked resources, commit identities, history and attachments. Permission to inspect private material does not authorize disclosure. Build new synthetic examples around the decision. Renaming people or projects can leave a case identifiable.

Report what changed, the evidence behind it, what ran and any unverified behavior.
