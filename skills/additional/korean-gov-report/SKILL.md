---
name: korean-gov-report
description: >
  Write a Korean government-style briefing report (개조식 보고서: title box, 요약 box,
  Ⅰ Ⅱ sections, □ - ⇒ ※ bullet hierarchy, grid tables, 붙임) and build it as an A4 PDF
  from the bundled HTML template. Use only on request, such as "정부 보고서 양식으로 써줘",
  "개조식 보고서 PDF로 만들어줘", "공문서 스타일로 정리해줘", "write this up as a Korean
  government-style report". NOT for interpreting measurements (results-report), prose
  editing alone (copydesk) or a Notion page (write-notion).
---

# Korean Government-Style Report

Produce a short Korean briefing report in the layout of a Korean ministry report and deliver it as a PDF. The format works because a reader can take the conclusion from the summary box, scan one bullet level for the argument, and find evidence in the attachments. Open this skill only when the user asks for this format; findings and decisions otherwise stay in the conversation.

## Settle the content first

The layout cannot rescue an unclear report. Before touching the template, write down the conclusion in two or three sentences, the three to six points that carry it, and the decisions the reader must make. If the conclusion is not known yet, finish the analysis first. Follow the user's writing profile and project terminology rules where they exist; they take precedence over this skill.

Write the body in Markdown first when the report is long or will be kept beside its evidence. The Markdown copy may carry file paths, commit identifiers and other lookup detail. The PDF body carries none of them: it names things the way the reader would and moves the evidence to an attachment.

## Write the report

Copy `assets/template.html` next to where the PDF should live and replace its sample body. Keep the `<style>` block unchanged unless the user asks for a different look. [Components](references/components.md) lists each block with its markup and when to use it. [Writing rules](references/writing-rules.md) covers sentence form, the bullet hierarchy, tables and labels.

Three rules decide most of the quality:

- The summary box states the conclusion, in three to six bullets, and reads alone. Background and method belong in section Ⅰ.
- One □ bullet carries one point. Detail goes under it with `-`, a consequence with `⇒`, a condition or basis with `※`. A reader who reads only the □ lines should still follow the argument.
- Every label is a term the reader's field already uses or a plain noun for the thing itself. Section headings, table captions, column headers, row labels and bracketed lead-ins such as `(현황)` are all labels. A label that only makes sense after reading the author's reasoning is a coined label; rename it. See the examples in the writing rules.

Keep the body to about six pages and move reference tables and sources to 붙임. A proposal is written as a proposal, and open decisions are gathered as questions in one boxed section near the end.

## Build and inspect

Run from this skill's directory. The script needs Chrome, Chromium or Edge, the PyMuPDF package and, on Linux, an installed Korean font; it exits 2 and names the missing dependency instead of installing anything.

```bash
python3 scripts/build_pdf.py <path-to-report.html> [--fonts <font-directory>]
```

It writes the PDF beside the HTML, adds `- n -` page numbers, renders preview sheets into `<name>-preview/`, and prints the embedded fonts and the first and last line and the filled share of every page. The package ships no fonts: the template uses Hancom government fonts when installed, then free fonts such as Noto Serif KR, then the OS's own Korean fonts. [Fonts](references/fonts.md) lists them for macOS, Windows and Linux and how to install free ones. `--fonts` links a directory holding `KoPubBatang-Regular.ttf` and `KoPubBatang-Bold.ttf` as `fonts/` beside the HTML. Ask before installing or downloading a font, and say which body font the PDF ended up using.

Open every preview sheet. Fix these before delivering:

- a section heading or table caption left at the bottom of a page, away from its content
- a table row or a box cut across pages
- a page that is mostly empty because a block was pushed to the next page; shorten the text above or let a long table split by removing its `keep` wrapper
- a title that wraps to a single trailing word; shorten the title or use `<h1 class="tight">`
- a table whose first column wraps on every row; widen it with an inline `style="width:..%"` or shorten the labels

## Check the labels and terms

```bash
python3 scripts/list_labels.py <path-to-report.html>
python3 scripts/list_labels.py <path-to-report.html> --text
```

The first form lists every label by kind. Read the list on its own, without the report open, and rename any label that fails the test above. The second form prints the tag-stripped text; run the project's terminology or banned-phrase lint on it when the project has one.

## Deliver

Send the PDF itself, not the HTML or Markdown, unless the user asked for those. In the message, give the conclusion in a few lines, what is not verified, and the file path. Do not post or share the report anywhere without the user's explicit request.
