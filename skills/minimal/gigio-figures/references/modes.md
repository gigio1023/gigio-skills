# Modes, Tokens and Records

All mode defaults, colors, font stacks and destination widths live in [tokens.json](../assets/tokens.json). Pick one mode per document unless a specific figure demands `explorer`.

## Mode comparison

| Mode | Canvas | Font | Words | Default density note |
| --- | --- | --- | --- | --- |
| `editorial` | `#FAF9F5` warm paper (or `#FFFFFF`) | Sans (`Pretendard` / `Noto Sans CJK KR`) | Title, 1-line reading key and condition footer inside image | Note above 45 text elements |
| `dark` | `#141413` charcoal (`#1D1D1A` elevated) | Sans (`Pretendard` / `Noto Sans CJK KR`) | Title, 1-line reading key and condition footer inside image; inverted bright-mark entity tokens | Note above 45 text elements |
| `paper` | `#FFFFFF` white | Serif (`STIX Two Text` / `Times New Roman` / `Noto Serif CJK KR`) | Numbered caption on page; only data, labels and axes inside image (`viz_theme.paper_grid` + `pdf=True`; sets `pdf.fonttype: 42` and `ps.fonttype: 42`) | Note above 25 text elements |
| `explorer` | Inherits `editorial` | Sans | Interactive HTML grounded in recorded values; phone-ready at `390 px` | Card-area check stays a note |

## Subject-consistent color system

Keep chromatic marks in a low-glare editorial band (`OKLCH C <= 0.17` on large fills) and tie colors to subjects rather than single rows:

- **Primary entity hues:** `blue` (`#235796` light / `#6496DC` dark), `green` (`#2D8A68` mark, `#277A5C` text light / `#87CDAA` dark), `plum` (`#8C4A7E` light / `#C985BA` dark, always with direct text labels).
- **Accent:** terracotta `#B4532A` light (`#E58258` dark; wash `#F6E2D8` / `#3B231A`), reserved strictly for the focal finding, callout or dependency—never assigned as a generic entity hue.
- **CVD safety:** `blue`, `green` and `accent` keep pairwise OKLab distance `>= 8.0` under normal vision, protanopia, deuteranopia and tritanopia (Machado 2009, severity 1.0). `plum` requires direct labels because protan distance to `blue` is `4.4`.
- **Contrast (WCAG 2.1 + APCA):** text keeps WCAG 2.1 contrast `>= 4.5:1` (`>= 3.0:1` at `>= 24 px`) and APCA perceptual lightness contrast `|Lc| >= 45` (`>= 60` for body/label text, `< 30` fails as error) on both light and dark canvases; non-text marks keep `>= 3.0:1`.
- **Tabular numerals (`tabular-nums`):** aligned numeric columns in HTML/SVG tables and metric blocks use `font-variant-numeric: tabular-nums` (or monospace); `render.py` flags 3+ unaligned numeric cells with a `missing_tabular_nums` note.
- **Consistency across a document:** every figure in a delivery batch maps the same subject name to the same base hue (`tint` or matching dark-polarity hue allowed). `audit_figure.py deliver` fails if two figures swap colors for the same subject.

## Width and typography scale

Draw at final display width so shrinking never crushes labels. Values below are CSS px (`pt = px * 72 / 96` for Matplotlib at `css_px_per_in = 96`; `paper` multiplies text by `screen_scale: 1.2` for crisp legibility).

| Preset | Width | DPI | Title | Name | Value | Note | Floor |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `notion` | 720 px | 200 | 20 px | 14.5 px | 13.5 px | 13 px | 12 px |
| `phone` | 390 px | 200 | 20 px | 16 px | 15 px | 14 px | 13 px |
| `a4` | 605 px | 300 | 16 px | 12.7 px | 12 px | 11.3 px | 10.7 px |
| `a4-half` | 295 px | 300 | 14 px | 12 px | 11.3 px | 10.7 px | 10.7 px |
| `paper-col` | 312 px (3.25 in) | 300 | 14 px | 12 px | 11.3 px | 10.7 px | 10.7 px |
| `paper-full` | 660 px (6.875 in) | 300 | 16 px | 12.7 px | 12 px | 11.3 px | 10.7 px |
| `paper-1col` | 528 px (5.5 in) | 300 | 16 px | 12.7 px | 12 px | 11.3 px | 10.7 px |

**Academic print export & font embedding:** `viz_theme.use(...)` configures `pdf.fonttype: 42` and `ps.fonttype: 42` so Matplotlib vector PDF/PS outputs embed TrueType fonts rather than IEEE/ACM-rejected Type 3 bitmap fonts. Use `paper-col` (IEEE/ACM two-column single column), `paper-full` (two-column full width), or `paper-1col` (NeurIPS/ICML single column) so LaTeX embeds the figure at `1.0\linewidth` without scaling. Note that `pdf.fonttype: 42` only covers fonts emitted by Matplotlib itself; final compiled paper PDFs containing imported figures or external diagrams must still be verified with `pdffonts` or `credo-release` (`check_tex.py --pdf main.pdf`).

## Figure record schema (`.figure.json` / `<script id="figure-record">`)

Every static or interactive figure carries a JSON record checked by `audit_figure.py deliver`:

```json
{
  "mode": "editorial",
  "width": "notion",
  "claim": "One sentence takeaway matching question 2.",
  "mark_means": "One square is one ticket.",
  "source": "data/runs.csv",
  "colors": {"System A": "#235796", "System B": "#2D8A68", "Blocked": "#B4532A"},
  "candidates": ["segmented-strip", "unit-field", "sorted-bars"],
  "units": {"System A": 24, "System B": 34},
  "interval": null,
  "findings": [],
  "note_answers": {},
  "look": {"claim_read": "", "mark_means": "", "first_mark": "", "removable": ""}
}
```

Include `"interval": {"method": "...", "sampling_unit": "...", "independent": true, "decision": "..."}` only when an uncertainty interval is drawn. Leave `findings` empty before running `viz_theme.check` or `render.py`.
