---
name: korean-gov-report
description: >
  Write a Korean government-style briefing report (개조식 보고서: title box, 요약 box,
  Ⅰ Ⅱ sections, □ - ⇒ ※ bullet hierarchy, grid tables, ruled-box diagrams, one-hue charts, 붙임) from the bundled HTML template
  and deliver it as an A4 PDF, an HTML file or a Claude artifact, as the user chooses. Use only
  on request, such as "정부 보고서 양식으로 써줘",
  "개조식 보고서 PDF로 만들어줘", "공문서 스타일로 정리해줘", "write this up as a Korean
  government-style report". NOT for interpreting measurements (results-report), prose
  editing alone (clear-writing) or a Notion page (write-notion).
disable-model-invocation: true
---

# Korean Government-Style Report

Produce a short Korean briefing report in the layout of a Korean ministry report and deliver it as an A4 PDF, an HTML file or a Claude artifact. The format works because a reader can take the conclusion from the summary box, scan one bullet level for the argument, and find evidence in the attachments. Open this skill only when the user asks for this format; findings and decisions otherwise stay in the conversation.

## Settle the content first

The layout cannot rescue an unclear report. Before touching the template, write down the conclusion in two or three sentences, the three to six points that carry it, and the decisions the reader must make. If the conclusion is not known yet, finish the analysis first. Follow the user's writing profile and project terminology rules where they exist; they take precedence over this skill.

Write the body in Markdown first when the report is long or will be kept beside its evidence. The Markdown copy may carry file paths, commit identifiers and other lookup detail. The report body carries none of them: it names things the way the reader would and moves the evidence to an attachment.

## Choose the output

Ask the user which form they want unless the request already names one, and offer only what the host can do. Use the host's question tool when it has one; when no one can be asked, make the PDF.

| Form | Suits | Made by |
|---|---|---|
| A4 PDF | printing, attaching, sending | `build_pdf.py` |
| HTML file | reading alone in a browser | the report HTML itself |
| Claude artifact | a private page on claude.ai, opened from any device | the host's artifact publishing tool, only where it has one |

All three come from the same HTML file, so another form later needs no rewrite. On screen the template shows the report as one A4-wide sheet, without page breaks or page numbers, and narrows to the phone width.

## Write the report

Copy `assets/template.html` next to where the PDF should live and replace its sample body. Keep the `<style>` block unchanged unless the user asks for a different look. [Components](references/components.md) lists each block with its markup and when to use it. [Writing rules](references/writing-rules.md) covers sentence form, the bullet hierarchy, tables and labels.

Add a figure where a reader would otherwise have to rebuild a sequence, a structure or a comparison of numbers from bullets: a procedure diagram, a 현행 and 개선 pair, or a data chart. [Figures](references/figures.md) covers the choice of form, the ruled-box diagram markup and `scripts/make_chart.py`, which writes a one-hue SVG chart from a small JSON file. Figures follow the same look as the tables; do not bring in another chart style, colour palette or icon set.

Three rules decide most of the quality:

- The summary box states the conclusion, in three to six bullets, and reads alone. Background and method belong in section Ⅰ.
- One □ bullet carries one point. Detail goes under it with `-`, a consequence with `⇒`, a condition or basis with `※`. A reader who reads only the □ lines should still follow the argument.
- Every label is a term the reader's field already uses or a plain noun for the thing itself. Section headings, table captions, column headers, row labels and bracketed lead-ins such as `(현황)` are all labels. A label that only makes sense after reading the author's reasoning is a coined label; rename it. See the examples in the writing rules.

Keep the body to about six pages and move reference tables and sources to 붙임. A proposal is written as a proposal, and open decisions are gathered as questions in one boxed section near the end.

## Build and inspect the PDF

For an HTML file or an artifact, skip to the next section; where the host can open pages, look at the report at desktop and phone width instead.

Run from this skill's directory with `uv run --no-project` (fall back to system `python3`, or `py` on Windows, when `uv` is unavailable). The PDF builder needs Chrome, Chromium or Edge, PyMuPDF (`uv run --no-project scripts/build_pdf.py` loads it automatically via inline metadata) and, on Linux, an installed Korean font; it exits 2 and names the missing dependency when unavailable.

```bash
uv run --no-project scripts/build_pdf.py <path-to-report.html> [--fonts <font-directory>]
```

It writes the PDF beside the HTML, adds `- n -` page numbers, renders preview sheets into `<name>-preview/`, and prints the embedded fonts and the first and last line and the filled share of every page. The package ships no fonts: the template uses Hancom government fonts when installed, then free fonts such as Noto Serif KR, then the OS's own Korean fonts. [Fonts](references/fonts.md) lists them for macOS, Windows and Linux and how to install free ones. `--fonts` links a directory holding `KoPubBatang-Regular.ttf` and `KoPubBatang-Bold.ttf` as `fonts/` beside the HTML. Ask before installing or downloading a font, and say which body font the PDF ended up using.

Open every preview sheet. Fix these before delivering:

- a section heading or table caption left at the bottom of a page, away from its content
- a table row or a box cut across pages
- a page that is mostly empty because a block was pushed to the next page; shorten the text above or let a long table split by removing its `keep` wrapper
- a title that wraps to a single trailing word; shorten the title or use `<h1 class="tight">`
- a table whose first column wraps on every row; widen it with an inline `style="width:..%"` or shorten the labels
- a figure whose box headings wrap or whose boxes differ much in height; shorten the text or widen a box with `st w`
- a chart whose value labels or category labels overlap; pass a larger `height`, shorter labels or `"type": "hbar"` in the chart's JSON

## Check the labels and terms

```bash
uv run --no-project python scripts/list_labels.py <path-to-report.html>
uv run --no-project python scripts/list_labels.py <path-to-report.html> --text
```

The first form lists every label by kind. Read the list on its own, without the report open, and rename any label that fails the test above. The second form prints the tag-stripped text; run the project's terminology or banned-phrase lint on it when the project has one.

## Publish an artifact

Follow the host's own rules for pages and read its guide before the first publish. An artifact is one self-contained document: `fonts/` does not travel with it, so add the web font line from [Fonts](references/fonts.md) to the `<head>`, and add any metadata the host requires. Publish privately and give the user the link; who else can see it stays the user's choice.

## Deliver

Send what the user chose: the PDF, the HTML file path, or the artifact link. In the message, give the conclusion in a few lines and what is not verified. Do not post or share the report anywhere without the user's explicit request.
