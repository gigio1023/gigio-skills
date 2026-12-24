# Authoritative Taxonomy of Technical Writing, Prose Craft, Rhetoric, Pragmatics & AI-Slop Diagnosis

A unified diagnostic reference across English and Korean technical communication. Each entry provides: **Term (+ Korean Gloss)**, **Author/Year**, **Core Principle**, **Failure Symptom**, and **Diagnostic Question**.

---

## Domain 1: Rhetoric, Pragmatics & Audience Alignment
*Why a technically accurate message still fails socially, strategically, or persuasively.*

### 1.1 Rhetorical Situation (수사적 상황: 긴박성·청중·제약)
- **Author / Year:** Lloyd F. Bitzer (1968), *"The Rhetorical Situation"*
- **Core Principle:** Discourse exists to resolve a specific **exigence** (an urgent imperfection modifiable through communication), addressed to an **audience** capable of mediating change, within situational **constraints** (beliefs, norms, power, time). Writing fails when it ignores the situation that summoned it.
- **Failure Symptom:** "Orphan memos" and status updates with no clear problem to solve, sent to people who lack authority to act, or ignoring political/resource constraints.
- **Diagnostic Question:** *What exact imperfection (exigence) must this text alter, who actually holds the lever to alter it, and what constraints bound their decision?*

### 1.2 Speech Act Theory & Illocutionary Force (화행 이론과 언표내적 효력)
- **Author / Year:** J.L. Austin (1962), *How to Do Things with Words*; John R. Searle (1969), *Speech Acts*
- **Core Principle:** Utterances do not merely describe reality (*locution*); they perform institutional actions (**illocutionary force**: asserting, directing, committing, declaring, expressing) and induce effects (*perlocution*). A speech act succeeds only when its felicity conditions (authority, sincerity, clarity of intent) hold.
- **Failure Symptom:** Ambiguous "FYI vs. request vs. decision" messages—e.g., an observation phrased as a hint when a directive or commitment is needed, causing stalled execution or unintended escalation.
- **Diagnostic Question:** *Is this text performing an assertion (informing), a directive (asking for action), a commissive (promising), or a declaration (deciding)—and will the reader immediately recognize that act?*

### 1.3 Politeness Theory & Face-Threatening Acts (공손성 이론과 체면 위협 행위)
- **Author / Year:** Penelope Brown & Stephen C. Levinson (1978; book ed. 1987), *Politeness: Some Universals in Language Usage*
- **Core Principle:** Speakers balance two universal desires: **positive face** (wanting competence and work valued) and **negative face** (wanting autonomy and freedom from imposition). Requests, rejections, and code reviews are **Face-Threatening Acts (FTAs)** whose redress (bald-on-record, positive politeness, negative politeness, off-record) must scale with social distance, power asymmetry, and imposition weight.
- **Failure Symptom:** Either abrasive bald-on-record critiques that trigger defensiveness in peers, or over-mitigated off-record hints (*"Maybe we could consider possibly rethinking..."*) that obscure urgent blockers.
- **Diagnostic Question:** *Does this critique or request threaten competence (positive face) or autonomy (negative face), and is the mitigation calibrated so clarity survives intact?*

### 1.4 Cooperative Principle & Four Conversational Maxims (협력 원리와 대화의 4대 격률)
- **Author / Year:** H.P. Grice (1975), *"Logic and Conversation"*
- **Core Principle:** Readers assume writers follow four cooperative norms: **Quantity** (as informative as needed, no more/less), **Quality** (true and evidence-backed), **Relation** (relevant to the current goal), and **Manner** (clear, brief, orderly, unambiguous). Unintended violations waste cognitive effort or generate false implicatures (readers infer hidden motives or evasiveness).
- **Failure Symptom:** Data-dumping raw logs (Quantity overflow), omitting caveats (Quality breach), burying tangential history (Relation breach), or tangled chronology (Manner breach)—leading executives to assume the author is hiding bad news.
- **Diagnostic Question:** *Which maxim did this passage accidentally breach—too much/too little (Quantity), unverified claims (Quality), off-goal digression (Relation), or disorderly framing (Manner)?*

### 1.5 Audience Design (청중 설계 이론)
- **Author / Year:** Allan Bell (1984), *"Language Style as Audience Design"*
- **Core Principle:** Communicators calibrate register and detail across concentric audience tiers: **addressees** (direct targets), **auditors** (known, ratified secondary readers), **overhearers** (known unratified readers), and **eavesdroppers** (unknown future readers). Style must accommodate addressees first while remaining legible and safe for ratified auditors.
- **Failure Symptom:** Slack messages or design docs written strictly for an inside-joke addressee that alienate leadership auditors, or conversely, overly stiff "CC-everyone" prose written for imagined eavesdroppers that bores the actual decision-maker.
- **Diagnostic Question:** *Who is the primary addressee, who are the ratified auditors (e.g., cross-functional leads, future on-call engineers), and does the text accidentally optimize for the wrong ring?*

### 1.6 Genre Analysis, Discourse Communities & CARS Model (장르 분석·담화 공동체·CARS 모형)
- **Author / Year:** John M. Swales (1990), *Genre Analysis: English in Academic and Research Settings*
- **Core Principle:** A **genre** is defined not by formatting alone but by shared communicative purpose within a **discourse community**, enacted through recognizable rhetorical "moves." Swales's **CARS (Create a Research Space)** model shows how effective technical/research openings move through: (1) establishing territory, (2) establishing a niche/gap, and (3) occupying the niche.
- **Failure Symptom:** RFCs that read like marketing blogs, postmortems that read like defensive legal briefs, or proposals that jump straight to Move 3 (solution architecture) without ever proving Move 2 (why existing solutions fail).
- **Diagnostic Question:** *What genre conventions does this community expect, and have we completed the required rhetorical moves (territory → gap → solution) before pitching our answer?*

