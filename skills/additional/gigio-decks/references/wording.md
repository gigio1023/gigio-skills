# Wording

## Contents

- [Every language](#every-language)
- [Titles](#titles)
- [Korean](#korean)
- [English](#english)
- [Rewrites](#rewrites)

Slide text is notes on a figure or an argument, not prose. Use one register through the whole deck: titles, bullets, labels, foot lines and `POINT`.

## Every language

- One fact per line. The parent line says the fact; the line under it gives the reason, number, condition or exception.
- State the thing plainly. No slogans, contrasts for effect ("not X but Y"), matched halves ("A settles this; B decides that"), metaphors or teasers.
- Say how sure it is in the same few words: "not measured", "may drop", "only 3 tickets"; "미확인", "3건뿐".
- Page references go at the end in parentheses: "(page 05)", "(5쪽)".

## Titles

A title either names the page or states its claim. Choose per page, so that the few claims stand out. A deck where every title is a full sentence reads as paragraphs stacked on top of each other, and no page looks more important than another.

- **Name** pages that show how something is built, run, counted or defined: "세 router의 처리 순서", "Ticket 판정 방법", "How a ticket is judged". There is no verdict on such a page, and writing one as a sentence only makes the title long.
- **Claim** where the reader needs a verdict: the answer on the first page, a result its figure shows, a decision, a limit. One clause: "작은 모델로 교체 가능". Cut the reason or method clause ("…을 고정해", "…하려고"), which the figure or condition line already shows.
- At most half of the titles after the first page are sentences. The build checks this for Korean.
- A name still says which thing: "세 router의 공통 조건", not "공통 조건". Never a teaser or matched halves that make the reader open the page to learn the subject, such as "router는 달라도 기준은 하나".
- Keep a title to one line. Read the titles alone in order: they should read like a table of contents with a few verdicts in it.

## Korean

Write 개조식 everywhere, titles included. End each line in a noun, or in -음, -함, -임 where a noun would be stiff. Never end in -다, -요 or -까; the build fails on -다 and on polite endings.

- Prefer the noun: "자동 분류 불가", "오류 잔존", "약 7배 소요". Use -함 or -음 when the noun form would hide who does what.
- Keep the particles that carry the relation: "짧은 문의는 정확, 긴 문의는 오류 증가". A bare stack of nouns such as "문의 길이 증가 분류 오류 발생" is not 개조식 but a puzzle.
- "항목: 내용" works well for parallel cases: "작은 모델: 비용 감소, 정확도는 유지".
- Keep endings alike within one level of a list.
- A quoted user message or ticket stays as it was written.

## English

Follow the register of lecture and conference slides from before 2023. Six such decks by different authors were read for this; see [sources](sources.md).

- Bullets are fragments of about 4 to 12 words. Drop the subject when the title names it, and drop articles and "is" or "are" where the line still reads: "Outperforms keyword rules in all 3 runs", "Accuracy not measured yet".
- Capitalize the first word. No final period.
- Titles are short: a claim with few articles ("Small-model router beats keyword rules in every run"), a topic with a colon ("Large-model router: 7.2x the cost for 3 points more") or a real question the page answers ("Is a larger model worth the cost?").
- Label a line when it helps: "Idea:", "Problem:", "Assumption:", "Note:", "Open issue:". Ordinary shorthand is fine: "vs.", "e.g.,", "w/o".
- Plain verbs: use, show, reduce, fail, require. Hedge with "may" or "in most cases", not with adjectives.
- "We" is fine for what the authors did. Split a line instead of joining two facts with a semicolon. Avoid em dashes, words like "key insight" on every page, and praise such as "robust", "powerful" or "seamless".

## Rewrites

| Instead of | Write |
| --- | --- |
| 라우터를 바꾸면 정확도가 올라간다 | 라우터 교체 시 정확도 상승 |
| 사람이 얼마나 잘하는지는 아직 재지 못했다 | 사람의 정확도는 미측정 |
| 큰 모델은 비싸지만 거의 나아지지 않는다 | 큰 모델: 비용 7.2배, 정확도는 3%p 상승 |
| Accuracy settles the switch; price decides the rest | Summary so far |
| router는 달라도 기준은 하나 | 세 router의 공통 조건 |
| router는 ticket 하나를 받아 팀 하나를 고르는 방식으로 동작함 | 세 router의 처리 순서 |
| The keyword rules are out | Keyword rules behind in every run |
| Good enough to skip the larger model | Larger model not worth the cost |
| how well a person does was not measured | Human accuracy not measured yet |
