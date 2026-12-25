# Cold reader check

Use this check when someone will rely on a document without its writer, such as a proposal, delivery brief, design, guide, handoff or substantial issue or pull request. For a short message or a local correction, reread the passage in context.

## Preparation

Privately note the reader's role, the [document form](document-forms.md), the reader's first question, the intended answer or action and any condition that changes it. An evaluation depends on the comparison conditions, minutes on what was decided or deferred, and operating instructions on the first safe action.

Reuse feedback that already covers this question. When an independent review is authorized, give a reader unfamiliar with the work only the intended role and the document contents. Share only what the reader may see. Providing a workspace path would let the reader fill gaps from neighboring files. Withhold the conversation, source notes, author’s intent and expected answers.

If you review your own draft, pause after each paragraph and use only the text so far. Note terms, references and steps that assume knowledge the document has yet to supply. The writer already knows the answer, so identify this as a self-review when reporting the check.

## Reader prompt

```text
You are [READER ROLE]. You have to use the document below without help from the writer. Do not open other files or links. Use only the link text and surrounding explanation.

1. Read the first screen. State the document's main claim in one sentence; if you cannot, say so, because that is the first problem. In two or three sentences, say who the document is for, what it tells you and what you need to do or decide. Distinguish a decision, a proposal and an observation. For an index, say where you would find the item you need.
2. Read to the end. Mark the first place you have to guess. List every phrase that refers to an event, dataset, tool or step you were never told about, and say what you think it means. For each consequential guess, give the location, your guess, what would change if you were wrong and where you eventually found the answer, if anywhere.
3. If you would normally go straight to a table or procedure, start there and check whether you reach the same answer. When relevant, try using just the contents or a figure on its own.
4. Rank problems by consequence. Skip style preferences and choices deliberately left to your judgment. If nothing important remains, say so.

[DOCUMENT CONTENTS]
```

## Comparison with the intended reading

Compare the reader's account with your private note. If they mistake a proposal for a decision, name another audience or miss an action, find the passage that prompted that reading and fix it there. A correct guess can still expose an ambiguity.

| What happened | Revision |
| --- | --- |
| The answer appeared later | Move the necessary premise to first use. Leave the supporting explanation in place. |
| Only the discussion or source contained the answer | Verify the source and date, then supply the fact where the reader needed it. |
| The reader guessed correctly but another reading was plausible | Clarify when a different reading would change the interpretation or action. |
| A minor editorial choice resolves it | Make the choice and identify any consequential assumption or proposed default at handover. |
| Only the user can decide | Ask the material questions together, most consequential first. Continue other work and incorporate the answers. |
| The text is clear or the choice intentionally open | Leave it alone. |

Try the original question again where the text changed. For a procedure with exceptions, check an ordinary case and an exception. Compare roles, numbers and conditions with the source. Keep intent notes and review records out of the finished document.

Focus another reading on changes to purpose or structure. One reader gives one observation. A consequential decision may warrant a second independent reading when authorized. Report exactly what was available, especially if you saw only excerpts or captions.

## Example

“Your order will arrive by Friday” appears well before “Only for express orders paid by noon on Wednesday.” A reader could promise Friday delivery for standard orders. The revised opening is “Express orders paid by noon on Wednesday will arrive by Friday.” Give a date for standard delivery only if the source supplies one.

## Sources

The three-way sort of the reader's questions adapts the builder check in the `brainstorming` skill of [obra/superpowers](https://github.com/obra/superpowers/tree/22f0b463e7a5e579904dd6211a520321035526f7/skills/brainstorming), read on 2026-11-04. Passing contents instead of a path, keeping the writer's intent from the reader, and treating a mismatch as a document defect adapt the `shower` skill in [LilMGenius/paperthin](https://github.com/LilMGenius/paperthin). The fresh-context reader test follows the Reader Testing step of Anthropic's `doc-coauthoring` skill ([anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/doc-coauthoring), read at commit `ca45fc4` on 2026-10-28).