### 1.7 Common Ground & Grounding (공통 기반과 상호 확인 과정)
- **Author / Year:** Herbert H. Clark & Susan E. Brennan (1991), *"Grounding in Communication"*; Herbert H. Clark (1996), *Using Language*
- **Core Principle:** Comprehension depends on **common ground**—knowledge, assumptions, and terms mutually known to be shared—maintained via **grounding** (iterative confirmation of understanding). Because asynchronous documents lack real-time backchanneling, writers must explicitly establish baseline context up front at low cost.
- **Failure Symptom:** Undefined internal acronyms, unstated baseline metrics, or silent shifts in project scope that cause two teams to agree verbally while implementing incompatible systems.
- **Diagnostic Question:** *What facts, acronyms, or assumptions am I treating as mutual knowledge that the reader has never explicitly grounded with me?*

### 1.8 Curse of Knowledge (지식의 저주)
- **Author / Year:** Colin Camerer, George Loewenstein & Martin Weber (1989); applied to writing by Steven Pinker (2014)
- **Core Principle:** Once a writer possesses expert knowledge, it becomes cognitively near-impossible to simulate the mental state of a reader who lacks it. Experts unconsciously compress intermediate causal steps and mistake familiarity with jargon for clarity.
- **Failure Symptom:** "Leapfrogging" explanations that jump from premise A to conclusion D while skipping steps B and C, leaving competent engineers outside the immediate sub-team baffled.
- **Diagnostic Question:** *If a smart engineer from an adjacent team reads this cold, which implicit mental steps or local shorthand will stop them dead?*

### 1.9 Toulmin Model of Argumentation (툴민 논증 모형)
- **Author / Year:** Stephen E. Toulmin (1958), *The Uses of Argument*
- **Core Principle:** Practical arguments comprise six functional elements: **Claim** (conclusion), **Data/Grounds** (evidence), **Warrant** (the logical bridge explaining *why* data supports the claim), **Backing** (support for the warrant), **Qualifier** (degree of certainty/scope), and **Rebuttal** (conditions under which the claim fails).
- **Failure Symptom:** Data-to-claim jumps with missing **warrants** ("Latency rose 15%, therefore we must rewrite in Rust"), absolute overstatements missing **qualifiers**, or blind spots missing **rebuttals** (triggering instant pushback in design reviews).
- **Diagnostic Question:** *What explicit warrant connects our data to our claim, what qualifier bounds our certainty, and under what rebuttal condition would our recommendation flip?*

---

## Domain 2: Document Architecture & Information Design
*Why readers get lost, skip critical warnings, or abandon long technical artifacts.*

### 2.1 Diátaxis Framework (디아탁시스 문서 4분면 체계)
- **Author / Year:** Daniele Procida (developed 2014–2021; formalized 2020–2021, `diataxis.fr`)
- **Core Principle:** Technical documentation splits cleanly along two axes—*action vs. cognition* and *study vs. work*—into four non-overlapping modes: **Tutorials** (learning-oriented guided lessons), **How-to Guides** (goal-oriented recipes for competent users), **Reference** (neutral, exhaustive lookup specs), and **Explanation** (understanding-oriented context and trade-offs). Mixing modes ruins all of them because each serves an incompatible reader state.
- **Failure Symptom:** Onboarding tutorials bloated with architectural philosophy; API reference pages cluttered with step-by-step walkthroughs; how-to guides that fail because they pause to teach fundamentals instead of solving the task.
- **Diagnostic Question:** *Which single quadrant does this document belong to—Tutorial, How-to, Reference, or Explanation—and which leaked sections must be split out and linked instead?*

### 2.2 Pyramid Principle, SCQA & MECE (피라미드 원칙·SCQA·MECE)
- **Author / Year:** Barbara Minto (developed at McKinsey 1973; book 1987, *The Pyramid Principle*)
- **Core Principle:** Structure executive arguments top-down: state the governing answer first, supported by logically grouped sub-arguments that are **MECE** (*Mutually Exclusive, Collectively Exhaustive*). Open with **SCQA** (*Situation → Complication → Question → Answer*) to hook reader attention into the governing thesis.
- **Failure Symptom:** "Mystery-novel" reports that narrate chronological investigation before revealing the conclusion on page 5; overlapping bullet lists that double-count causes while missing an obvious alternative.
- **Diagnostic Question:** *Does every section roll up deductively or inductively to one governing answer, and are the supporting buckets strictly MECE?*

### 2.3 Information Mapping (정보 매핑 방법론)
- **Author / Year:** Robert E. Horn (1967; foundational report 1969)
- **Core Principle:** Complex technical material should be decomposed into modular, visually scannable **information blocks** classified by explicit **information types** (Procedure, Process, Structure, Concept, Principle, Fact) with consistent labels, chunking limits (typically 7±2 items), and parallel typography.
- **Failure Symptom:** Homogeneous "walls of prose" where prerequisites, warning constraints, conceptual definitions, and numbered CLI steps blur together inside identical paragraphs.
- **Diagnostic Question:** *Can a scanning reader distinguish facts, concepts, procedures, and decision rules visually in under two seconds without reading full paragraphs?*

