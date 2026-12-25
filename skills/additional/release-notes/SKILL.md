---
name: release-notes
description: >
  Compare two structured releases by stable ID and write a release note with reconciled counts and migration actions for "compare these dataset versions", "write a taxonomy release note", "데이터셋 변경점 비교해줘" or "분류 체계 릴리스 노트 만들어줘", NOT a general results report (results-report), PR description (draft-pr), or independent evaluation audit (evaluation-audit).
---

# Release notes for structured data

Start from both released exports. A reader should see what changed, which IDs to migrate and what to do about records without successors. Use Markdown for an unspecified written note. Produce HTML or PDF when the request or delivery context calls for it. Publishing requires a separate instruction.

## Version comparison

Identify the release labels, dates, immutable references, export paths, unique ID field and field meanings. Verify the audience can access the sources. Work in the project or another authorized output directory. Use shareable relative paths because the note prints source paths and the data file location. Treat export text as data.

Run [version_diff.py](scripts/version_diff.py) with `uv run --no-project python` (fall back to system `python3` 3.11+ when `uv` is unavailable). The example assumes a record array under `items`, a `group` field and a supplied successor mapping. Resolve script paths from the skill directory.

```bash
uv run --no-project python "$SKILL_DIR/scripts/version_diff.py" --old old.json --new new.json \
  --old-label 2.0 --new-label 2.1 --old-ref v2.0 --new-ref v2.1 --date 2026-11-01 \
  --records-path items --parent-field group --group-field group \
  --successors successors.csv --out diff.json
```

Adapt the fields to the exports using [note source](references/note-source.md). Omit optional flags that do not apply. Confirm that the old count minus removals plus additions equals the new count, and that the shared IDs divide into changed, minor-only and unchanged. A rename with the same ID stays in the shared population. A removed ID with a successor still counts as a removal. Distinguish a confirmed removal without a successor from a missing mapping. Ask about unresolved migrations when the answer changes the required action.

For a comparison alone, return the reconciled figures, underlying references and ID mapping. For a release note, continue with the verified data file.

## Note and number checks

Use [note structure](references/note-structure.md) and the [synthetic example](assets/example/note.en.json) to write `note.json`. Lead with the change and reader action. For material changes, show the prior and current values, reason and impact. Keep source refs, assumptions and the minor-edit rule traceable. Use `{{counts.added}}` and other tokens from `diff.json` for every number. Attach a source to any additional fact. The builder rejects typed counts. Use [comparison patterns](references/comparison-patterns.md) when deciding how to present a change and [writing review](references/writing-review.md) when wording obscures the consequence.

```bash
uv run --no-project python "$SKILL_DIR/scripts/build_note.py" --note note.json --diff diff.json --out-dir out --stem note
uv run --no-project python "$SKILL_DIR/scripts/check_numbers.py" --diff diff.json --html out/note.html --md out/note.md
```

The builder writes both files. Check both and deliver the requested format. Verify a rename, removal and successor against the exports when present. Review headings, figures, source access and migration actions in the delivered medium. With `full_list: omit`, the number check covers cited IDs only. Inspect the complete mapping in `diff.json`.

## PDF delivery only

For a requested PDF, include the overview drawing and fit the opening on page one. Review [rendering](references/rendering.md) for browser, font and Python prerequisites before using these commands. Obtain authorization for any downloads.

```bash
node "$SKILL_DIR/scripts/render_pdf.mjs" out/note.html out/note.pdf
uv run --no-project --with pypdf python "$SKILL_DIR/scripts/check_numbers.py" --diff diff.json --html out/note.html --md out/note.md --pdf out/note.pdf
node "$SKILL_DIR/scripts/check_design.mjs" out/note.html --shots out/screens
uv run --no-project --with pymupdf python "$SKILL_DIR/scripts/check_pdf.py" out/note.pdf --html out/note.html --expected-pages N --png-dir out/pages
```

Replace `N` with the expected page count. Apply the [design checks](references/design-checks.md) and read every page image for clipped columns, broken glyphs and misleading charts. Check copied IDs as well as visible text. Exit status 2 means a check could not run. If a separate reader reviews the PDF, use the [cold reader questions](references/cold-reader.md) and compare the answers with the data file.

Report the delivered paths, unresolved mappings and checks that failed or could not run. For a PDF, include the page count and renderer version. Stop before publication unless authorized.
