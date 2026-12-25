# Long-Form Prose & Narrative Craft

Use this reference when drafting or revising essays, architectural explanations, deep technical guides, or narrative reports that span multiple sections. Unlike a 1-screen shared team update, long-form prose succeeds through sustained reasoning, concrete grounding, and sentence-to-sentence momentum rather than bullet compression.

Treat the frameworks below as **diagnostics for identifiable reading failures**, not rigid universal laws that override genre conventions or evidence boundaries.

## 1. Diátaxis Four-Quadrant Diagnostic

When a technical document feels bloated or hard to navigate, check whether it mixes incompatible reader moments:

| Quadrant | Orientation | Reader goal | Keep | Consider moving out |
| --- | --- | --- | --- | --- |
| **Tutorial** | Learning-oriented | Complete one guided concrete experience end-to-end | One working path, concrete commands, observable milestones | Alternative options, edge-case parameter dumps, deep theory |
| **How-to Guide** | Task-oriented | Solve one specific real-world problem right now | Prerequisites, ordered actions, failure checks | Introductory pedagogy, exhaustive parameter inventories |
| **Explanation** | Understanding-oriented | Grasp *why* a design, failure, or trade-off works as it does | Concrete anchors, competing hypotheses, causal mechanisms, trade-offs | Step-by-step setup boilerplate, exhaustive flag lists |
| **Reference** | Information-oriented | Look up exact field, flag, type, default, or error semantics | Uniform schema, exact names, defaults, boundary conditions | Narrative essays, persuasive arguments, tutorials |

**Composite-document exemption:** RFCs, ADRs, incident postmortems, repository READMEs, and self-contained technical reports legitimately combine mechanism explanation, interface tables, and migration/reproduction steps in one reviewable artifact. Do not split a user's single requested document into multiple files unless distinct reader tasks genuinely collide.

## 2. Five Mechanics for Sustained Readability