### 2.4 Bottom Line Up Front / BLUF (결론 우선 제시 원칙)
- **Author / Year:** U.S. Military Communication Doctrine (codified in *Army Regulation 25-50* and intelligence reporting standards)
- **Core Principle:** Place the actionable conclusion, decision needed, or critical finding in the opening 1–3 sentences before presenting background, methodology, or supporting evidence. Respects asymmetric attention budgets and enables immediate triage.
- **Failure Symptom:** "Buried lede" emails and Slack updates where a critical outage escalation, approval deadline, or negative test result hides beneath three paragraphs of preamble.
- **Diagnostic Question:** *If the reader stops after the first 50 words, do they already know the conclusion, the impact, and what action (if any) is required of them?*

### 2.5 Progressive Disclosure (점진적 정보 공개)
- **Author / Year:** Apple Human Interface Guidelines (1980s); formalized for UX and content architecture by Jakob Nielsen (2006)
- **Core Principle:** Surface only the core 20% of information needed by 80% of readers at the primary layer, deferring edge cases, derivations, logs, and advanced options to secondary layers (toggles, appendices, linked sub-docs). Reduces cognitive load without sacrificing rigor or auditability.
- **Failure Symptom:** Executive summaries derailed by inline SQL queries, exhaustive parameter tables, or 10-case exception matrices that drown out the primary narrative.
- **Diagnostic Question:** *Which details are mandatory for understanding the main claim right now, and which belong in an expandable detail layer or linked appendix?*

### 2.6 Assertion-Evidence Structure (주장-근거 구조)
- **Author / Year:** Michael Alley (2006; *The Craft of Scientific Presentations*, 2nd ed. 2013)
- **Core Principle:** Replace vague topical headings (*"Latency Results"*, *"Architecture Overview"*) with full-sentence **assertions** stating the key takeaway (*"Connection pooling cut p99 latency by 42% under burst load"*), backed directly by visual or empirical **evidence** rather than nested bullet clutter.
- **Failure Symptom:** Slide decks and section headers that act as empty filing-cabinet labels, forcing readers to reverse-engineer the author's intended takeaway from raw tables or dense bullets.
- **Diagnostic Question:** *If a reader skims ONLY the section headings or slide titles in sequence, do they extract the complete logical argument?*

### 2.7 Information Scent & Information Foraging (정보 냄새와 정보 채집 이론)
- **Author / Year:** Peter Pirolli & Stuart Card (1995–1999); Peter Pirolli (2007), *Information Foraging Theory*
- **Core Principle:** Readers navigate documents like predators foraging for calories, continuously estimating information gain per unit of effort from proximal cues (**information scent**: headings, link text, table captions, opening topic sentences). When scent weakens, readers abandon the patch.
- **Failure Symptom:** Clever/metaphorical headings (*"Into the Abyss"*), generic link anchors (*"click here"*, *"see doc"*), or bloated introductions that force readers to skim blindly and bounce.
- **Diagnostic Question:** *Do headings, table titles, and link anchors carry high-precision keywords that reliably predict what lies beneath them?*

### 2.8 Cold-Reader Test & Cognitive Walkthrough (초견 독자 검증 및 인지적 워크스루)
- **Author / Year:** Clayton Lewis, Peter Polson, Cathleen Wharton & John Rieman (1990; expanded 1992, 1994)
- **Core Principle:** Evaluate a document or workflow by simulating—or observing—an unprimed **cold reader** stepping through a real task one action/section at a time, testing at each step whether the reader forms the right goal, notices the right cue, and predicts the right outcome. Exposes invisible author assumptions that self-proofreading misses.
- **Failure Symptom:** Runbooks and design docs that "make total sense" to the author during review yet trigger repeated clarifying questions or production missteps when handed to an on-call engineer.
- **Diagnostic Question:** *At each step or section transition, where would a cold reader hesitate, misinterpret a term, or fail to see what to do next?*

---

## Domain 3: Long-Form Prose & Micro-Craft (장문 구성과 문장 설계)
*Why sentence-by-sentence reading feels effortless vs. exhausting.*

### 3.1 Cognitive Process Theory of Writing (작문의 인지 과정 이론)
- **Author / Year:** Linda Flower & John R. Hayes (1981), *"A Cognitive Process Theory of Writing"*
- **Core Principle:** Writing is not a linear assembly line (outline → draft → edit) but a recursive, goal-directed problem-solving loop among **Planning**, **Translating** (ideas into text), and **Reviewing**, bounded by working-memory constraints and task goals.
- **Failure Symptom:** Prematurely wordsmithing sentences while the structural thesis is still unresolved, or skipping global revision ("re-seeing") in favor of cosmetic typo cleanup.
- **Diagnostic Question:** *Is this draft suffering from a local translation (wording) defect, or an unresolved planning/goal defect that word-level editing cannot fix?*

### 3.2 Writer-Based vs. Reader-Based Prose (필자 중심 산문 vs. 독자 중심 산문)
- **Author / Year:** Linda Flower (1979), *"Writer-Based Prose: A Cognitive Basis for Problems in Writing"*
- **Core Principle:** **Writer-Based Prose** mirrors the author's chronological discovery path and associative memory (useful for drafting, opaque to others); **Reader-Based Prose** restructures the material around a shared goal and hierarchical conceptual takeaways tailored to the reader's needs.
- **Failure Symptom:** "Lab-notebook" or "git-log" engineering essays (*"First we tried X, then we noticed Y, then we benchmarked Z..."*) that force the reader to relive the author's dead ends before learning what matters.
- **Diagnostic Question:** *Is this document organized by the order in which I discovered the facts, or by the conceptual hierarchy the reader needs to decide or act?*

