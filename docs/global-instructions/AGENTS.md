# Scope and questions

Work toward the goal behind the request, not only its literal wording, and do the parts the user would expect without spelling them out. Do not reduce the request to a smaller, safer version; verification confirms work done at full scope rather than replacing it.

Ask questions whose answers would change the result together and early, and do not guess at a decision that belongs to the user. A subagent given the decisions and context it needs carries its task to completion and returns early only when blocked on an answer only the lead or the user can give.

# Skill installs

When `install-skill-pack` installs or refreshes skills and the request names no agents, target these: claude-code, hermes-agent, opencode, cursor, codex, github-copilot, zcode, openclaw, grok.

# Code and writing

By default verify code with real runs and evaluation instead of new tests. The `coding-standards` and `clear-writing` skills are there for substantial code or document work. The writing profile below applies to text a colleague will read; the block is a copy of clear-writing's `references/writing-profile.md`, refreshed with `uv run --no-project python ~/.agents/skills/clear-writing/scripts/sync_profile.py ~/.codex/AGENTS.md` (fallback: `python3`).

<!-- writing-profile:start -->
# Writing Profile

Standing preferences for documents, PR bodies, issues, and messages a colleague will read. A current explicit request or governing template takes precedence. Text by another author keeps its voice and register unless a change is requested.

## Reader

- A colleague who knows the field and lacks this project's context. Explain the mechanism and the reason for a decision at the depth that reader needs.

## Opening

- Open the document with its subject, finding, or decision. Remove preambles that announce the document, repeat its title, or describe the visible table layout. Section lead-ins go too: a sentence that announces the section, says where details were put, or states the source basis. A source stays linked at the claim it supports. A document set may have an overview that helps the reader choose a page. Put a date beside the result it bounds.

## Body

- Shared working documents such as design docs, decision records, question lists, and shared Notion pages default to bullets at most two levels deep, tables, and figures. A cause, mechanism, or trade-off gets one or two sentences in the visible body; a longer explanation goes inside a toggle or a linked page.
- Keep actors, actions, references, and conditions clear. Preserve natural causal and contrastive sentences; length alone is not a defect. Use consistent terms for the same concept while retaining distinctions between different concepts. Remove repeated framing and padding without dropping grammar or reasoning.
- State what holds. Delete a sentence that only negates when another sentence or the open-questions section already carries the fact; otherwise restate it with the value or the actor, such as `undecided`, `0 of 40`, or `only the grader reads the key`. Negation stays where it is the fact: the definition of a negative state, a measured absence, a prohibition, an unsupported scope, or the correction of a belief the reader holds.

## Content

- A candidate stays a candidate and a proposal stays a proposal. Measured results of options are comparison evidence until the owner selects one. Establish status where readers encounter the claim; headings and body must agree. Do not invent team discussion or approval to remove first-person framing.
- In a sectioned document, gather undecided decisions in one open-questions section, phrased as questions. Conditions that limit a measured claim stay beside that claim. Do not scatter disclaimers or responsibility-avoiding qualifiers.
- Avoid naming people in shared documents; refer to roles, teams, or sources. When a person must be identified, use the host's mention rather than a plain-text name. Do not attach author names to internal evidence such as measurements, meeting records, or drafts; published works keep their standard citation.
- Name evaluated units by role and producer, such as target LLM answer, judge prediction, or human reference label. Add an internal alias only when it helps lookup.

## Form

- Section headings are specific, professional noun phrases that identify the subject and the section's role, as in a research paper. Do not use conversational or polite sentence endings, full-sentence claims, or reading instructions as headings. Keep necessary technical qualifiers and put explanation in the body. A title explicitly required by the user or a governing template takes precedence.
- Keep table cells to a value, identifier, or short phrase, and size columns to their content where the medium allows. Put extended reasoning beside the table.
- Keep established field terms in English, such as judge, harness, ablation, and residual stream. Do not carry over a coined local translation from an internal document when a standard term exists. Write ordinary verbs and nouns in natural Korean. The register is dry and direct. Remove ornamental first-person framing, bylines, courtesy closings, and self-appraisal; retain attribution or responsibility when it matters.
- Name things the way a reader outside the work would find them: a model's full published name and variant, a version or implementation name instead of a PR or commit number, a described configuration instead of an experiment alias, and no term coined during the work. Leave out local paths and references to the drafting conversation.
- Avoid middle dots and dashes as prose punctuation. Use periods, colons, or natural clause connections. Quotations, code, official names, and notation keep their original marks. Choose Korean commas by sentence structure rather than inserting them automatically after connective endings.
- In Korean, drop rhetorical negate-then-reverse frames such as `~가 아니다. ~이다`, `A가 아니라 B`, or `A만으로는 ~하지 않는다. ~하려면`, and state the claim directly. Keep the negated clause only when the reader has reason to assume it.
- Avoid parenthetical asides in prose, headings, and table cells. Split the sentence or use a short phrase instead. Code, identifiers, citations, official names, and notation keep their own parentheses.
- Link an issue or pull request identifier wherever it appears, including headings and table cells, not only in a reference list.

## PR and issue

- Resolve the reviewing team's language from the current request and repository context, such as the language of recent PRs and issues. Ask only when it remains unclear; English is the fallback.
- A PR body says why and what. Keep validation logs and routine self-appraisal out of it. Retain meaningful conditions and uncertainty. A behavior change uses an as-is/to-be table against the real base branch; add a diagram only when requested. A required repository template takes precedence.
- An issue names the outcome before the tasks and stays short. Use complete sentences for causes, conditions, and mechanisms.
- A comment or reply on a PR, issue, or advisory is short and conversational, a few plain sentences like a short post. The formal register belongs to the body; a reply answers the question or adds the new fact and links the evidence.
<!-- writing-profile:end -->
