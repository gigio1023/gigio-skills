# Long-Form Prose & Narrative Craft

Use this reference when drafting or revising essays, architectural explanations, deep technical guides, or narrative reports that span multiple sections. Unlike a 1-screen shared team update, long-form prose succeeds through sustained reasoning, concrete grounding, and sentence-to-sentence momentum rather than bullet compression.

## 1. Diátaxis Four-Quadrant Split Gate

Before drafting a multi-section technical document, classify what job the document performs. Most bloated technical docs fail because they mix two or more quadrants in one page:

| Quadrant | Orientation | Reader goal | Keep | Cut / Move out |
| --- | --- | --- | --- | --- |
| **Tutorial** | Learning-oriented | Complete one guided concrete experience end-to-end | One working path, concrete commands, observable milestones | Alternative options, edge-case reference tables, deep theory |
| **How-to Guide** | Task-oriented | Solve one specific real-world problem right now | Prerequisites, ordered actions, failure checks | Introductory pedagogy, exhaustive parameter inventories |
| **Explanation** | Understanding-oriented | Grasp *why* a design, failure, or trade-off works as it does | Concrete anchors, competing hypotheses, causal mechanisms, trade-offs | Step-by-step setup commands, exhaustive API parameter lists |
| **Reference** | Information-oriented | Look up exact field, flag, type, default, or error semantics | Uniform schema, exact names, defaults, boundary conditions | Narrative essays, persuasive arguments, tutorials |

**Split rule:** If a draft contains both a step-by-step setup sequence and a multi-section architectural argument, split them into a How-to Guide and an Explanation and link them once.

## 2. Five Mechanics for Sustained Readability

