---
name: terminology
description: >
  Resolve conflicting names or curate a project's glossary for "which term should we adopt", "update the glossary", "용어 충돌 정리해줘" or "표준 명칭을 정해줘", NOT for routine lookup, clear-writing editing or literature-research.
---

# Terminology

A project glossary answers three questions per concept: which name the project uses, what it means here, and what others call it. It is a short lookup table, not a writing guide. Terms stay in the field's standard language, usually English; meanings are written in the reader's language.

Routine lookup belongs to the project instructions. Locate the project’s authoritative glossary, such as `GLOSSARY.md` or `terminology.md`, before proposing edits. Reuse its format, links and reference scheme. Never create a competing glossary. If the question asks only whether two terms coincide, explain the answer from the glossary, schema and code without writing.

For example, before merging “user” with “account”, check whether a user can hold two accounts. If so, describe the distinction and where it applies. Keep existing API identifiers, direct quotations and historical data labels unchanged even when the project adopts a preferred term.

## When to curate

Curate only when the current task needs the name and one of these holds:

- The glossary has no row for it and the name is in doubt: you see competing names, one name carrying different meanings, or no established name at all.
- The project uses a name with a local meaning that differs from the field's.
- A recorded entry looks wrong or stale.
- A local name has no recorded confirmation.
- The user corrects or bans a wording, or asks to add, check, change, or prune entries.

When none holds, mention a suspected gap in one line and keep working with the plain description. In a read-only task, curation returns the proposed row instead of writing it.

## Inclusion test

A concept gets a row only when at least one of these holds:

- Names compete, or one name carries different meanings across industry projects, papers, or competitor products.
- A company or local meaning differs from the field's meaning.
- The user made an explicit wording decision, such as banning a word.

Undisputed field terms stay out even when the project uses them constantly. Sentence patterns, "do not write X" advice, and project explanations are not rows.

## Survey and decision

1. Start from what lookup found. A correct entry needs no work. A wrong or stale one is updated in place and keeps its reference ID.
2. Compare the sources that distinguish the competing meanings. For a paper, inspect the actual definition in the original text and cite its location. [Naming survey](references/naming-survey.md) says which sources count and how to settle a split.
3. Adopt one name in its established spelling. When no established name exists, describe the thing plainly and mark the row unresolved instead of coining one.
4. Confirm local names with the user before recording them, as in [local names](references/local-names.md).
5. When authorized, update the existing glossary with the scope, exceptions and supporting source. Use [records and layout](references/records-and-layout.md) only if the project has no convention.

## Entry format

| Term | Meaning | Elsewhere called | Reference |
| --- | --- | --- | --- |
| subagent definition | The configured record that fixes a subagent's model, tools, and instructions | Codex: role; Claude Agent SDK: `AgentDefinition` | R002, R004 |

Meaning is one line. Elsewhere called lists `source: name` pairs, including names the project did not adopt. A one-line caveat goes under the table only where misuse actually recurs. Local names and wording decisions have their own tables.

## Scope of changes

Write records in the project being worked on. After adopting or changing a name, update the documents the current task already edits and list other affected documents rather than sweeping the repository. Quotations, code identifiers, APIs, and data labels keep their original form.

## Project instructions

Only if the user requests project setup, link the actual glossary path from the relevant instructions. Direct ordinary lookups to that document. Reserve this skill for a contested name, a wording decision or requested curation. Never copy a second list into the instructions.

## Finish

After curation, check that every new or changed row cites a reference record that exists and that the root index reaches every topic file. Report adopted or changed names, rows left unresolved, and local names still waiting for the user.