### 3.3 Knowledge-Telling vs. Knowledge-Transforming (지식 나열형 vs. 지식 변환형 글쓰기)
- **Author / Year:** Carl Bereiter & Marlene Scardamalia (1987), *The Psychology of Written Composition*
- **Core Principle:** Novice **knowledge-telling** dumps retrieved memories serially along a topic cue (*"What else do I know about X?"*); expert **knowledge-transforming** negotiates recursively between a **content space** (what is true) and a **rhetorical space** (what the audience must understand), reshaping and sharpening the ideas themselves through writing.
- **Failure Symptom:** Encyclopedic "everything I know about caching" wiki pages with no thesis, no trade-off synthesis, and no evaluative judgment.
- **Diagnostic Question:** *Does this prose merely inventory facts I recall, or has the rhetorical problem forced a sharper synthesis, comparison, or decision?*

### 3.4 Characters & Actions / Nominalization Control (행위 주체와 동사 복원·명사화 억제)
- **Author / Year:** Joseph M. Williams (1981), *Style: Ten Lessons in Clarity and Grace*
- **Core Principle:** Readers parse sentences effortlessly when flesh-and-blood (or concrete system) **characters** occupy grammatical subjects and crucial **actions** occupy finite verbs. Turning verbs into abstract nouns (**nominalization**, e.g., *"conducted an evaluation of the migration"*) erases agents and forces weak filler verbs (*is, make, perform*).
- **Failure Symptom:** Bureaucratic, agentless "fog" (*"Implementation of latency reduction initiatives resulted in the achievement of stability improvements"* instead of *"Pooling database connections cut tail latency by 40%"*).
- **Diagnostic Question:** *Who or what is the real actor in this clause, what concrete action did they take, and are those currently trapped inside abstract nouns and weak verbs?*

### 3.5 Given-New Contract, Topic Position & Stress Position (구정보-신정보 계약·화제 위치·강세 위치)
- **Author / Year:** Susan E. Haviland & Herbert H. Clark (1974); Joseph M. Williams (1981); George D. Gopen & Judith A. Swan (1990), *"The Science of Scientific Writing"*
- **Core Principle:** Every sentence has two high-leverage cognitive slots: the **Topic Position** (beginning) anchors the reader with short, familiar **given** information; the **Stress Position** (end) receives maximum emphatic weight and should carry the complex, **new**, or most important point. Violating this order forces backward mental re-parsing.
- **Failure Symptom:** Sentences that open with jarring, unintroduced technical concepts and trail off into weak qualifiers or prepositional trivia (*"Because of cache invalidation storms under multi-region failover, errors spiked, according to our logs on Tuesday"*).
- **Diagnostic Question:** *Does each sentence open with a brief familiar anchor from prior context and land its single most important new claim cleanly on the final words?*

### 3.6 Cohesion vs. Coherence & Topic Strings (국소 응집성 vs. 전역 일관성 및 화제 연쇄)
- **Author / Year:** Joseph M. Williams (1981; Williams & Bizup)
- **Core Principle:** **Cohesion** is sentence-to-sentence glue (linking the stress of Sentence N to the topic of Sentence N+1); **Coherence** is paragraph- and document-level unity, achieved when the sequence of grammatical subjects (**topic string**) stays focused on a small, consistent set of characters/concepts serving one governing point.
- **Failure Symptom:** "Choppy" prose (broken cohesion, disjointed transitions) OR "drifting" prose—smoothly connected sentence by sentence (high cohesion) that wanders off topic because the grammatical subject changes every sentence (low coherence).
- **Diagnostic Question:** *If I highlight only the grammatical subjects of every sentence in this paragraph (the topic string), do they form a tight, predictable set of core entities—or a chaotic cast of strangers?*

### 3.7 Ladder of Abstraction (추상화의 사다리)
- **Author / Year:** S.I. Hayakawa (1939, *Language in Action*; 1949, *Language in Thought and Action*)
- **Core Principle:** Meaning spans rungs from concrete, observable particulars at the bottom (*"Worker node `db-04` hit 98% IOPS at 14:02 UTC"*) to high-level categories at the top (*"infrastructure resilience"*). Lucid technical prose moves deliberately **up and down the ladder**, pairing high-level principles with concrete examples.
- **Failure Symptom:** "Altitude sickness" (trapped at top rungs in vague platitudes like *"holistic synergy and operational excellence"*) OR "trench blindness" (trapped at bottom rungs listing raw events without generalizing the takeaway).
- **Diagnostic Question:** *Is this passage stuck at one altitude—either floating in unanchored abstractions or drowning in ungeneralized details without climbing back up to a principle?*