1. **Causal Through-Line (Anti-Inventory Test).** Give the document one driving question that evolves across sections. Test the outline by swapping two adjacent `##` sections: if neither section breaks, the piece is a topic inventory rather than an argument. Rewrite headings and transitions so each section resolves one question and exposes the next constraint.
2. **Hayakawa's Ladder of Abstraction.** Move deliberately between concrete empirical cases (lowest rung: one trace, one request ID, one measured failure), named mechanisms (middle rung), and general principles (top rung). Never stack three abstract paragraphs without grounding in an observable example, quote, or measurement.
3. **Joseph Williams's Topic Strings & Given–New Flow.** Place familiar context (*given*, established in the prior sentence or heading) in the subject/opening position, and place the new claim or surprise (*new*, stress position) at the end of the sentence. Let the next sentence pick up that ending as its opening. This eliminates hollow meta-signposting ("Now let us examine...", "아래에서는 ...에 대해 살펴보겠다").
4. **Dependency Locality Theory (DLT) & Korean Information Structure.** Long pre-nominal modifiers (`관형절 중첩`) force readers to hold an unresolved head noun in working memory across multiple nested clauses (Gibson's DLT). In Korean technical prose:
   - Unpack nested modifier chains (`A가 B를 통해 C한 결과를 반영하는 D`) into two sequential clauses (`A가 B를 통해 C했다. D는 이 결과를 반영한다.`).
   - Reserve `은/는` for the **given topic** or an explicit **contrast** between two subjects; use `이/가` for **new focus**, unexpected findings, or the subject inside a subordinate clause.
   - Replace nominalized translationese (`~의 수행이 이루어졌다`, `~에 대한 검토를 진행했다`) with concrete actor + finite verb (`검토했다`, `측정했다`).
5. **Toulmin Warrant & Macro-Redundancy (`SciSlop`) Check.** Between raw data (*grounds*) and a broader claim sits the *warrant*—the explicit mechanism explaining why this evidence justifies that conclusion. Conversely, inspect multi-section drafts for **macro-redundancy** (Oh et al., `SciSlop`): AI drafts routinely restate the exact same thesis in the introduction, every section opener, every section closer, and a boilerplate "In conclusion / Looking ahead" paragraph. State each point once in its strongest form and end the piece the moment the final claim lands.

---

## 3. Worked Before → After Studies (Synthetic)

### Study 1 — Korean Technical Essay (`관형절 중첩` + Abstract Stack → Concrete-First Topic String)

**Before (nested modifiers, unanchored abstractions, weak `은/는` drift, boilerplate signposting):**

> 분산 캐시 환경에서의 일관성 유지 전략은 현대 대규모 서비스 아키텍처의 전반적인 신뢰성과 지연 시간 안정성을 결정짓는 핵심적인 요소로 작용한다. 특히 읽기 트래픽이 급증하는 상황에서 만료된 키를 동시에 재계산하려는 다수의 요청이 원본 저장소로 한꺼번에 유입되는 현상은 시스템 전반의 응답 지연을 유발하는 심각한 병목으로 알려져 있다.
>
> 이제 아래에서는 이러한 문제를 해결하기 위해 단일 리더 락을 도입한 뒤 기존 방식 대비 P99 지연 시간이 어떻게 변화했는지에 대해 자세히 살펴보고자 한다. 기존에 모든 요청이 개별적으로 캐시 미스를 처리하도록 설계되어 있던 구조에서는 만료 시점마다 데이터베이스 부하가 급증하는 문제가 발생했기 때문에, 이를 개선하기 위한 구조적 변경이 필수적이었다.

*Defects diagnosed:* (1) Two abstract paragraphs before any concrete event or number (Hayakawa Ladder stall); (2) 25-word nested modifier chain (`읽기 트래픽이... 유입되는 현상은`, Gibson DLT overload); (3) hollow meta-signposting (`이제 아래에서는 ... 자세히 살펴보고자 한다`); (4) passive/nominalized padding (`핵심적인 요소로 작용한다`, `변경이 필수적이었다`).

**After (concrete trace anchor first, unpacked clauses, `이/가` focus vs `은/는` topic, given–new progression):**

> 지난 배포 직후 인기 상품 키 하나가 만료되자, 1초 만에 420개 요청이 동시에 원본 데이터베이스로 몰렸다. 캐시가 비어 있는 80 ms 동안 모든 워커가 같은 쿼리를 중복 실행했고, 그 여파로 서비스 전체의 P99 지연 시간이 140 ms에서 2.8 s로 치솟았다. 전형적인 캐시 스탬피드(cache stampede)였다.
>
> 원인은 미스 처리 권한을 제한하지 않은 구조에 있었다. 기존 구현에서는 캐시 미스를 만난 모든 워커가 각자 데이터베이스를 조회했다. 우리는 만료 키당 단일 리더 락(single-flight lock)을 걸어 첫 번째 워커만 원본을 다시 계산하고 나머지 419개 요청은 그 결과를 공유하도록 바꿨다. 같은 부하를 다시 흘리자 데이터베이스 동시 쿼리는 1건으로 줄었고, P99 지연 시간은 185 ms 아래로 내려왔다.

*Why it works:* Paragraph 1 drops straight to the lowest rung of the ladder (`420개 요청`, `80 ms`, `140 ms → 2.8 s`) and names the concept *after* the reader sees it happen. Paragraph 2 opens directly from the established cause (`원인은...`) with zero meta-signposting, splits every nested clause cleanly, and uses `은/는` for given topics (`원인은`, `우리는`) and `이/가` for new actors/results (`동시 쿼리는`, `모든 워커가`).

---

### Study 2 — English Architectural Explanation (Bullet Soup + `SciSlop` Macro-Redundancy → Connected Prose)

**Before (flattened bullets, missing Toulmin warrant, macro-redundant opener/closer):**

> Evaluating agent harnesses accurately is critically important in modern AI engineering. There are several key factors that make single-run evaluation misleading:
> - **Non-determinism:** Models can produce different outputs across runs due to sampling and tool timing.
> - **Hidden failure modes:** Timeouts and partial tool errors often distort headline averages.
> - **Cost sensitivity:** Longer retry loops significantly increase token spend without guaranteed gains.
>
> In this section, we explore why repeated runs matter. As noted above, non-determinism means one run can look unusually good or bad. Furthermore, timeouts can hide inside pass rates if not counted separately. Taken together, these factors underscore the vital need for careful evaluation design. Looking ahead, adopting rigorous multi-run protocols will empower teams to ship more reliable systems.

*Defects diagnosed:* (1) Generic importance opener (`critically important`); (2) three bold-label bullets replacing a causal link; (3) **macro-redundancy**: paragraph 2 repeats the exact same three bullets in prose; (4) **missing warrant**: never explains *how* a timeout distorts a success-only metric; (5) formulaic "Looking ahead / empower teams" AI closing.

**After (connected mechanism prose, explicit Toulmin warrant, varied cadence, earned stop):**

> A single agent benchmark run conflates two separate sources of noise: whether the harness can solve a task at all, and whether it happens to avoid a transient tool failure on that attempt. In a 30-task coding suite, one timeout at 30 s raises the mean latency by nearly a full second while disappearing completely from a success-only p95—making a brittle harness look fast precisely because its worst failures were excluded from the denominator.
>
> Running the same task set three times separates structural capability from run-to-run jitter. Items that fail in all three repeats point to a real harness or prompt defect; items that pass twice and fail once expose flaky tooling or retry loops that burn tokens without raising true capability. Count every timeout against the deadline denominator, show all three repeats per item instead of collapsing them into a single bar, and treat a single-run gain smaller than the repeat spread as unresolved.

*Why it works:* Zero bullet soup, zero section-level echo, varied sentence rhythm (analytic thesis → concrete 30-task warrant → actionable operational rule), and stops cleanly the instant the rule lands.

---

### Study 3 — Diátaxis Quadrant Split (Mixed Guide + Reference + Explanation)

**Before (single bloated 9-page "Caching Guide"):**
- Section 1: 4 pages explaining why distributed consensus and cache invalidation are hard (Explanation)
- Section 2: `pip install` and quickstart snippet (Tutorial)
- Section 3: 18-row table of every environment variable and timeout default (Reference)
- Section 4: How to drain a hot key during an outage (How-to Guide)

**After (clean split by reader moment):**
1. **How-to (`Drain a hot cache key during an incident`):** prerequisites, 4 ordered commands, verification query, rollback check. Stops in 1 page.
2. **Explanation (`Why our read cache uses single-flight locks instead of probabilistic early expiry`):** 2 concrete incident traces, mechanism comparison, trade-off that would reverse the choice. Connected prose, zero CLI flags.
3. **Reference (`Cache client configuration parameters`):** uniform table (`Name | Type | Default | Range | Failure behavior`). Zero narrative prose.

---

## 4. Long-Form Cold-Reader Audit Rubric

Before finalizing any long-form essay, guide, or narrative report, run a fresh-context cold-reader check against these six criteria (fix higher-order failures before line edits):

1. **Quadrant purity (Diátaxis):** Does every section serve one quadrant (Tutorial, How-to, Explanation, or Reference), or are setup steps and parameter dumps interrupting the argument?
2. **Shuffle test (Through-line):** If you swap any two adjacent major sections, does the logical chain break? If not, tighten the driving question and section transitions.
3. **Abstraction ladder grounding:** Does every abstract claim or mechanism attach within two paragraphs to a concrete case, trace, number, or code excerpt?
4. **Macro-redundancy (`SciSlop`) check:** Delete any intro preview, mid-section recap, or closing "In summary / Looking ahead" paragraph that adds no new claim, condition, or consequence.
5. **Clause & topic flow (DLT / Williams):** In Korean, unpack any modifier chain longer than ~12 words before its head noun and verify `은/는` (topic/contrast) vs `이/가` (new focus). In English, verify given-to-new sentence linkage without meta-signposting.
6. **Cadence & earned ending:** Read two paragraphs aloud (or check sentence-length spread): break monotonous uniform sentence lengths and cut everything after the final claim lands.
