# Wording

Slide text is notes on a figure or an argument, not prose. Use one register through the whole deck: titles, takeaways, labels, foot lines and `POINT`.

## Every language

- One fact per line. The line under it gives the reason, number, condition or exception.
- State the thing plainly. No slogans, contrasts for effect ("not X but Y"), matched halves ("A settles this; B decides that"), metaphors or teasers.
- Say how sure it is in the same few words: "not measured", "may drop", "only 3 tickets"; "미확인", "3건뿐".
- Use the field's standard terms. In a non-English deck, write everyday words in that language and keep established English field terms.
- A word that leans on the project's history needs its reference point: "after the merge" becomes "after the merge into the main branch".

## Titles

- **Claim** where the page has a verdict: the answer, a result, a decision, a limit. One clause that the figure proves: "Every router misses most two-topic tickets", "작은 모델로 교체 가능". Cut the reason or method clause, which the scope line or the takeaways carry.
- **Name** where the page shows how something is built, run, counted or defined: "One ticket through the test", "Ticket 판정 방법". There is no verdict on such a page, and writing one as a sentence only makes the title long.
- A name still says which thing: "세 router의 공통 조건", not "공통 조건". Never a teaser that makes the reader open the page to learn the subject.
- One line where possible, two at most. The kit evens out two lines and breaks them by sense.
- Check that a short title has not changed the claim: "better, but not on long inputs" says that the subject loses there, which differs from "better, though it still misses most long inputs".
- Read the titles alone in order. They should tell the argument: a few names that set the scene, then the claims.

## Scope lines and takeaways

**Scope line.** A phrase that a colleague would say: "600 tickets, 5 runs per router; the rules give the same answer in every run". Two conditions are joined by a comma, a semicolon or a period. Not "Target: tickets, n: 600, runs: 5". It states the limit that decides how far the title holds, such as "영어가 아닌 문의는 70건뿐".

**Takeaways.** The lead is the consequence in three to eight words, and the text under it gives the reason or the condition.

| Instead of | Write |
| --- | --- |
| Lead: "Small model 83%, rules 54%" | Lead: "Fewer tickets to forward". Text: "Of 100 tickets, 17 still miss the right team, against 46 today." |
| Lead: "Large model is the most accurate" | Lead: "Large model: 3 more points". Text: "The runs of the two models overlap, and each ticket costs 7.2 times as much." |
| Lead: "참고" | Lead: "사람과는 비교 불가". Text: "사람의 정확도는 아직 재지 않음." |

If every lead agrees with the title, one of them is missing: the exception or the limit that the reader will ask about.

The text of a takeaway is one or two short sentences and ends with a period. Titles, labels, findings, index rows, table cells and the details of a message page do not.

## Cover and index

The brief cover and the index meet a reader who knows nothing yet, so their words cannot depend on a later page.

| Part | English | Korean |
| --- | --- | --- |
| Research | 600 past tickets, routed 5 times each by three routers | 지난 문의 600건을 세 router로 5회씩 분류 |
| Purpose | Find a replacement for the keyword rules, which miss 46% of the tickets | 문의 46%를 잘못 배정하는 keyword 규칙의 대안 탐색 |
| Lead of a finding | Ahead of the rules in every run | 모든 run에서 keyword 규칙보다 정확 |
| Its detail | 83% of the tickets reach the right team, 54% with the rules | 올바른 팀 배정 83%, keyword 규칙은 54% |
| Name of a part | Accuracy and cost | 정확도와 비용 |
| Its summary | Lead over the keyword rules, price per ticket | keyword 규칙과의 차이, 문의당 비용 |

- One comparison in the detail of a finding: a number and the number it is measured against. The others wait for their page.
- An abbreviation or the name of a method stays only if the reader already uses it. Otherwise say what it does.
- The name of a part is what a reader would look for. "Experiment 2" is a position, "Accuracy and cost" a subject.
- The title of the index names the whole, such as "Test and proposal in four parts" or "시험과 제안의 네 부분".

## Korean

Write 개조식 and let it sound natural. End a line in a noun, in a short predicate noun such as "불가", "필요", "완료", or in -음, -함, -임 where a noun alone would hide who does what.

- Never end in -요, -죠 or -습니다, and never set one sentence after another as a paragraph. The build fails on both.
- A short plain sentence in -다 is fine where a noun ending would be stiff. The build allows three on a page and gives a `NOTE` when a title ends that way.
- Most titles end in a noun: "두 주제 문의는 모든 router에서 절반 넘게 오분류". When more than half of them end in -함, -음 or -됨, the build gives a `NOTE`: the noun ending is shorter.
- Keep the particles that carry the relation: "짧은 문의는 정확, 긴 문의는 오류 증가". A bare stack of nouns such as "문의 길이 증가 분류 오류 발생" is a puzzle.
- "항목: 내용" works well for parallel cases: "작은 모델: 비용 감소, 정확도는 유지".
- Keep endings alike within one level of a list and within the pairs of a comparison.
- A quoted user message or ticket stays as it was written, in quotation marks.

## English

- Fragments or short sentences of about 4 to 12 words. Drop articles and "is" or "are" where the line still reads: "Outperforms keyword rules in all 5 runs", "Accuracy not measured yet".
- Capitalize the first word. Units and glosses under a label stay lower case.
- Titles are short claims with few articles ("Small-model router beats keyword rules in every run"), a topic with a colon ("Large-model router: 7.2 times the cost for 3 points more") or a real question the page answers.
- Label a line when it helps: "Idea:", "Problem:", "Assumption:", "Open:". Ordinary shorthand is fine: "vs.", "e.g.,", "w/o".
- Plain verbs: use, show, reduce, fail, require. Hedge with "may" or "in most cases", not with adjectives.
- Avoid em dashes, words like "key insight" on every page, and praise such as "robust", "powerful" or "seamless".

## Rewrites

| Instead of | Write |
| --- | --- |
| 라우터를 바꾸면 정확도가 올라갑니다 | 라우터 교체 시 정확도 상승 |
| 사람이 얼마나 잘하는지는 아직 재지 못했다 | 사람의 정확도는 미측정 |
| 큰 모델은 비싸지만 거의 나아지지 않는다 | 큰 모델: 비용 7.2배, 정확도는 3%p 상승 |
| router는 달라도 기준은 하나 | 세 router의 공통 조건 |
| router는 ticket 하나를 받아 팀 하나를 고르는 방식으로 동작함 | Ticket 하나가 router를 거치는 과정 |
| target tickets · n 600 · runs 5 | 600 tickets, 5 runs per router |
| Accuracy settles the switch; price decides the rest | Small model ahead at a seventh of the cost |
| The keyword rules are out | Keyword rules behind in every run |
| how well a person does was not measured | Human accuracy not measured yet |