### 3.8 Classic Style (고전적 문체 / 투명한 창 비유)
- **Author / Year:** Francis-Noël Thomas & Mark Turner (1994), *Clear and Simple as the Truth*; Steven Pinker (2014), *The Sense of Style*
- **Core Principle:** Classic style treats prose as a **window onto the world** rather than an opaque performance of institutional authority: the writer has seen something concrete and directs an equal, competent reader's gaze toward it using plain, direct, visual language.
- **Failure Symptom:** Defensive "academic/corporate self-consciousness"—excessive hedging (*"somewhat," "arguably," "it is important to note that"*), throat-clearing, and self-referential scaffolding that obscures the subject itself.
- **Diagnostic Question:** *Am I pointing the reader directly at the concrete phenomenon, or making them stare at my own hedging, credentials, and organizational ceremony?*

### 3.9 Arc of Coherence & Metacommentary Suppression (일관성의 호와 메타발화 절제)
- **Author / Year:** Steven Pinker (2014), *The Sense of Style*
- **Core Principle:** Readers track an **arc of coherence** by inferring explicit logical relations (causation, contrast, elaboration, sequence) between propositions; excessive **metacommentary** (*"In the following section we will now proceed to discuss..."*) breaks the flow by narrating the document's mechanics instead of advancing its ideas.
- **Failure Symptom:** Signposting bloat where 20% of the word count describes what the writer is *about* to say or *just* said, alongside missing logical connectives (*however, because, consequently*) where real pivots occur.
- **Diagnostic Question:** *If I delete all self-referential signposts ("as mentioned above," "in this section we explore"), do the ideas still connect through explicit logical pivots?*

### 3.10 Clutter, Unity, Lead & Ending (군더더기 제거·통일성·도입과 결말 설계)
- **Author / Year:** William Zinsser (1976), *On Writing Well*
- **Core Principle:** Every word must perform new work—strip **clutter** (inflated prepositions, redundant modifiers, meaningless qualifiers), preserve **unity** (consistent tense, pronoun, tone, and scope), craft a **lead** that earns the next sentence, and stop cleanly at a resonant **ending** once the point is made.
- **Failure Symptom:** Bloated filler (*"at this point in time," "in order to facilitate"*), jarring pronoun/tense shifts mid-doc, throat-clearing openings, and limp "In conclusion, moving forward..." tail paragraphs.
- **Diagnostic Question:** *Which words can be cut with zero loss of precision, does voice/tense stay unified throughout, and does the document stop the moment its argument finishes?*

### 3.11 Zombie Nouns & Prose Rhythm (좀비 명사와 산문 리듬)
- **Author / Year:** Helen Sword (2012), *Stylish Academic Writing* & NYT *"Zombie Nouns"*
- **Core Principle:** Abstract nominalizations (**zombie nouns**—*-tion, -ment, -ity, -ness* forms cannibalizing living verbs) drain agency and energy from prose; vigorous long-form writing pairs active verbs with deliberate **syntactic rhythm** (varying sentence length and cadence to signal emphasis and pacing).
- **Failure Symptom:** Monotonous, metronomic 25-word sentences packed with chained *-tion* nouns (*"The utilization of optimization algorithms for the maximization of throughput..."*) that induce reader numbness.
- **Diagnostic Question:** *Read the paragraph aloud: do sentences vary in length and cadence, and how many zombie nouns can be resurrected into concrete verbs?*

