---
name: mermaid-diagrams
description: >
  Write or repair editable Mermaid source and check its rendering for requests such as "make a Mermaid sequence diagram", "fix the diagram in this README", "머메이드로 흐름도 그려줘", or "Mermaid 다이어그램이 깨져", NOT standalone image figures (gigio-figures) or comparisons in interactive dashboards (insight-dashboard).
---

# Editable Mermaid diagrams

Preserve the reader's question and the relationships needed to answer it. Return source when asked for a diagram and edit the named file when asked to update a document. Keep surrounding content intact.

## Diagram and destination

Choose a diagram for the task. A flowchart traces a decision, a sequence diagram orders calls, and a state diagram shows transitions. Use the [diagram catalog](references/diagram-catalog.md) for compact and detailed representations and the [official syntax guide](https://mermaid.js.org/intro/syntax-reference.html) for grammar.

Check the destination's renderer before depending on specialized syntax or a layout engine. When it is unknown, prefer ordinary nodes, quoted labels and explicit edges. Use [parser pitfalls](references/syntax-pitfalls.md) to diagnose broken labels, line breaks and configuration. Record the check date and observed renderer version as described in [renderer compatibility](references/renderer-compat.md).

Check the reading path at the destination width. Wide branches can overwhelm a narrow page. Split a dense diagram along meaningful boundaries and retain required nodes and edges. When color adds information, pair it with a label or line style and inspect node and edge contrast in the supported themes. See [color and style](references/color-and-style.md).

## Coverage and rendering

For Markdown, run both scripts from this skill's directory with a file path. They use the same [fence reader](scripts/mermaid_blocks.awk).

```bash
scripts/assess_mermaid_density.sh document.md
scripts/validate_mermaid_markdown.sh document.md
```

The render script uses a local executable selected by `MERMAID_CLI` or invokes a pinned CLI via `npx -y`, which can download packages and a browser. Use the latter only when permitted. Compare detected block counts with the source and verify every expected block has output. A density warning calls for visual inspection. A render failure, missing diagram or unsupported block leaves validation incomplete. Report its opening line.

Inspect the actual preview for clipping, crossings, literal escape characters, reading order and contrast. Distinguish syntax review, local rendering and destination preview. Report which were checked and any remaining uncertainty.
