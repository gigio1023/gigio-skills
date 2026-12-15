# Writing Rules

These rules cover what is specific to this format. The user's own writing profile and the project's terminology rules come first where they exist.

## Contents

- [Sentence form](#sentence-form)
- [What the body leaves out](#what-the-body-leaves-out)
- [Labels](#labels)
- [Tables](#tables)
- [Claims and their basis](#claims-and-their-basis)
- [Decisions](#decisions)

## Sentence form

Write 개조식: each line is a clause that ends in a noun or a nominal ending such as "~함", "~임", "~됨". Keep the subject and the object; a line that drops them to look terse makes the reader guess. A line states one thing. When two facts are joined by a cause, keep them in one line with the connective; when they are parallel, split them into two `-` lines.

State a thing directly. Do not set up a claim by denying another one first, and do not announce what a section is about to say. Numbers carry units and the period or sample they describe.

The summary box is written last. Each bullet is a conclusion or a proposal, with the figure that supports it when there is one.

## What the body leaves out

The report stands alone in every form. It does not mention the conversation, the investigation steps, earlier drafts or who asked for it. It carries no commit hashes, file paths, ticket numbers or internal aliases for experiments and components; those go to an attachment when the reader may need to look something up, and are otherwise left to the Markdown copy. Name a component by what it does, then give its identifier once in `code` if the reader will meet that identifier elsewhere.

## Labels

A label is any short text that names a slot: a section heading, a table caption, a column header, a row label, a bracketed lead-in. Readers scan labels before they read anything else, so a label must be understood cold.

Use the term the reader's field already uses for the thing, in its established language. Where no standard term exists, use a plain noun for the thing itself. Do not label a slot with the category the author invented while analysing.

| Coined label | Why it fails | Rename to |
|---|---|---|
| 동사: 탐지 | "동사" is the author's grammatical slot, not something in the subject matter | 활동: detection |
| 찾는 단위 | describes the author's question, not the thing | 대상 |
| 일의 위치 | vague spatial metaphor for a process stage | 수행 단계 |
| 1차 안, B안 | internal alias | the option's content: 저장 시점 전체 검사 |
| 기타 사항 | names nothing | split the row, or name what the items share |

The test: read the label list from `scripts/list_labels.py` without the report. Each label should tell a colleague from the same field what the row, column or section holds. If a label needs the surrounding paragraph to be understood, rename it.

Use one name for one thing through the whole report, including attachments. Bracketed lead-ins are plain nouns such as (현황), (원인), (제안), (조건), (일정); use the same lead-in for the same kind of line.

## Tables

Use a table when items share the same attributes. Use bullets when they do not. Column headers name the attribute; row labels name the item. A cell is a value, an identifier or a phrase of about one line. When a cell wants a second sentence, move the reasoning into a bullet under the table.

Order rows by what the reader needs first: the recommended option, the largest figure, or the sequence of work. Highlight at most one row and say in the caption what the highlight means.

## Claims and their basis

A proposal stays a proposal and an estimate stays an estimate, marked where the reader meets it: "~로 추정됨", "제안". Put the basis or the limiting condition of a measured claim in a `※` note directly under it, stated as what was confirmed and how, for example "2월 1일부터 28일까지의 예약 기록을 집계함". Do not scatter disclaimers through the text, and do not attach people's names to internal evidence.

Quote a source's own words only where the wording matters, and keep the quotation short. A synthesis that the sources do not state is marked as the report's own.

## Decisions

Gather every open decision in one boxed section near the end, each phrased as a question the reader can answer, with the realistic options listed under it. Do not present an option the team has not chosen as decided, in the heading or in the body.