### 3.12 Usage Rules vs. Prescriptivist Myths (유효한 명료성 원칙 vs. 규범주의 미신)
- **Author / Year:** George Orwell (1946), *"Politics and the English Language"*; William Strunk Jr. (1918) & E.B. White (1959), *The Elements of Style*; Geoffrey K. Pullum (2009), *"50 Years of Stupid Grammar Advice"*
- **Core Principle:** Distinguish **substantive clarity principles** (Orwell's ban on stale metaphors, pretentious diction, and evasive passives; Strunk's *"omit needless words"*) from **dogmatic linguistic myths** debunked by modern linguistics (Pullum/Pinker: blanket bans on passive voice, split infinitives, sentence-final prepositions, or singular *they*). Passive voice is *correct* when the patient/artifact is the Given topic or the agent is irrelevant.
- **Failure Symptom:** Pedantic style policing that breaks Given-New flow to eliminate a justified passive (*"The token is validated by the gateway"* changed awkwardly to *"The gateway validates the token"* when *token* is the paragraph's topic), while ignoring genuinely evasive Orwellian euphemisms.
- **Diagnostic Question:** *Am I invoking a real comprehension principle (clarity, concision, honesty), or blindly enforcing a folk-grammar taboo that hurts natural flow?*

---

## Domain 4: Korean Technical Prose & Bilingual Terminology Craft
*Why Korean engineering docs read like awkward translations or collapse under syntactic load.*

### 4.1 Translationese (번역체 / 번역투)
- **Author / Year:** Martin Gellerstam (1986), *"Translationese"*; 이오덕 (1992), 《우리글 바로쓰기》; 국립국어원 공공언어 연구
- **Core Principle:** Source-language (English/Japanese) syntax leaking unnaturally into Korean—such as inanimate subjects performing human actions (*"이 기능은 사용자에게 빠른 검색을 제공한다"*), mechanical *~에 대해 / ~에 있어서 / ~하는 것* scaffolding, and literal *~의* possessive chains—creates alien rhythm and indirectness.
- **Failure Symptom:** Wooden, stiff Korean prose loaded with *"~에 있어 ~을 제공하는 것이 가능하다"* instead of idiomatic predicate-centered Korean (*"이 기능으로 빠르게 검색할 수 있다"*).
- **Diagnostic Question:** *Would a senior Korean engineer actually say this clause aloud to explain the mechanism, or is it an English sentence wearing Korean vocabulary?*

### 4.2 Excessive Nominalization, Passive Voice & Double Passives (과도한 명사화·피동·이중피동)
- **Author / Year:** 남기심·고영근 (1985), 《표준국어문법론》; 이오덕 (1992)
- **Core Principle:** Korean naturally prefers active verbal predicates over stacked Sino-Korean verbal nouns + light verbs (*"검토를 진행함에 있어"* → *"검토할 때"*) and avoids ungrammatical **double passives** (*보여지다, 쓰여지다, 결정되어지다, 이루어져지다*) or unnecessary English-calqued passives (*"~에 의해 호출되어진다"*).
- **Failure Symptom:** Bureaucratic verbal bloat (*"~의 수행이 진행되어지고 있습니다"*) that obscures who owns the action and pads sentences with dead light verbs (*진행하다, 수행하다, 이루어지다*).
- **Diagnostic Question:** *Can every `명사 + 하다/되다/진행하다` and double passive (`-어지다` stacked on `-히/리/기/되-`) be replaced with a single clean active verb and explicit subject?*

### 4.3 Left-Branching Modifier Overload / Nested Relative Clauses (관형절 중첩과 좌측 분기 처리 부하)
- **Author / Year:** Edward Gibson (1998, 2000), *Dependency Locality Theory (DLT)*; Korean head-final (SOV) psycholinguistics
- **Core Principle:** Because Korean is strictly head-final (modifiers precede nouns; verbs come last), stacking nested adnominal clauses (**관형절 중첩**: `[A한] [B하는] [C된] 명사`) forces the reader to hold unresolved syntactic dependencies in working memory until the head noun and final predicate arrive. Splitting into sequential clauses dramatically lowers integration cost.
- **Failure Symptom:** Marathon single-sentence walls (*"어제 배포된 신규 캐시 정책이 적용된 인증 서버에서 발생한 타임아웃 오류를 수정한 패치를..."*) that force two or three re-reads just to identify the main noun and verb.
- **Diagnostic Question:** *Are more than two adnominal modifiers (`-는/-ㄴ/-던`) stacked ahead of a single noun—and can we unpack them into two chronological or causal sentences?*

### 4.4 Particles, Sentence-Final Endings & Grammatical Modality (조사·종결어미와 서법의 정밀 운용)
- **Author / Year:** Ho-Min Sohn (1999), *The Korean Language*; 남기심·고영근 (1985)
- **Core Principle:** In Korean, topic/contrast (**은/는**) vs. new/exhaustive subject (**이/가**) governs Given-New information structure, while sentence-final endings encode evidentiality and **modality** (*-다* assertion, *-는 듯하다/-것으로 보인다* inference, *-해야 한다* obligation, *-자/-고자 한다* proposal). Imprecise particles or endings blur focus and epistemic stance.
- **Failure Symptom:** Repeating `은/는` across multiple clauses (creating unintended contrast or blurred subject), or softening hard facts with evasive endings (*"장애가 발생한 것 같습니다"*, *"~할 수 있을 것으로 사료됩니다"*).
- **Diagnostic Question:** *Does `은/는` vs. `이/가` properly mark old topic vs. new focus, and does the final ending accurately reflect whether this is an observed fact, an inference, or a proposal?*

### 4.5 Calque / Ad-Hoc Coinage vs. Canonical English Term Preservation (조어·직역 vs. 표준 영문 전문용어 보존)
- **Author / Year:** Terminology Theory (ISO 704); Bilingual Technical Localization Standards
- **Core Principle:** Preserve established English technical terms (e.g., *throughput, idempotency, backpressure, race condition, latency*) when the target engineering community uses them as canonical anchors; avoid opaque ad-hoc literal translations (**calques/조어**, e.g., *"배압"*, *"경쟁 상태"*, *"멱등성"* without context) unless standardized in the domain, and gloss acronyms once on first appearance.
- **Failure Symptom:** "Uncanny-valley" Korean docs where readers must mentally back-translate awkward calques into English to recognize basic systems concepts—or inconsistent mixing of three Korean synonyms for one underlying concept (*지연 시간 / 레이턴시 / 응답 지연*).
- **Diagnostic Question:** *Would searching the codebase, RFCs, or vendor docs use the English term or a Korean gloss—and is each core concept mapped 1-to-1 to a single consistent term throughout?*

### 4.6 Bulleted-Nominal vs. Connected-Prose Boundary (개조식 vs. 서술식 경계)
- **Author / Year:** Korean Administrative & Technical Reporting Conventions (개조식 공문서 규범 vs. 논증적 서술 문체)
- **Core Principle:** **개조식** (nominal-ending bullets: *~함, ~임, ~추진*) excels at high-density executive summaries, checklists, status tables, and enumerating parallel facts; **서술식** (connected prose with finite verbs and conjunctions) is required whenever causal chains, nuanced trade-offs, design rationale, or counterfactual reasoning must be explained.
- **Failure Symptom:** Abusing 개조식 for deep architecture essays—producing fragmented telegraphic bullets where causal arrows (`→`, `⇒`) mask missing warrants—or using sprawling 서술식 paragraphs for simple parameter lists and action items.
- **Diagnostic Question:** *Does this section enumerate parallel facts/actions (use 개조식), or explain a causal mechanism or subtle trade-off (use 서술식)?*

### 4.7 Honorific & Register Calibration (존대·동료 말투 및 어역 조율)
- **Author / Year:** Ho-Min Sohn (1999), *The Korean Language*; Brown & Levinson (1987)
- **Core Principle:** Korean explicitly encodes interpersonal hierarchy and distance via speech levels (**하십시오체** formal-deferential, **해요체** polite-collaborative, **해라체/평어체** neutral-documentary) and subject honorifics (**-시-**). Technical documents require register stability matched to genre (e.g., 평어체/개조식 for specs and RFCs; 해요체 for peer PR reviews and Slack; 하십시오체 for external/executive briefings) and must never attach `-시-` to inanimate systems (*"서버가 응답하시지 않습니다"* — 사물 존칭 오류).
- **Failure Symptom:** Erratic speech-level drift within one document (*"검토했습니다"` → `"적용함"` → `"바랍니다"*), overly servile peer reviews (*"혹시 실례가 안 되신다면..."*), or awkward object-honorification (*"결제가 완료되셨습니다"*).
- **Diagnostic Question:** *Is the speech level consistent from top to bottom, matched to the document's genre and reader relationship, and free of inanimate `-시-` honorifics?*

---

## Domain 5: Epistemic Calibration, Causal Explanation & Empirical AI-Slop Literature
*Why prose feels evasive, ungrounded, or unmistakably "AI-generated" even when grammatically spotless.*

### 5.1 Contrastive Explanation: Explanandum vs. Explanans (대조적 설명: 피설명항 vs. 설명항)
- **Author / Year:** Carl G. Hempel & Paul Oppenheim (1948); Peter Lipton (1990), *"Contrastive Explanation"* & (1991), *Inference to the Best Explanation*
- **Core Principle:** Every explanation separates the **explanandum** (the phenomenon to be explained) from the **explanans** (the causal mechanism doing the explaining). Lipton showed that real-world explanations are **contrastive**: readers rarely ask *"Why P?"* in the abstract; they ask *"Why P rather than foil Q?"*—requiring a difference-maker present in P's history and absent in Q's.
- **Failure Symptom:** Circular restatements (explaining the explanandum with synonyms of itself) or exhaustive background descriptions that list factors common to *both* normal and failing runs without isolating what differed.
- **Diagnostic Question:** *What is the implicit contrast foil ("Why P rather than Q?"), and does my explanans isolate the causal difference-maker that distinguishes P from Q?*

### 5.2 Epistemic Modality & Claim-Tier Stratification (인식 양태와 진술 층위 분리)
- **Author / Year:** John Lyons (1977), *Semantics*; Ken Hyland (1998), *Hedging in Scientific Research Articles*
- **Core Principle:** **Epistemic modality** marks the writer's evidential warrant and degree of commitment. Rigorous technical writing strictly separates four claim tiers—**Observation** (measured fact), **Inference** (causal interpretation), **Proposal** (candidate option), and **Decision** (committed action)—using calibrated hedges/boosters proportional to actual evidence.
- **Failure Symptom:** Laundering unverified guesses as settled facts (*"This bottleneck causes churn"* without telemetry), disguising a unilateral decision as a tentative proposal, or over-hedging hard measurements until the claim says nothing.
- **Diagnostic Question:** *For every key sentence, can the reader tell unambiguously whether it is a verified observation, a tentative inference, an open proposal, or a ratified decision?*

### 5.3 Multi-Dimensional AI-Slop Taxonomy (다차원 AI 슬롭 분류 체계)
- **Author / Year:** Chantal Shaib, Tuhin Chakrabarty, Diego Garcia-Olano & Byron C. Wallace (2025), *"Measuring AI 'Slop' in Text"* (`arXiv:2509.19163`)
- **Core Principle:** Operationalizes "AI slop" beyond vague intuition into **3 thematic dimensions and 10 granular codes**: *Information Utility* (**Density**, **Relevance**), *Information Quality* (**Factuality**, **Bias**), and *Style Quality* (**Repetition**, **Templatedness**, **Coherence**, **Fluency**, **Verbosity**, **Word Complexity**, **Tone**). Span-level annotations show that while binary "slop" labels vary by reader, they systematically track latent deficits in **information density, relevance, and coherence**.
- **Failure Symptom:** Smooth, grammatically fluent prose that carries near-zero net information per paragraph (low density), pads simple points with templated intro/outro wrappers, and drifts into generic tone/word complexity (*"utilize," "multifaceted landscape"*).
- **Diagnostic Question:** *Strip away the fluency: if we score this draft on information density, task relevance, and templatedness, how many sentences actually transmit non-obvious, context-specific signal?*

### 5.4 Scientific Slop & Global Reasoning Breakdown (과학적 슬롭과 전역 논증 붕괴)
- **Author / Year:** Yerim Oh, Young-Jun Lee, Jaewoo Ahn, Gunhee Kim & Dongyeop Kang (2026), *"Science or Slop?: Benchmarking and Mitigating Scientific Slop in AI-Generated Papers"* (`arXiv:2610.00531`)
- **Core Principle:** Token-level polish hides paper-level reasoning failure ("scientific slop"). Evaluates structural integrity via **6 global measures across 3 pillars**: *Structure* (**Cross-section references**, **Macro redundancy**), *Argument* (**Argument graph** continuity, **Citation isolation**), and *Artifacts* (**Figure exposition**, **Evidence gap**)—and shows revision must be strictly grounded in underlying experimental records (`SciSlopHarness`) rather than shallow prose rewriting.
- **Failure Symptom:** Long technical reports or papers where every paragraph sounds authoritative locally, yet later sections repeat earlier ones, figures do not explain the actual method, citations are name-dropped without synthesis, and headline claims exceed the underlying data tables.
- **Diagnostic Question:** *Across the full artifact, do claims form a connected argument graph backed by concrete data records and explanatory figures—or is each section a locally fluent island?*

### 5.5 Empirical Tells of Machine Style (기계 문체의 경험적 징후 목록)
- **Author / Year:** WikiProject AI Cleanup, *Wikipedia: Signs of AI writing* (`WP:AISIGNS`, 2024–2026, community field guide)
- **Core Principle:** A descriptive catalog of high-frequency LLM stylistic artifacts: **puffery / inflated significance** (*"pivotal," "testament to," "crucial role"*), **negative parallelism** (*"It's not just X—it's Y"*), compulsive **rule of three** triads, **superficial participle analyses** tacked onto sentences (*"..., highlighting its vital role and ensuring seamless scalability"*), formulaic transitions, and mechanical markdown/bold-bullet layouts.
- **Failure Symptom:** Technical prose that reads like an unedited press release—inflating routine config changes into "transformative milestones" and appending hollow `-ing` significance clauses to plain factual statements.
- **Diagnostic Question:** *Does this draft rely on inflated adjectives, "not just X, it's Y" contrasts, reflexive triplets, or tacked-on `-ing` significance clauses to simulate depth instead of stating concrete facts?*

### 5.6 Operational Definition (조작적 정의)
- **Author / Year:** Percy W. Bridgman (1927), *The Logic of Modern Physics*
- **Core Principle:** A technical construct is meaningful only when defined by the exact empirical operations, thresholds, or measurement procedures used to observe it. Without operational definitions, abstract goals (*"fast," "reliable," "high quality," "simple"*) remain unfalsifiable slogans.
- **Failure Symptom:** OKRs, RFC success criteria, and evaluation rubrics anchored to unmeasured adjectives (*"significantly improve reliability and developer experience"*) that make pass/fail verification impossible.
- **Diagnostic Question:** *What exact metric, measurement procedure, window, and threshold would let two independent engineers verify whether this term or goal holds?*

### 5.7 Referent & Deixis (지시 대상과 직시)
- **Author / Year:** Charles J. Fillmore (1975), *Santa Cruz Lectures on Deixis*; Stephen C. Levinson (1983), *Pragmatics*
- **Core Principle:** **Deixis** encompasses context-anchored expressions—*person* (`we, they`), *time* (`recently, next quarter`), *place* (`here, upstream`), and *discourse* (`this, that, the above`)—whose meaning depends on the utterance's anchor point. Unanchored deixis and vague pronouns (**broad-reference `this`**) decay rapidly in asynchronous, long-lived documents.
- **Failure Symptom:** Docs filled with *"This caused them to roll it back last week"* where `this` could refer to three prior clauses, `them` has no named owner, and `last week` is meaningless six months later.
- **Diagnostic Question:** *Will every pronoun (`this/it/they`) and time/place pointer (`recently/here/above`) still resolve to one unambiguous entity and date six months from now?*

---

## Rapid Symptom → Concept Diagnostic Matrix

| What Feels Wrong When Reading | Primary Culprit Concepts | Immediate Repair Move |
| :--- | :--- | :--- |
| "I read 3 pages and still don't know what they want." | **1.1 Rhetorical Situation**, **1.2 Speech Act**, **2.2 Pyramid**, **2.4 BLUF** | Put the decision/ask + governing answer in the first 3 sentences. |
| "Feels like an instruction manual mixed with a philosophy essay." | **2.1 Diátaxis**, **2.3 Information Mapping**, **2.5 Progressive Disclosure** | Pick one Diátaxis quadrant; move context/edge cases to linked sub-docs. |
| "Technically accurate, but makes me want to argue back." | **1.3 Politeness/FTA**, **1.9 Toulmin**, **5.2 Epistemic Modality** | Name the explicit warrant, bound claims with qualifiers, add rebuttals, calibrate face-threat. |
| "Follows the author's diary instead of the actual logic." | **3.2 Writer-Based Prose**, **3.3 Knowledge-Telling**, **2.6 Assertion-Evidence** | Discard chronology; rebuild headings as full-sentence assertions. |
| "Every sentence is grammatical, yet reading feels like wading through mud." | **3.4 Characters/Actions**, **3.5 Given-New**, **3.6 Topic Strings**, **3.11 Zombie Nouns** | Put concrete actors in subjects, active verbs in predicates, old info first, new info last. |
| "Korean doc sounds translated, stiff, or requires 3 re-reads." | **4.1 Translationese**, **4.2 Double Passives**, **4.3 Nested Relative Clauses**, **4.5 Calques** | Unpack stacked 관형절 into short active clauses; restore canonical English terms. |
| "Reads smooth and confident, yet feels hollow and AI-generated." | **5.3 Shaib Slop Taxonomy**, **5.4 Oh SciSlop**, **5.5 WP:AISIGNS**, **5.6 Operational Def.** | Cut puffery/`-ing` fillers/negative parallelism; verify claim-to-artifact evidence links; operationalize adjectives. |
| "Explains background endlessly without answering *why this failed*." | **5.1 Contrastive Explanation**, **1.8 Curse of Knowledge**, **5.7 Deixis** | Name the contrast foil (*why P rather than Q?*), isolate the difference-maker, replace vague `this`/`recently`. |
