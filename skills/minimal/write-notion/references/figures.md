# Figures for Notion pages

Pick the figure by the claim it makes, then borrow the form of one public figure that does that job well. Every figure shares one style so a page reads as one document. The sources were checked on 2026-11-30. [scripts/render_figures.py](../scripts/render_figures.py) draws one example of each kind with placeholder data and renders it to PNG.

## Form for each kind of figure

| Kind | Borrowed form | Script function |
| --- | --- | --- |
| Order or overlap of periods | Anthropic postmortem timeline | `timeline` |
| Key date and amount per item | Table figure with inline bars | `date_table` |
| Decision rule | Google Research in-scope and out-of-scope lists | `verdict` |
| Structure and flow | Anthropic multi-agent architecture | `architecture` |
| Run time and steps | Linear CI job-step waterfall | `waterfall` |
| Evaluation comparison | Gemini and Anthropic launch bars, one row per target | `comparison` |
| Before and after | Linear histogram, Google Research paired bars | `before_after` |

- **Order or overlap of periods**, after the timeline in Anthropic's [postmortem of three recent issues](https://www.anthropic.com/engineering/a-postmortem-of-three-recent-issues). Use it only when the sequence or the overlap is itself the claim, such as a cutover that must land before a review ends.
  - One lane per workstream, with the lane name at the left and one shared date axis at the bottom.
  - A dot for each event with its label above it. The event the page is about is larger, in the accent, with a dotted drop line to its date.
  - The lane the page is about is in the accent; other lanes are gray. A dashed segment marks planned time.
  - No legend: the event labels say what happened.
- **Key date and amount per item**, for claims such as "when did each kind first appear and how much of it came". A lane with dots and a line reads as continuous activity, and its labels land in a different place on every row, so each row has to be decoded on its own.
  - One row per item: its name with a gray second line, the key date as a large number, and the amount as a bar with its value at the end and a gray detail line under it.
  - Column names once in small gray text at the top and a hairline between rows.
  - The accent marks the one date or amount the page is about; other bars share one color.
- **Decision rule**, after the workflow figure in Google Research's [Agile Deliberation](https://research.google/blog/agile-deliberation-how-ai-helps-humans-define-the-gray-areas/).
  - One filled panel per case with its name on top.
  - Inside each panel, what counts sits on a pale green bar and what does not count on a pale red bar, with the row meaning written once at the left.
  - At most three cases and two outcomes per figure. Split a larger rule into figures or a table.
- **Structure and flow**, after the architecture figure in Anthropic's [multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system).
  - Each owner, such as a client, a service, or a team, is a large filled panel with no outline and its name at the top left.
  - Components are cards in one tint. The component the page is about is the only accent card.
  - Flow runs left to right from the actor. Arrows are thin and gray with open heads and a short noun label; a dashed arrow marks an optional or conditional path.
- **Run time and steps**, after the job-step waterfall in Linear's [CI rework post](https://linear.app/now/ci-bottleneck-reworked).
  - One row per step with its name at the left and its duration right-aligned in gray. Each bar starts where the previous step ended.
  - Two runs stack on the same time scale, each headed by its name and total. The run the page is about is in the accent.
- **Evaluation comparison**, after the evaluation bars in Google's [Gemini 3 launch](https://blog.google/products/gemini/gemini-3/) and Anthropic's [Claude Opus 4.5 launch](https://www.anthropic.com/news/claude-opus-4-5).
  - The system under evaluation is in the accent, its earlier version in a tint of the accent, and the two comparison systems in dark gray `#9aa3b2` and light gray `#d5dae2`.
  - With several targets, one row per target: its name, then a gray line with its kind and its denominator, such as "6 vulnerabilities". Horizontal bars, one per system in legend order, start at zero.
  - The value at each bar end is a percentage only, bold in the accent for the system under evaluation. The run count appears once at the top right, such as "mean of 3 runs"; only a bar with a different count carries a small tag, such as "2 runs". A system without runs shows "no runs" in its place.
  - No y-axis and no gridlines. Score, cost, and time are separate figures or small panels that share the row order, never one axis.
- **Before and after**, after the histogram in Linear's [CI rework post](https://linear.app/now/ci-bottleneck-reworked) and the paired bars in Google Research's [Agile Deliberation](https://research.google/blog/agile-deliberation-how-ai-helps-humans-define-the-gray-areas/).
  - After in the accent and before in gray, on one shared axis.
  - Paired horizontal bars when several metrics share one unit, with the after bar on top and the value at each bar end. An overlaid histogram when the claim is about one metric's distribution.
  - One key line at the top names the two series and states the unit and the good direction, such as "Minutes, lower is better".

## Shared style

- **Type.** Pretendard for Korean and Latin text, falling back to Noto Sans KR. Two text sizes and bold only for the key number or label. Tabular numerals.
- **Color.** A muted palette does not read at a glance. The subject of the page takes one vivid accent on white, such as `#2563eb`; an earlier version of it takes a tint of the accent. Comparison items take gray: one item in `#9aa3b2`, two items in `#9aa3b2` and `#d5dae2` so they stay distinct. Green and red appear only for a binary meaning, such as counts and does not count.
- **Fills instead of outlines.** Panels and cards are separated by fill color, spacing, and rounded corners. No border boxes, shadows, gradients, icons, or emoji.
- **Text in the figure.** Noun phrases only: names, values, axis units, and short arrow labels. No sentences and no title inside the image.
- **Caption.** One line of Notion text under the image states what the figure shows. It is the image caption in `![caption](file-upload://<id>)`.
- **One claim per figure.** Split anything more into separate figures or small panels that share order and scale.
- **Labels.** Label marks directly instead of using a legend. When a legend is unavoidable, it appears once, as one line at the top. Text stays horizontal; long names call for horizontal bars rather than rotated labels.
- **Numbers.** A bar carries one value, such as `67%`, never a fraction such as `12/18` beside it. Each denominator appears once: per row in its gray line, such as "6 vulnerabilities", or per figure at the top right, such as "mean of 3 runs".
- **Background and size.** An opaque white background baked into the image, so the figure reads as a card in Notion's dark mode; diagram panels sit on it as light gray `#f3f4f6` fills. A transparent PNG with dark text disappears there. Draw at 720 px wide, about Notion's content column, and export at 2x, 1440 px.

## Drawing and rendering

Draw each figure as an HTML page holding one inline SVG and render it to PNG with headless Chrome or Chromium at device scale 2. SVG places every label exactly, and the browser shapes Korean text with the installed fonts.

```bash
python3 scripts/render_figures.py --out <dir>                    # all seven examples, HTML and PNG
python3 scripts/render_figures.py --out <dir> --only comparison  # one figure
python3 scripts/render_figures.py --out <dir> --html-only        # HTML only, no browser needed
```

Copy the function for the figure's kind, replace the placeholder data and labels, and keep the shared tokens at the top of the script. The script finds Chrome on `PATH` or at the macOS application path, or takes its binary from the `CHROME` environment variable, and checks that each PNG is exactly twice the drawn size. One page renders by hand with the same flags:

```bash
chrome --headless=new --hide-scrollbars --window-size=720,<height> --force-device-scale-factor=2 --screenshot=figure.png file:///path/to/figure.html
```

Before uploading, open the PNG at about 700 px wide and read every label: nothing clipped, overlapping, or set in a fallback font. Upload it as [Notion Markdown behavior](notion-markdown.md#upload-a-file) describes, and render and upload again whenever a label or number changes.
