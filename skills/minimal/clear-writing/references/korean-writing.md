# Writing in Korean

Use this guide for Korean prose and clarity edits. The same principles apply to short answers and progress updates without loading further references. The [writing profile](writing-profile.md) sets defaults for punctuation, terminology and register. Users can edit or replace that profile.

## Contents

- [Sentence role](#sentence-role), [clarity](#clarity) and [synthetic examples](#synthetic-examples)
- [Section headings](#section-headings) and [English terms](#english-terms-in-korean-prose)
- [Negation and the deletion test](#negation-and-the-deletion-test), [optional checks](#optional-pattern-checks), [punctuation](#punctuation) and [requests to peers](#requests-to-peers)

## Sentence role

For a whole document, choose the [form](document-forms.md) before revising the wording. The same verb, 확인하다, has different implications for responsibility and timing in minutes (“확인하기로 했다”), instructions (“먼저 확인한다”) and an evaluation (“확인했다”). Change the status only when the evidence supports it.

## Clarity

If compression has removed particles, endings or predicates, restore the relationship they expressed. Split a sentence when overlapping subjects or conditions make it hard to follow. Keep natural causal and contrastive clauses together. Length and the number of connective endings alone tell you little.

Find the smallest passage the reader cannot reconstruct. Identify who acts and what changes. Check conditions, timing, scope, obligation and uncertainty. Trace the cause, contrast, sequence or purpose linking the clauses. Resolve pronouns, omitted subjects and abbreviations, then check the register. Korean naturally omits what context supplies. Ask only about ambiguities that change the requested meaning.

- **Missing elements.** Supply an actor, object or condition only when the context establishes it and omission creates ambiguity. Repeat the precise noun when a pronoun could refer to more than one thing.
- **Complete statements.** Give independent claims in explanatory prose a predicate and a sentence ending. Fragments can work in headings, labels, table cells, parallel lists, annotations, summaries and deliberate stylistic passages. Explain causes, conditions and mechanisms in sentences even in a closing note on an issue.
- **Particles and endings.** Restore grammatical roles, tense, permission, possibility, politeness and links between clauses. Avoid padding with auxiliary verbs and adverbs.
- **Noun sequences.** Use particles or clauses when a string of nouns obscures who acts or which words modify each other. Keep established compounds and technical noun phrases.
- **Word choice.** Use the word the field uses, even when a more familiar one exists. Elsewhere prefer plain words to unusual metaphors or decorative borrowings. Sino-Korean origin alone gives a word no extra precision. Preserve established metaphors and the writer’s deliberate imagery.
- **Translationese checks.** Replace literal English structures that make Korean stiff: repeated third-person pronouns (`그/그녀/그것/그들` repeated in one paragraph; drop or repeat the exact noun), long left-branching modifier chains of three or more clauses before a noun (split into two sentences or post-pose), double particles (`~에서의`, `~으로의`, `~에의`, `~으로부터의`; recast as a clause), literal `가지다` (`중요성을 가지다` → `중요하다`, `영향력을 가지고 있다` → `영향력이 크다`) and double passives (`~되어지다`, `~보여지다` → active or single passive). Keep calibrated hedging (`~할 수 있다`, `~로 보인다`) whenever the evidence does not warrant certainty.
- **Continuity.** Keep the same subject in view through a technical paragraph. Connect new terms to it with verbs. Preserve causal and contrastive expressions that convey a real relationship.
- **Register.** Keep the document consistent and retain an existing polite register. Consistent `-다` endings are also natural.

Never invent names, quantities, causes, examples or intent to make a sentence concrete. Avoid imitating typos, accidental truncation or passing slang. Respect the editing scope and preserve deliberate fragments, dialect and a non-native writer’s voice. Stop when the relationship is clear.

### Synthetic examples

**Explaining a mechanism from evidence.** Simply adding endings to “업로드 완료 후 검색 미반영 가능. 저장과 인덱스 분리, worker 후속 처리.” can leave the operation and the affected store unclear, as in “worker가 나중에 처리한다.”

The supplied contract says that the service responds after storing the file and durably queuing the job. ID lookup reads the stored file. Keyword search reads an index updated by a worker. Without that evidence, limit the explanation to “저장과 index 갱신이 분리된다”.

> 업로드 응답은 파일이 저장되었고 indexing job이 durable queue에 들어갔다는 뜻이다. ID lookup은 저장된 파일을 바로 읽지만 keyword search는 worker가 나중에 갱신하는 별도 index를 조회한다. 그래서 업로드가 성공한 직후에는 ID로 파일을 조회할 수 있어도 keyword search 결과에는 아직 나타나지 않을 수 있다.

All three sentences follow the same file. A short label may suffice in a status table for specialists.

**A term and its calculation.** Explain “Arithmetic mean, 동일 가중치, 합 나누기 관측 수. 결과 8.” to a beginner. This example also supplies the observations 6 and 10. A result alone cannot establish the inputs.

> Arithmetic mean은 관측값을 더한 뒤 관측값의 개수로 나눈 값이며 한국어로는 산술평균이라고 한다. 관측값이 6과 10이면 `(6 + 10) / 2 = 8`이다. 이 계산에서 두 관측값의 가중치는 각각 1/2이다.

Explain a term once at first use, in a clause or a following sentence outside parentheses.

**Negation with limited context.** “실패 이후 진행하지 않는다. 필요하면 다시 처리한다.” leaves the precise condition and the people or systems responsible unspecified.

> 실패한 뒤에는 계속 진행하지 않는다. 필요한 경우 다시 처리한다.

This edit preserves what is known. To describe actual behavior, check the type of failure, who retries and whether the retry is automatic. A wording edit alone supplies no evidence of a client or timeout.

**The subject of an investigation.** “재시도 증가에 따른 queue 영향 확인 필요” becomes “재시도가 늘어날 때 queue에 어떤 영향이 있는지 확인해야 한다”. The edit leaves the metric open and the effect unconfirmed.

**Possibility.** Changing “이 설정에서는 연결이 끊길 수 있다” to “끊긴다” strengthens the claim.

## Section headings

Use specific noun phrases that identify the subject and the section’s purpose, as in a research paper. Avoid conversational endings such as `~했네요`, `~입니다`, `~해요` and `~합니다` and invitations such as `~살펴보겠습니다` and `~알아볼까요` in headings. Develop claims in the body, where polite language and natural complex sentences can fit.

These synthetic pairs illustrate form. Choose the actual subject and qualifiers from the evidence.

| Sentence as heading | Section heading |
| --- | --- |
| 성능이 개선됐네요 | 성능 개선 결과 |
| 이 방법의 한계입니다 | 방법의 한계 |
| 실패 원인을 살펴봐요 | 실패 원인 분석 |
| 두 모델을 비교해 볼게요 | 모델별 성능 비교 |
| 요청이 실패하면 다시 실행합니다 | 요청 실패 시 재시도 정책 |

Make vague headings such as `관련 내용` and `알아둘 사항` specific. Adding `~함` or `~임` alone rarely helps. Keep necessary terms and conditions even in a longer heading like `장기 실행 agent의 중단 이후 상태 복구`. Retain headings fixed by the user or a required template.

## English terms in Korean prose

Use established English terms in fields such as computer science, security, machine learning and AI research. Examples include endpoint, runtime, judge and ablation. When helpful, add a Korean explanation in a clause or sentence at first use. Keep the term consistent thereafter. Append a lookup alias such as an internal ID in apposition or after a colon. Retain original product, API and protocol names.

Do not swap an English product name, field term, schema field, column head or unit of work for a Korean paraphrase. Query, source, cell, run and framework stay in English even where an everyday Korean word looks close. Drafters asked to write for newcomers often turn `Codex` into `코딩 도우미 AI 도구` or `cold reader` into `차가운 독자`, forcing readers to guess whether two names mean two things. Keep the original name and explain its role once in apposition or a short clause, such as `Codex로 요청 초안을 썼다`. Before finishing, restore every standard term that a Korean description replaced, and fix the source notes so later drafts do not copy it.

Use natural Korean for verbs and everyday nouns. A noun that names a data field, metric, unit or step is a field term. “acknowledge한다” becomes “확인 응답을 보낸다” and “enqueue가 끝났다” becomes “queue에 들어갔다”. Apply the convention without announcing it. Check the technical meaning before simplifying. `robust regression` names a method. Keep it intact and follow documented project terminology.

## Negation and the deletion test

State what holds. In “X가 아니라 Y”, remove the negative clause temporarily. If the claim survives intact, state Y directly. If the reader has reason to believe X and deletion loses the correction, keep the contrast. Even repeated contrasts may each correct a real misunderstanding. Technical negation can define authority, failure conditions or unsupported scope.

Try removing whole sentences that end in “정하지 않았다”, “쓰지 않는다” or “찾지 못했다”. If another sentence or the open questions already carry the fact, delete the duplicate. Otherwise, name the value or actor when the evidence supports the same meaning. A needless negative makes readers imagine a situation only to discard it.

| Original | Possible revision | Evidence needed |
| --- | --- | --- |
| 응시자는 답안지를 보지 못한다 | 답안지는 grader만 읽는다 | The grader is the sole reader. Excluding candidates alone cannot establish this. |
| 찾지 못했다 | 40편 중 0편 | The search covered 40 items and found no matches. |
| 정하지 않았다 | 미정 | The decision is still open. |

Keep `~않는다` when it defines a negative state, reports a measured absence, prohibits an action, marks an unsupported case or corrects a belief the reader holds. Preserve the condition and polarity. A clear sentence such as “이 문서는 모든 사례를 설명하지 않는다” still needs a reason to be there.

## Optional pattern checks

Use `scripts/check_slop.py` to locate two kinds of sentences for the deletion test.

- `ko_negative_sentence` flags final predicates such as `않는다`, `못했다`, `없다` and `아니다`, including polite and nominal forms.
- `ko_negation_contrast` flags constructions such as `가 아니라`, `가 아닌`, `뿐만 아니라` and `-지 않고`.

The script uses regular expressions and skips tables. It also checks Korean predicates in sentences counted as English because of their field terms, which can inflate rates per 100 Korean sentences. Neither count has a human baseline. Read the matches in context.

Revise repetition when it hides an explanation or adds nothing. Keep “이를 통해”, “할 수 있다” and “결국” when they convey a clear reference, possibility or cause. Consult [Korean pattern evidence](korean-pattern-evidence.md) only for a particular pattern.

## Punctuation

Follow the [writing profile](writing-profile.md). Use commas where they clarify the boundary of a condition or an inserted clause. Retain original punctuation in quotations, code and official names.

## Related examples

See [correction cases](correction-cases.md) for recurring editorial decisions and [exemplar passages](exemplar-passages.md) for public Korean technical writing.

## Requests to peers

Colleagues are peers, so avoid phrasing open decisions as commands (`정해 달라`, `동의해 달라`, `합의를 요청한다`). Name the open item and state your proposal plainly (`아직 정해지지 않은 것`, `같이 정하면 좋을 것`, `~안을 제안한다`), or in short messages invite a reply directly (`~어떨까요?`, `의견 주시면 좋겠습니다`). Put the reason before the request, because a bare request line reads as an accusation. One softener is enough.
