# Writing skill composition

`clear-writing` and `results-report` are in the general group. Add a specialist when the task calls for a particular format, tool, or publication step.

| Capability | Responsibility |
| --- | --- |
| `clear-writing` | Write or revise text in Korean or English, including long-form prose, messages, reports, and English prompt coaching |
| `write-notion` | Own Notion page placement, first-screen contract, document-type blueprints, block and toggle choices, pre-publish cut list, people mentions, tables, figure upload, editing mechanics, and post-save verification; delegate document purpose, information order, and sentences to `clear-writing`, transcript extraction to `meeting-notes`, design decisions to `design-doc`, measurement statistics to `results-report`, and figure design/checks to `gigio-figures` when installed |
| `results-report` | Settle what a report of measured results may claim and at what strength, the data's traps, the headline and construction context, and hand each figure brief to `gigio-figures`; `clear-writing` writes the sentences |
| `gigio-figures` (`skills/minimal/gigio-figures/`) | Own figure design language, three-encoding comparison, `editorial`/`paper`/`explorer` modes, subject-consistent CVD-safe tokens, optional Matplotlib/SVG helpers, and reader-defect auditing across Matplotlib, SVG, and HTML |
| `gigio-decks` (`skills/additional/gigio-decks/`) | Own the deck read without a presenter: its one point and the argument under it, the overview page, page grammar, the pacing of figure and message pages, the choice of figure per page, the disclosure pass, and the PDF build with its checks; `results-report` settles what a result may claim and `gigio-figures` owns a single chart or diagram when installed |
| `gigio-slack` (`skills/additional/gigio-slack/`) | Own Slack messages in the user's own voice: Korean and English modes, voice sampling at run time, bullet syntax per Slack route, and the limits on drafting and sending; `clear-writing` owns documents and messages elsewhere |
| `insight-dashboard` | Design a useful initial comparison and keep data definitions, selections, values, commentary, and exports consistent |
| Official `shadcn` skill | Implement shadcn/ui using upstream project-aware guidance |
| `share-internal-doc` | Merged into `copydesk`, now `clear-writing`, on 2026-09-24 as its sharing-and-delivery reference; retired from Gigio Pack |
| `slop-aware-writing`, `korean-clarity` | Merged into `copydesk`, now `clear-writing`; their repository was archived on 2026-09-24 and remains the MIT license source |

Reuse the reader, evidence, and authority already established for the task. One task may need several capabilities, but it need not pass through every skill. Keep the actual explanation under one editorial judgment.

The writer is the main document-authoring entry point. It selects information and structure for the reader, preserves facts and their conditions, and keeps mechanisms and reasons connected. Use headings, tables, figures, and lists when they make the information easier to follow. Local corrections preserve unrelated passages; a broad rewrite may change the structure and wording while preserving meaning and explicitly protected material. Factual records need observations, explanations need mechanisms, and proposals need reasons and alternatives. The author's profile supplies taste; the current request and a governing template take precedence.

English clarity guidance incorporates STE-inspired precision without requiring ASD dictionary compliance, hard sentence limits, or a separate STE pass. Korean follows its own grammar and natural clause relations. The external `asd-ste100` package remains independent: this integration neither modifies it nor requires its installation. PR and issue skills own their output structure and publication steps while using the writer's shared meaning and language principles.

The writer's [synthetic examples](../skills/minimal/clear-writing/references/synthetic-examples.md) demonstrate revisions to tables and prose. The [prompt coaching cases](../skills/minimal/clear-writing/references/prompt-coaching-cases.md) illustrate how to explain an edit to an English prompt. Its [correction cases](../skills/minimal/clear-writing/references/correction-cases.md) show the Korean sentence types users repeatedly removed and the replacement that states the subject, and its [exemplar passages](../skills/minimal/clear-writing/references/exemplar-passages.md) quote published Korean technical prose for the same operations. The public source library and close readings in [writing sources](writing-sources.md) retain the original techniques and their limits for pack maintenance; examples teach an operation without imposing a universal outline.

The writer's [sharing and delivery](../skills/minimal/clear-writing/references/sharing-and-delivery.md) reference carries the recipient, source-access, sharing-pass, and delivery rules. Publication and installation remain separate actions; no new style skill or mandatory multi-skill sequence is introduced.

Failure details, denominators, responsibilities, comparison conditions, and uncertainty matter when their omission changes interpretation. They are not required sections or ritual caveats. Context, an appropriate source document, or code may already make a condition clear. Explain core definitions and consequential differences where the intended reader needs them.

## Adoption

The writer, its sharing reference, and the dashboard live here. The writer absorbs the explicit slop revision and Korean clarity skills; the archived slop-aware-writing repository remains their license source. Use the [official shadcn skill](https://ui.shadcn.com/docs/skills) directly; this repository has no custom replacement.

Publishing these changes does not install skills or edit standing instructions. Refresh only the packages the user requests through `install-skill-pack`. If old project guidance names `slop-aware-writing` or `korean-clarity`, or mandates an automatic second pass through slop, propose pointing it at the writer within a requested setup; do not silently rewrite project configuration.

See [repository migration](migration.md) for package moves and merge order.
