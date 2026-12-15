# Fonts

The package ships no font files. The template's CSS asks for fonts in this order for each role and uses the first one installed:

1. Hancom fonts that Korean government documents use, when Hancom Office is installed: 휴먼명조 for the body, HY헤드라인M for titles, HY견고딕 for tables and notes.
2. Free fonts: 함초롬바탕 and 함초롬돋움, KoPub Batang files in `fonts/` beside the HTML, Noto Serif KR and Noto Sans KR, Noto CJK KR, Nanum Myeongjo and Nanum Gothic, NanumSquare Neo, Pretendard.
3. The operating system's own Korean fonts, listed below.

## Built-in fonts by operating system

| OS | Body | Titles and tables | Note |
|---|---|---|---|
| macOS | AppleMyungjo | Apple SD Gothic Neo | Always installed; AppleMyungjo has no bold weight, so bold is synthesized |
| Windows | Batang | Malgun Gothic | Malgun Gothic is always installed; Batang only with Korean Supplemental Fonts, otherwise the body falls back to Malgun Gothic |
| Linux | Noto Serif CJK KR, NanumMyeongjo | Noto Sans CJK KR, NanumGothic | Present only when a Korean font package is installed; `build_pdf.py` stops with exit 2 when `fc-list :lang=ko` finds none |

## Installing free fonts

Ask the user before installing anything. Noto Serif KR and Noto Sans KR give the closest result on every OS.

| OS | Command or step |
|---|---|
| macOS | `brew install --cask font-noto-serif-kr font-noto-sans-kr` |
| Windows | Download Noto Serif KR and Noto Sans KR from Google Fonts and choose "Install for all users"; for Batang, add Korean Supplemental Fonts under Settings, Optional features |
| Debian, Ubuntu | `sudo apt install fonts-noto-cjk fonts-nanum` |
| Other Linux | the distribution's Noto CJK package |

To use KoPub Batang, download it from the publisher, put `KoPubBatang-Regular.ttf` and `KoPubBatang-Bold.ttf` in one directory and pass it with `--fonts`. Check the license of any font before shipping it with a report.

## Web fonts for an artifact

An artifact cannot load files from `fonts/`, and its viewers see it with their own installed fonts. For the same look on every device, add this line to the `<head>` before `<style>`; the free Noto fonts in the stacks then load from Google Fonts. Leave it out of a PDF or an offline HTML file.

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;700;900&family=Noto+Serif+KR:wght@400;700&display=swap">
```

## Confirming the result

`build_pdf.py` prints the fonts embedded in the PDF on its `fonts:` line. Chrome embeds some system fonts, Apple SD Gothic Neo among them, as nameless Type3 glyphs; the line then shows `unnamed Type3 font`, and the preview sheets show what it looks like. Tell the user which body font the PDF used. When it is a fallback the user did not expect, such as Malgun Gothic for the body on Windows, say so and offer the install step above.