1. **Causal Through-Line (Shuffle Diagnostic).** Give an argument-driven piece one driving question that evolves across sections. If adjacent `##` sections in an analytical essay can be shuffled freely without breaking reasoning, check whether you wrote a topic inventory instead of an argument (reference catalogs and independent case studies naturally exempt).
2. **Hayakawa's Ladder of Abstraction.** Move deliberately between concrete empirical cases (lowest rung: one trace, request ID, or measured failure), named mechanisms (middle rung), and general principles (top rung). Anchor abstractions in real observed evidence from the source—never invent concrete numbers absent from the source material.
3. **Joseph Williams's Topic Strings & Given–New Flow.** Place familiar context (*given*, established in the prior sentence or heading) in the subject/opening position, and place the new claim or surprise (*new*, stress position) at the end of the sentence. Let the next sentence pick up that ending as its opening instead of inserting meta-signposting ("Now let us examine...", "아래에서는 ...에 대해 살펴보겠다").
4. **Dependency Locality Theory (DLT) & Korean Information Structure.** Deeply nested pre-nominal modifiers (`관형절 중첩`) force readers to hold an unresolved head noun in working memory across multiple clauses (Gibson's DLT). When a Korean sentence feels heavy to parse:
   - Unpack nested modifier chains (`A가 B를 통해 C한 결과를 반영하는 D`) into two sequential clauses (`A가 B를 통해 C했다. D는 이 결과를 반영한다.`).
   - Use `은/는` for **given topics** and **contrastive parallel metrics** (e.g., `동시 쿼리는 1건으로 줄었고, P99 지연 시간은 185 ms 아래로 내려왔다`), and `이/가` for **new actors, unexpected events, or subordinate-clause subjects**.
   - Replace nominalized translationese (`~의 수행이 이루어졌다`, `~에 대한 검토를 진행했다`) with concrete actor + finite verb (`검토했다`, `측정했다`).
5. **Toulmin Warrant, Code/Figure Sandwiching & Macro-Redundancy (`SciSlop`).**
   - State the *warrant* explaining why the evidence justifies the claim—and when two explanations remain unresolved, state both plainly instead of picking an unsupported cause.
   - **Sandwich code, equations, and figures:** state the invariant to look for before the block, and draw out its operational consequence immediately after—never drop a 30-line snippet after a colon and jump straight to the next heading. Include a fair **steelman** of the strongest alternative design or failure boundary.
   - Cut **macro-redundancy** (Oh et al., `SciSlop`): delete intro previews, mid-section recaps, and boilerplate "In conclusion / Looking ahead" closings that add no new claim, condition, or consequence.

---

## 3. Worked Before → After Studies (Synthetic, Source-Preserving)

### Study 1 — Korean Technical Essay (`관형절 중첩` + Abstract Stack → Concrete-First Topic String)

**Source facts (provided to the writer):**
- Incident: hot product key expired right after deployment; 420 concurrent requests hit the origin DB within 1 s during an 80 ms empty-cache window; P99 latency jumped from 140 ms to 2.8 s.
- Change: single-flight lock limited origin recalculation to 1 leader worker while 419 waiting requests shared the result.
- Replay result: concurrent origin queries fell to 1; P99 latency stayed below 185 ms.

**Before (buries all source facts behind abstract opening, nested modifier chain, and meta-signposting):**

> 분산 캐시 환경에서의 일관성 유지 전략은 현대 대규모 서비스 아키텍처의 전반적인 신뢰성과 지연 시간 안정성을 결정짓는 핵심적인 요소로 작용한다. 특히 읽기 트래픽이 급증하는 상황에서 만료된 키를 동시에 재계산하려는 다수의 요청이 원본 저장소로 한꺼번에 유입되는 현상은 시스템 전반의 응답 지연을 유발하는 심각한 병목으로 알려져 있다.
>
> 이제 아래에서는 이러한 문제를 해결하기 위해 단일 리더 락을 도입한 뒤 기존 방식 대비 P99 지연 시간이 어떻게 변화했는지에 대해 자세히 살펴보고자 한다. 기존에 모든 요청이 개별적으로 캐시 미스를 처리하도록 설계되어 있던 구조에서는 만료 시점마다 데이터베이스 부하가 급증하는 문제가 발생했기 때문에, 이를 개선하기 위한 구조적 변경이 필수적이었다.

*Defects diagnosed:* (1) Two abstract paragraphs omit every concrete fact from the source sheet; (2) deeply nested modifier chain (`읽기 트래픽이... 유입되는 현상은`, Gibson DLT overload); (3) hollow meta-signposting (`이제 아래에서는 ... 자세히 살펴보고자 한다`); (4) nominalized padding (`핵심적인 요소로 작용한다`, `변경이 필수적이었다`).

**After (uses ONLY the provided source facts, concrete anchor first, unpacked clauses, natural `은/는` & `이/가`):**

> 지난 배포 직후 인기 상품 키 하나가 만료되자, 1초 만에 420개 요청이 동시에 원본 데이터베이스로 몰렸다. 캐시가 비어 있는 80 ms 동안 모든 워커가 같은 쿼리를 중복 실행했고, 그 여파로 서비스 전체의 P99 지연 시간이 140 ms에서 2.8 s로 치솟았다. 전형적인 캐시 스탬피드(cache stampede)였다.
>
> 원인은 미스 처리 권한을 제한하지 않은 구조에 있었다. 기존 구현에서는 캐시 미스를 만난 모든 워커가 각자 데이터베이스를 조회했다. 우리는 만료 키당 단일 리더 락(single-flight lock)을 걸어 첫 번째 워커만 원본을 다시 계산하고 나머지 419개 요청은 그 결과를 공유하도록 바꿨다. 같은 부하를 다시 흘리자 데이터베이스 동시 쿼리는 1건으로 줄었고, P99 지연 시간은 185 ms 아래로 내려왔다.

*Why it works:* Every number traces strictly to the source sheet (nothing fabricated). Paragraph 1 starts on the lowest concrete rung before naming the concept. Paragraph 2 opens directly from the established cause (`원인은...`) with zero meta-signposting, splits nested clauses cleanly, uses `이/가` for new events and actors (`요청이`, `모든 워커가`, `지연 시간이`), and uses `은/는` for given topics (`원인은`, `우리는`) and paired parallel outcome metrics (`동시 쿼리는 ... 지연 시간은`).

---

### Study 2 — English Architectural Explanation (Bullet Soup + `SciSlop` → Connected Prose)

**Before (flattened bullets, missing Toulmin warrant, macro-redundant opener/closer):**

> Evaluating agent harnesses accurately is critically important in modern AI engineering. There are several key factors that make single-run evaluation misleading:
> - **Non-determinism:** Models can produce different outputs across runs due to sampling and tool timing.
> - **Hidden failure modes:** Timeouts and partial tool errors often distort headline averages.
> - **Cost sensitivity:** Longer retry loops significantly increase token spend without guaranteed gains.
>
> In this section, we explore why repeated runs matter. As noted above, non-determinism means one run can look unusually good or bad. Furthermore, timeouts can hide inside pass rates if not counted separately. Taken together, these factors underscore the vital need for careful evaluation design. Looking ahead, adopting rigorous multi-run protocols will empower teams to ship more reliable systems.

**After (connected mechanism prose, explicit Toulmin warrant, honest scope of repeats, earned stop):**

> A single agent benchmark run conflates two separate sources of noise: whether the harness can solve a task reliably, and whether it happened to avoid a transient tool failure on that attempt. In a 30-task coding suite, one timeout at 30 s raises mean latency by nearly a full second while disappearing completely from a success-only p95—making a brittle harness look fast precisely because its worst failures were excluded from the denominator.
>
> Running the same task set three times exposes run-to-run stability patterns rather than hiding variance behind one point estimate. Items that fail in all three repeats flag reproducible candidates for trace inspection; items that pass twice and fail once expose flaky behavior worth auditing for tool timeouts or retry loops—though only direct trace inspection or controlled intervention isolates the exact cause. Count every timeout against the deadline denominator, show all repeats per item instead of collapsing them into a single bar, and treat a single-run gain smaller than the repeat spread as unresolved.

---

### Study 3 — Sustaining Narrative Momentum When Cause Remains Unresolved

When measurements confirm an effect but cannot yet distinguish two explanations, never pick an unsupported cause just to make the essay sound decisive:

> Moving prompt construction to the edge cut median time-to-first-token from 620 ms to 410 ms across 500 staging requests, yet two explanations remain consistent with the traces we collected. First, dropping one cross-region serialization hop removed roughly 110 ms of measured network round-trip time. Second, the edge worker also ran on a newer HTTP/2 connection pool whose idle keep-alive avoided TLS handshakes that still fired on 18% of origin requests. Until we replay the origin path with identical keep-alive settings, treat 410 ms as the measured combined gain rather than crediting serialization alone.

---

## 4. Long-Form Cold-Reader Audit Rubric

Before finalizing a multi-section essay, guide, or narrative report, run a fresh-context cold-reader check against six diagnostics:

1. **Purpose clarity (Diátaxis diagnostic):** Does the reader know which task or question this piece serves without wading through unrelated boilerplate? (Composite genres like RFCs/postmortems keep their sections clearly labeled.)
2. **Through-line continuity:** Does each major section build logically from the last, or can sections be rearranged arbitrarily?
3. **Evidence & abstraction grounding:** Are abstract claims anchored in concrete source-verified cases—with zero fabricated numbers and honest separation of confirmed vs. competing causes?
4. **Macro-redundancy (`SciSlop`) check:** Cut any intro preview, section recap, or closing "In summary / Looking ahead" paragraph that adds no new claim, condition, or consequence.
5. **Clause & topic flow (DLT / Williams):** Unpack heavy nested Korean modifier chains where comprehension stalls, verify natural `은/는` (topic/contrastive parallel) vs `이/가` (new event/actor), and keep given-to-new linkage without meta-signposting.
6. **Code/figure sandwiching & earned ending:** Confirm every code/figure block is introduced and interpreted, serious trade-offs are steelmanned, and the piece stops cleanly when the final point lands.
