# Korean correction cases

These synthetic cases illustrate recurring edits to Korean technical prose. Each request summarizes an editorial problem. Treat any supplied evidence as part of that example’s input. A wording request alone cannot establish the additional facts. Read the case that matches the current problem.

## Contents

- [A deleted reading guide reappears](#a-deleted-reading-guide-reappears), [Editing instructions in the body](#editing-instructions-in-the-body), [A review note becomes a warning](#a-review-note-becomes-a-warning)
- [A negative definition hides the method](#a-negative-definition-hides-the-method), [Missing unit and producer](#missing-unit-and-producer), [An example becomes a commitment](#an-example-becomes-a-commitment)
- [A personal proposal becomes a team discussion](#a-personal-proposal-becomes-a-team-discussion), [Shortening removes the mechanism](#shortening-removes-the-mechanism), [A first figure misses the subject](#a-first-figure-misses-the-subject)
- [An unhelpful status column](#an-unhelpful-status-column), [Equations and checkboxes for ordinary facts](#equations-and-checkboxes-for-ordinary-facts), [Narration of a visible layout](#narration-of-a-visible-layout)

## Editorial decisions

### A deleted reading guide reappears

**Request.** The writer removed the reading order and learning goals. They want optional background in collapsible sections.

**Before.** “기초 읽기: 선형대수가 낯설면 기초 1부터, 센서 신호 용어가 궁금하면 기초 2~4를 펼쳐 본다.” The collapsed heading reads “처음 읽는다면 여기부터”.

**Supplied evidence.** The explanation already covers combining channel readings into one vector at each time step and projecting out the common component.

**After.** Use the heading “채널 reading의 vector 표현” and open with “채널 $C$개의 reading을 시점마다 길이 $C$인 vector로 모으면 모든 채널에 함께 실리는 drift는 $\mathbf{1}$ 방향의 성분이 되므로, 공통 성분을 지우려면 이 방향으로의 projection을 뺀다.”

**Decision.** Use the topic as the collapsed heading and begin with the explanation. Keep the deleted advice about when to open it out of the entire document.

### Editing instructions in the body

**Request.** The release table should show the newest entry first. The pull request should distinguish current and proposed behavior.

**Before.** “Release 표는 배포 날짜 기준 최신순이다.” “이 PR은 as-is와 to-be를 명확히 구분해 설명한다.”

**Supplied evidence.** The diff shows that a failed exchange rate lookup used to skip an invoice. The change records the invoice as `pending_rate` and counts it separately.

**After.** Sort releases by descending date. In the pull request, write “As-is: 환율 조회가 실패하면 그 invoice를 건너뛴다. To-be: 실패한 invoice를 `pending_rate`로 기록하고 월간 집계에서 따로 센다.”

**Decision.** Make the requested changes directly. A sentence announcing an edit leaves the reader without the content.

### A review note becomes a warning

**Request.** A reviewer questioned the sample size. The draft turned the concern into a warning the writer wants removed.

**Before.** “저장된 측정 row를 독립 표본이나 검증된 결과로 세지 않는다.”

**Supplied evidence.** The table covers every combination of eight search queries and twelve index configurations.

**After.** “측정 row 96개는 검색 query 8개를 index configuration 12개에서 각각 실행한 결과다.”

**Decision.** Use the concern to check the count. Tell readers what produced the 96 rows.

### A negative definition hides the method

**Request.** A paragraph intended to explain the evaluation gives the reader no way to reconstruct it.

**Before.** “평가 대상은 메시지를 보낸 계정이 아니라 그 메시지를 분류하는 classifier다. Label 자체에 대한 독립 검토는 남아 있다.”

**Supplied evidence.** The design runs multiple classifier configurations on the same messages and compares each prediction with the moderator label. It reports agreement and missed spam. An independent review of the labels is still pending.

**After.** “Spam classifier 평가는 같은 메시지 묶음을 여러 classifier configuration으로 분류하고, 각 classifier prediction을 moderator label과 비교한다. 결과는 configuration별 agreement와 label이 `spam`인데 prediction이 `ham`인 사례 목록이다. Moderator label의 독립 검토는 아직 끝나지 않았다.”

**Decision.** Explain inputs, judgments and outputs. Keep the pending review because it affects interpretation. Omit review activity that changes nothing for the reader.

### Missing unit and producer

**Request.** The reader needs to know whether the comparison covers a message or a whole thread and whose work the rubric governs.

**Before.** “실제 판정과 기존 model output을 비교한다. rev-b 자료로 rubric rev-b를 검증한다.”

**Supplied evidence.** The data specification distinguishes the moderator label per message, the spam classifier prediction and revision `rev-b` of the moderator labeling rubric.

**After.** “개별 메시지마다 붙은 moderator label을 spam classifier의 prediction과 비교한다. 판정 기준은 moderator labeling rubric이며 내부 revision `rev-b`는 조회용으로 병기한다.”

**Decision.** Name the unit, producer and role of each item. Append the revision for lookup.

### An example becomes a commitment

**Request.** The writer offered pgbench and sysbench as examples. Neither benchmark has been selected.

**Before.** The heading reads “시작할 benchmark”. The body says “pgbench와 sysbench를 먼저 실행하며 측정 환경을 구축한다.”

**After.** “pgbench와 sysbench는 측정 환경 검증에 쓸 수 있는 benchmark 예시다.”

**Decision.** Restore their status in the heading and figure labels as well. Leave selection criteria and run order open unless supplied.

### A personal proposal becomes a team discussion

**Request.** The writer wants the first person removed from a personal proposal.

**Before.** The original heading was “1부. 내가 제안하는 cache 실험”. The revision says “Cache 정책은 팀 내에서 논의 중이며 아직 확정되지 않았다.”

**Supplied evidence.** The proposed experiment fixes the workload and server configuration, varies the cache eviction policy and records hit rate and p99 latency. There is no record of team discussion or approval.

**After.** Use the heading “Cache eviction 정책 비교 실험 제안”. Begin with “첫 비교는 workload와 서버 구성을 고정하고 eviction 정책만 바꾼다. 같은 request trace에서 hit rate와 p99 latency를 기록한다.”

**Decision.** Mark the proposal once in the heading or metadata. Describe it directly without attributing a discussion to the team.

### Shortening removes the mechanism

**Request.** The theory section needs to be shorter while retaining its detailed figures and explanation.

**Before.** “공통 성분은 모든 채널에 함께 실리는 drift다. 이 성분을 reading에서 빼면 drift가 줄어든다.”

**Supplied evidence.** The previous version defines the common component by the channel mean and gives the projection matrix.

**After.** “시점 $t$의 채널 reading vector $x_t \in \mathbb{R}^{C}$에서 공통 성분은 채널 평균 $\bar x_t = \frac{1}{C}\mathbf{1}^{\top} x_t$이다. $P = I - \frac{1}{C}\mathbf{1}\mathbf{1}^{\top}$을 적용해 $\tilde x_t = P x_t$를 얻으면 어느 시점에서도 $\tilde x_t$의 채널 평균이 0이 되어 모든 채널에 함께 실린 성분이 남지 않는다.”

**Decision.** Cut navigation, repetition, process narration and exhaustive inventories. Compare with the previous version to verify that the mechanism, equations, relevant figures and established examples survive.

### A first figure misses the subject

**Request.** The opening figure teaches background without showing what the document explains.

**Before.** “그림 1. 센서 배열의 채널 배치와 ADC 신호 경로”

**Supplied evidence.** The document estimates the common component from the channel mean, removes it by projection and compares residual drift and anomaly detection recall with the original readings.

**After.** “그림 1. 공통 성분의 추정, 제거, 평가. 채널 평균으로 공통 성분을 구하고, projection으로 그 성분을 지운 뒤, 남은 drift와 이상 탐지 recall을 원본 reading과 비교한다.”

**Decision.** Show the central relationship in the first figure. Move a prerequisite diagram into a collapsed section where readers need it.

### An unhelpful status column

**Request.** The reader wants an accurate inventory by size. The status column adds no useful distinction.

**Before.** The status cells read “Label 검토 필요” and “기록 있음; 완료 기준 없음”.

**Supplied evidence.** The inventory lists 2,340 support tickets, 2,340 intent labels, 64 replay scripts and 58 response comparison checks.

**After.** Keep only the size column, with “Support ticket 2,340건, intent label 2,340개” and “Replay script 64개, 응답 비교 check 58개”.

**Decision.** Give counts with units. Keep a status column only if its values change the reader’s next action.

### Equations and checkboxes for ordinary facts

**Request.** The writer wants to remove a display equation that merely states a sample size.

**Before.** The sample size appears as “$$n_{\mathrm{rev\text{-}c}} = 412$$” and the completion criterion as “- [ ] 모든 replay run에 script, ticket snapshot, 환경, 비교 기준 revision이 기록돼 있다.”

**After.** “Intent label 검수 표본은 412건이며 내부 revision은 `rev-c`다. 완료 기준: 모든 replay run에 script, ticket snapshot, 환경, 비교 기준 revision을 기록한다.”

**Decision.** Use equations for calculations or relationships and checkboxes for actions someone will actually check off. State quantities and criteria in prose.

### Narration of a visible layout

**Request.** The introductory sentence only describes the table’s visible order.

**Before.** “아래 표는 사건 경과를 시간순으로 정리한 것이다. 마지막 열이 핵심이다.”

**Supplied evidence.** The timeline records that an index rebuild blocked writes to the orders table at 14:05. Responders stopped the rebuild at 14:40. During that interval, 1,200 order writes timed out.

**After.** “14:05에 시작한 index 재구축이 orders table의 쓰기를 막았고, 14:40에 재구축을 중단하기까지 35분 동안 주문 쓰기 요청 1,200건이 timeout됐다.”

**Decision.** Use the sentence above the table for an implication readers would otherwise have to derive. Remove commentary about the arrangement of rows and columns.
