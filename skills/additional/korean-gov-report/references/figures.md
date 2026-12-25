# Figures

A figure in this format looks like the tables around it: black rules, a navy header band, gothic type at about the table's size, one hue. Ministry reports use figures sparingly, for the few things bullets carry badly. This page covers when to add one, which form to use, and the conventions for a diagram and a data chart.

## Contents

- [When a figure earns its place](#when-a-figure-earns-its-place)
- [Choosing the form](#choosing-the-form)
- [Caption, unit and source](#caption-unit-and-source)
- [Diagrams](#diagrams)
- [Data charts](#data-charts)
- [Checks](#checks)

## When a figure earns its place

Add a figure when the reader would otherwise rebuild it in their head: the order of steps in a procedure, how one input becomes several outputs, what changes between the current and the proposed state, or how a handful of numbers compare. A report for a reader with no background usually needs one figure of the overall structure near the top and one of the procedure the reader will follow. Do not add a figure that restates a table, decorates a section or shows a single number. Two or three figures in a six-page body is typical.

The bullets above or below a figure state its point. The figure does not replace them, and a reader who skips it still follows the argument.

## Choosing the form

| The reader needs to see | Form |
|---|---|
| steps in order, with what each step takes or produces | `div.flow` with a `div.to` arrow between boxes |
| current state and proposed state | `div.flow` with two boxes, headed 현행 and 개선, the second marked `st hl` |
| parts of one thing side by side | `div.flow` without arrows |
| how a few categories compare on one measure | bar chart; horizontal bars when labels are long or there are more than eight categories |
| change over ordered periods | line chart |
| exact values the reader will look up | a table, not a chart |

Pie charts and stacked bars are left out on purpose: a table or plain bars read faster at report size.

## Caption, unit and source

The caption sits above the figure, centered, inside angle brackets: `< 적용 절차 >`. It names what the figure shows as a noun phrase and, when one mark is highlighted, says what the highlight means. The unit goes at the top right as `(단위: 건)`, once, in place of axis titles. The source or a note goes below at the left and starts with `* 자료:` or `* 주:`. Number figures only when the text refers to them from another page; a figure that sits under the bullet it supports needs no number.

These placements follow what Korean ministry reports and press releases commonly do. They are a convention of the format, not a published rule.

## Diagrams

Build a diagram from the `div.flow` blocks in [Components](components.md#figures). Keep to these limits so it stays readable at A4 body width:

- Three to five boxes in a row. A sixth box means the procedure should be grouped or split into two figures.
- A header band of at most eight Korean characters or two English words, and a body of at most three short lines. Longer content belongs in the bullets.
- One highlighted box or item per figure.
- Text in a diagram follows the same label rules as table headers: established terms, no coined names, no aliases.
- No icons, clip art, drop shadows, gradients, rounded cards or additional colours. Meaning is carried by position, the arrow and the header band.

Put real values from the report's own example in the boxes when the figure explains a structure. A structure drawn with placeholders teaches less than the same structure filled with one real case.

## Data charts

Write the data to a JSON file and run the script; paste its output inside a `div.fig`, under the caption and unit.

```bash
uv run --no-project python scripts/make_chart.py chart.json > chart.svg   # fallback: python3
```

```json
{
  "type": "bar",
  "label": "예약 유형별 중복 발생률",
  "categories": ["단건 예약", "반복 예약의 신규 등록", "반복 예약의 일정 변경"],
  "series": [{"values": [0.1, 0.5, 21.2]}],
  "highlight": ["반복 예약의 일정 변경"],
  "decimals": 1,
  "height": 190
}
```

`type` is `bar`, `hbar` or `line`. The plot area is framed, bars are outlined, and chart text is about 10.5pt at A4 width, as in charts pasted into ministry reports. Up to three series are drawn in stepped shades of one hue with a legend in a ruled box at the top right. `groups` brackets runs of categories under a bar chart, for example the first twelve and the last thirteen. The script's docstring lists every key.

The script applies the chart rules of the Statistics Korea training text 『통계보고서 작성』, which restates the agency's 2007 release manual, on pages 89 to 91:

- no three-dimensional charts and no overlapping bars
- one colour per chart, with stepped shades to tell series apart
- bars start at zero
- marks carry labels, and numbers are rounded to what the reader can compare, about two significant digits for large values

The same text asks for a callout line where a mark needs interpretation. In this format that goes in the caption or in the `* 주:` line. Round the values in the JSON file yourself; the script prints what it is given at the stated `decimals`.

Order categories by what the reader needs: by size for a ranking, by time or sequence when the order means something. Highlight at most the one or two bars the text talks about.

## Checks

Open the preview sheets and look at every figure at page size.

- Header bands fit on one line and boxes in a row are of similar height.
- No value label overlaps another label, a bar or the axis.
- The caption can be understood without the surrounding bullets, and the unit is stated when the figure shows numbers.
- Every number in a figure matches the table or text it comes from.
- `scripts/list_labels.py` lists figure captions and box headings; read them with the other labels.
