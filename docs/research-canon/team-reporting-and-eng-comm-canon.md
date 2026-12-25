# Taxonomy of Team-Shared Technical Reporting, Engineering Decision Documents, and Organizational Communication Methodologies

> Every practice and concept below is structured around five fields: **Name**, **Origin/Source** (with verified URLs), **Core mechanism**, **Exact team-report failure prevented**, and **Practical diagnostic check**.

---

## Part 1: Industry Gold-Standard Team Document Practices

### 1.1 Amazon (Narrative Rigor & Operational Mechanisms)

#### 1. 6-Pager Narrative Memo
* **Origin/Source:** Amazon (Jeff Bezos 2004 PowerPoint ban; [2017 Letter to Shareholders](https://www.aboutamazon.com/news/company-news/2017-letter-to-shareholders)); Colin Bryar & Bill Carr, *Working Backwards* (2021) ([About Amazon overview](https://www.aboutamazon.com/news/workplace/an-insider-look-at-amazons-culture-and-processes)).
* **Core mechanism:** Proposals, plans, and reviews are written as complete-sentence prose narratives capped at six pages (with unlimited data appendices), replacing slide decks and nested bullet points. Prose enforces verbs, subjects, causality, and dependency ordering.
* **Exact team-report failure prevented:** **Bullet-point persuasion theater** — where slide decks mask missing causal links, hand-wave trade-offs, and reward charismatic presenters over sound logic.
* **Practical diagnostic check:** Delete every bullet point and slide heading; if a paragraph cannot stand as a self-contained claim with subject, verb, evidence, and implication without a presenter narrating over it, it fails the 6-pager bar.

#### 2. PR-FAQ (Press Release & Frequently Asked Questions) / Working Backwards
* **Origin/Source:** Amazon product development process; Bryar & Carr, *Working Backwards* ([workingbackwards.com](https://workingbackwards.com/concepts/working-backwards-pr-faq-process/)).
* **Core mechanism:** Before writing code or allocating headcount, the author drafts a 1-page hypothetical launch-day Press Release (problem, customer benefit, quote, how to start) paired with External FAQs (customer objections, pricing, UX) and Internal FAQs (feasibility, unit economics, dependencies, risks). Iterated until clear or killed cheaply on paper.
* **Exact team-report failure prevented:** **Solution-in-search-of-a-problem engineering** — building technically impressive infrastructure or features whose customer/user value and hard internal constraints were never stress-tested upfront.
* **Practical diagnostic check:** Hand the 1-page PR to a non-author peer; can they restate the target user, baseline pain, and why the new state beats the status quo in one sentence? Do the Internal FAQs include at least three uncomfortable feasibility/cost/kill-criteria questions?

#### 3. Silent Reading Start ("Study Hall")
* **Origin/Source:** Amazon; Jeff Bezos ([2017 Letter to Shareholders](https://www.aboutamazon.com/news/company-news/2017-letter-to-shareholders)).
* **Core mechanism:** Decision meetings begin with 15–30 minutes of complete silence where every attendee reads the 6-pager from page 1 and annotates margins in real time before a single word is spoken. Discussion starts only once everyone shares the same full context.
* **Exact team-report failure prevented:** **Asymmetric pre-read bluffing and premature interruption** — where senior leaders skim half a pre-read, interrupt on page 1 with questions answered on page 4, and hijack meetings into status recaps.
* **Practical diagnostic check:** In the first 10 minutes of a review meeting, is anyone asking "Wait, can you give us the background?" or "What is the proposal?" If yes, either silent reading was skipped or the document lacked a self-contained opening context.

#### 4. "Weasel Words" Ban
* **Origin/Source:** Amazon internal writing bar; Bryar & Carr, *Working Backwards* ([About Amazon](https://www.aboutamazon.com/news/workplace/an-insider-look-at-amazons-culture-and-processes)).
* **Core mechanism:** Explicitly bans vague, unquantifiable qualifiers (*"significantly," "vast majority," "substantially," "much faster," "nearly all," "best-in-class," "hopefully"*) and forces replacement with exact numerators, denominators, baselines, time windows, and units.
* **Exact team-report failure prevented:** **Qualitative fog / accountability evasion** — where impressive-sounding adjectives hide tiny sample sizes, noisy gains, or unmeasured regressions.
* **Practical diagnostic check:** Run a lexical scan for adjectives/adverbs of magnitude (*significant, most, many, better, faster, robust, improved*). Every surviving instance must be immediately anchored to a concrete number and denominator (e.g., *"p95 latency dropped from 420 ms to 280 ms (-33%) across 120k prod requests"*).

#### 5. Weekly Business Review (WBR)
* **Origin/Source:** Amazon operational review cadence; Bryar & Carr, *Working Backwards* ([workingbackwards.com WBR](https://workingbackwards.com/wbr-app/)).
* **Core mechanism:** Standardized weekly review of a fixed metric deck emphasizing **controllable input metrics** (leading levers teams directly influence) over lagging output metrics (revenue/topline), using consistent 6-week trailing + 12-month views, automated exception flags, and verified customer anecdotes that audit whether metrics match reality.
* **Exact team-report failure prevented:** **Metric cherry-picking and output-only storytelling** — where teams swap charts weekly to look good or report lagging outcomes without knowing which controllable lever moved them.
* **Practical diagnostic check:** Does the recurring report keep the exact same chart definitions week over week, separate controllable input levers from lagging outputs, and pair aggregate anomalies with specific raw incident/user anecdotes?

#### 6. Correction of Error (COE)
* **Origin/Source:** Amazon / AWS Operational Excellence ([AWS Management & Governance Blog](https://aws.amazon.com/blogs/mt/why-you-should-develop-a-correction-of-error-coe/); [AWS Well-Architected COE](https://wa.aws.amazon.com/wellarchitected/2020-07-02T19-33-23/wat.concept.coe.en.html)).
* **Core mechanism:** Structured post-incident root-cause document containing exact timeline, quantified customer impact, recursive **"5 Whys"** drilling past human error to systemic/process causes, and prioritized corrective actions with named owners and due dates tracked to closure in a central operational review.
* **Exact team-report failure prevented:** **Superficial "operator error" postmortems with orphaned action items** — where teams close incidents with *"engineer will be more careful next time"* and repeat the exact failure months later.
* **Practical diagnostic check:** Does every "Why" terminate in a systemic mechanism (missing guard, bad default, absent test, unmonitored invariant) rather than a person, and does every corrective action have a single owner, ticket link, and verifiable completion date?

---

### 1.2 Google (Design Alignment & Reliability Learning)

#### 7. Google Design Docs
* **Origin/Source:** Google engineering practice; popularized by Malte Ubl ([*Design Docs at Google*, Industrial Empathy](https://www.industrialempathy.com/posts/design-docs-at-google/)) and Winters, Manshreck & Wright ([*Software Engineering at Google*](https://abseil.io/resources/swe-book)).
* **Core mechanism:** Informal, relatively concise (often 3–10 pages; mini-docs 1–3 pages) technical specifications authored *before* significant coding. Standardized sections: Context & Scope, Goals & **Non-Goals**, Actual Design, **Alternatives Considered & Why Rejected**, Cross-Cutting Concerns (security, privacy, observability, scale, migration), and Milestones. Lives as a collaborative comment surface, then freezes as a historical snapshot.
* **Exact team-report failure prevented:** **Sunk-cost architecture lock-in and cyclical re-litigation** — where flaws are discovered only during PR review after weeks of coding, or future engineers re-propose rejected designs because trade-offs were never recorded.
* **Practical diagnostic check:** Are **Non-Goals** explicitly listed (scoping what the design refuses to solve), and are at least two serious **Alternatives Considered** evaluated with concrete reasons for rejection (not strawmen)?

#### 8. SRE Blameless Postmortems
* **Origin/Source:** Google Site Reliability Engineering ([*SRE Book*, Ch. 15](https://sre.google/sre-book/postmortem-culture/); [*SRE Workbook*, Ch. 10](https://sre.google/workbook/postmortem-culture/)).
* **Core mechanism:** Presumes engineers acted with good intent given the information available at the time; explicitly separates *triggers*, *contributing factors*, *detection/mitigation timeline*, *"what went well / what went poorly / where we got lucky,"* and prioritized systemic fixes. Enforces peer review of postmortems themselves before publishing to an org-wide searchable archive.
* **Exact team-report failure prevented:** **Defensive concealment and hindsight bias** — where fear of blame makes responders scrub logs, hide near-misses, and suppress the exact diagnostic details needed to harden systems.
* **Practical diagnostic check:** Scan the draft for counterfactual blame (*"should have noticed," "failed to check," "carelessly ran"*). Replace with system-state statements (*"dashboard lacked alert X," "CLI lacked confirmation flag Y"*), and verify a *"Where we got lucky"* section captures hidden near-misses.

#### 9. Google Engineering Review Docs & Guidelines
* **Origin/Source:** Google Engineering Practices ([google.github.io/eng-practices](https://google.github.io/eng-practices/)); [*Software Engineering at Google*](https://abseil.io/resources/swe-book).
* **Core mechanism:** Formalizes complementary obligations for Authors (small atomic changes, clear descriptions explaining *why* not just *what*, explicit callouts) and Reviewers (approve once change strictly improves overall system health rather than demanding perfection; label non-blocking remarks explicitly as `Nit:`; resolve conflicts via objective style/design guides and documented escalation).
* **Exact team-report failure prevented:** **Perfectionist review gridlock and ambiguous critique severity** — where authors cannot tell which comments block approval versus personal preference, stalling velocity or prompting adversarial review wars.
* **Practical diagnostic check:** Does every review comment distinguish **blocking defects** (correctness, safety, design contract) from **optional polish** (`Nit:` / `Optional:`), and does the author's preamble state *why* the change exists and *what* specific scrutiny is requested?

---

### 1.3 Stripe (Writing-First Culture & Decision Clarity)

#### 10. Writing-First Culture ("Writing in Public Inside Your Company")
* **Origin/Source:** Stripe (Patrick & John Collison); codified by Brie Wolfson ([*Writing in Public Inside Your Company*, Kool-Aid Factory](https://koolaidfactory.com/writing-in-public-inside-your-company/); [Slab Stripe Writing Culture analysis](https://slab.com/blog/stripe-writing-culture/)).
* **Core mechanism:** Treats clear, footnoted, self-contained prose as primary infrastructure—used for strategy memos, launch emails, cross-team updates, and internal artifacts archived openly across the company (historically via open email lists / searchable internal portals). Leaders model academic-level rigor, precision, and intellectual honesty in public internal memos.
* **Exact team-report failure prevented:** **Tribal knowledge silos and verbal-charisma dominance** — where critical context stays locked in private meetings or DMs, forcing new joiners and adjacent teams to operate in the dark.
* **Practical diagnostic check:** Can a newly onboarded engineer outside your immediate squad discover the report via search, verify its primary evidence via inline links/footnotes, and understand the decision without scheduling a 30-minute walkthrough?

#### 11. Stripe Decision Memos & Engineering RFCs
* **Origin/Source:** Stripe engineering & strategy practice; Will Larson ([*Crafting Engineering Strategy*](https://craftingengstrategy.com/)), Gergely Orosz ([*RFCs and Design Docs*, The Pragmatic Engineer](https://blog.pragmaticengineer.com/rfcs-and-design-docs/)), Stripe [*Increment*](https://increment.com/).
* **Core mechanism:** Separates **exploration/proposal** from **decision closure** in a single structured doc: crisp problem statement, explicit constraints, evaluated options with quantified trade-offs, a clear recommendation, **named decision owner**, explicit open questions, and a dated review deadline. Meetings—if held at all—only adjudicate unresolved objections collected asynchronously beforehand.
* **Exact team-report failure prevented:** **Zombie RFCs (endless comment threads with no closure)** — where engineering proposals collect dozens of conflicting comments across weeks without anyone owning the final call or deadline.
* **Practical diagnostic check:** Does the header state (1) Status (`Draft / In Review / Decided`), (2) Decision Owner, (3) Required Reviewers vs. Optional Readers, and (4) Feedback Deadline? If any of the four is missing, the doc risks stalling indefinitely.

---

### 1.4 Frontier AI Labs: Anthropic / OpenAI / DeepMind

#### 12. Model Cards & System Cards
* **Origin/Source:** Margaret Mitchell, Timnit Gebru et al., [*Model Cards for Model Reporting* (2019, arXiv:1810.03993)](https://arxiv.org/abs/1810.03993); evolved into frontier **System Cards** by [Anthropic](https://www.anthropic.com/system-cards), [OpenAI (e.g., GPT-4o System Card)](https://openai.com/index/gpt-4o-system-card/), and [Google DeepMind Model Cards](https://deepmind.google/models/model-cards/).
* **Core mechanism:** Standardized technical disclosure accompanying a trained model or deployed AI system, reporting intended/out-of-scope uses, disaggregated subgroup performance, safety/mitigation architecture, pre-deployment capability and risk evaluations, known failure modes, and post-mitigation residual risk.
* **Exact team-report failure prevented:** **Headline-benchmark masking of deployment risks** — where a single overall accuracy score conceals severe subgroup failures, out-of-distribution collapse, or missing guardrails at the system (not just weights) boundary.
* **Practical diagnostic check:** Does the report specify explicit **out-of-scope uses**, **disaggregated slice performance** (not just one grand mean), and distinguish **raw model** behavior from **full system** (prompt + tools + filters) behavior?

#### 13. Agent & Model Evaluation Reports
* **Origin/Source:** Anthropic Engineering ([*Demystifying Evals for AI Agents*](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)).
* **Core mechanism:** Separates four eval primitives — **Task** (input + success criteria), **Trial** (single stochastic run), **Transcript/Trace** (full tool-call & reasoning log), and **Outcome** (final verified environment state) — combining **code-based**, **model-based (calibrated)**, and **human** graders. Reports both **`pass@k`** (capability ceiling: succeeds ≥1 of $k$ trials) and **`pass^k`** (automation reliability: succeeds all $k$ trials), and pairs aggregate rates with transcript audits.
* **Exact team-report failure prevented:** **Stochastic illusion & grade-by-vibes** — where teams ship an unreliable agent based on a lucky single-run demo (`pass@1` noise) or unverified final-text appearance while the actual environment state is broken.
* **Practical diagnostic check:** For any stochastic/agentic eval report: (1) Are trial counts $k$ and variance/CIs shown? (2) Are outcomes verified against environment state rather than model self-reports? (3) Does the report state whether `pass@k` or `pass^k` matches the real production risk?

#### 14. Safety Governance, Threshold & Red-Team Readouts
* **Origin/Source:** Anthropic ([Responsible Scaling Policy v3](https://www.anthropic.com/news/responsible-scaling-policy-v3); [Frontier Red Team](https://www.anthropic.com/research/team/frontier-red-team)); OpenAI ([Preparedness Framework](https://openai.com/index/updating-our-preparedness-framework/); [Red Teaming Network](https://openai.com/index/red-teaming-network/)); Google DeepMind ([Frontier Safety Framework](https://deepmind.google/blog/introducing-the-frontier-safety-framework/)).
* **Core mechanism:** Pre-committed **"if-then" safety thresholds** (e.g., ASL tiers, Critical Capability Levels, Preparedness Risk Levels) evaluated before release using independent internal and external adversarial red teams. Readouts explicitly map observed adversarial attack success rates and elicitation headroom against mandatory deployment/mitigation gates.
* **Exact team-report failure prevented:** **Post-hoc goalpost moving under launch pressure** — where safety or reliability criteria are quietly softened right before ship date once inconvenient failure modes appear.
* **Practical diagnostic check:** Were pass/fail ship thresholds and escalation gates defined *before* running the evaluation, and were elicitation/red-team tests run by someone structurally independent of the model/feature builder?

#### 15. Interim Research Updates / Lab-Notebook Thread
* **Origin/Source:** Anthropic Mechanistic Interpretability & Alignment Science ([Transformer Circuits Thread](https://transformer-circuits.pub/); [Anthropic Alignment Science Blog](https://alignment.anthropic.com/)).
* **Core mechanism:** Lightweight, explicitly provisional technical notes (monthly updates, circuit vignettes, partial replications, negative results) published mid-investigation with clear epistemic status markers (what is verified vs. speculative, exact reproduction caveats) rather than waiting months for a polished paper.
* **Exact team-report failure prevented:** **Dark-tunnel research & duplicated dead ends** — where researchers go silent for quarters chasing polished wins while teammates independently re-run failed hypotheses or build on stale assumptions.
* **Practical diagnostic check:** Does an in-progress update explicitly label **epistemic maturity** (e.g., *Preliminary / Replicated / Negative Result*), document dead ends ruled out, and specify what observation would confirm or kill the current hypothesis?

---

### 1.5 Linear / Basecamp / GitLab (Async Velocity & Scope Discipline)

#### 16. Shape Up Pitches & Appetite
* **Origin/Source:** Basecamp / 37signals; Ryan Singer ([*Shape Up*](https://basecamp.com/shapeup); [Ch. 2: Appetite](https://basecamp.com/shapeup/1.1-chapter-02); [Ch. 6: Write the Pitch](https://basecamp.com/shapeup/1.5-chapter-06)).
* **Core mechanism:** Replaces open-ended time estimates with a fixed **Appetite** (the maximum time budget a problem is worth, e.g., 2-week small batch or 6-week big batch). Proposals are written as five-part **Pitches**: (1) Problem, (2) Appetite, (3) Solution (rough breadboards/fat-marker sketches—solved enough to de-risk, abstract enough to leave room for builders), (4) **Rabbit Holes** (technical traps patched upfront), and (5) **No-Gos** (explicit exclusions). Evaluated at a periodic Betting Table.
* **Exact team-report failure prevented:** **Infinite scope creep and waterfall over-specification** — where either under-defined tickets blow past deadlines into rabbit holes, or hyper-detailed specs strip engineers of agency to cut scope within a time budget.
* **Practical diagnostic check:** Does the proposal state a hard **time/resource appetite** (not just an open estimate), name the top 2–3 technical **Rabbit Holes**, and list explicit **No-Gos** that will be cut first if time runs tight?

#### 17. GitLab Handbook-First & Async-First Operating Model
* **Origin/Source:** GitLab All-Remote Operations ([GitLab Handbook](https://handbook.gitlab.com/handbook/); [Handbook-First Usage](https://handbook.gitlab.com/handbook/about/handbook-usage/); [Non-Linear Workday](https://handbook.gitlab.com/handbook/company/culture/all-remote/non-linear-workday/)).
* **Core mechanism:** Treats a version-controlled, public/searchable **Single Source of Truth (SSOT)** handbook as the operational engine—not an afterthought. Process changes happen *by proposing a Merge Request to the handbook first*, then linking the canonical URL in chat/issues rather than copy-pasting drifting summaries. Designed for global async collaboration without synchronous overlap.
* **Exact team-report failure prevented:** **Documentation rot and multi-truth fragmentation** — where policies and system facts diverge across Slack threads, slide decks, and outdated wikis, penalizing remote or different-timezone teammates.
* **Practical diagnostic check:** When a team convention, metric definition, or runbook changes, was the canonical SSOT page updated *in the same change* and linked out—or was the change only announced in Slack/chat?

#### 18. Linear Project Updates & Health/Blocker Reporting
* **Origin/Source:** Linear ([The Linear Method](https://linear.app/method/introduction); [How We Built Project Updates](https://linear.app/now/how-we-built-project-updates)).
* **Core mechanism:** Structured, cadence-driven (typically weekly), human-authored progress updates attached directly to live projects/initiatives. Each update requires an explicit health state (**On Track / At Risk / Off Track**), concise delta since the last update, surfaced blockers/scope changes, and links to underlying live issues—auto-feeding executive rollups without status meetings.
* **Exact team-report failure prevented:** **Status-meeting tax and "watermelon reporting"** — where projects stay superficially "green" in verbal standups until the deadline passes, or stakeholders constantly interrupt engineers in Slack asking "what's the status?"
* **Practical diagnostic check:** Does every recurring update force an explicit health signal (`On Track / At Risk / Off Track`), show only the *delta* since last period, and elevate blockers + owner/ask into the top 3 lines?

---

### 1.6 ThoughtWorks / Rust / Kubernetes (Versioned Technical Governance)

#### 19. Architecture Decision Records (ADRs) & MADR
* **Origin/Source:** Michael Nygard ([*Documenting Architecture Decisions*, Cognitect 2011](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions)); ThoughtWorks Technology Radar ("Adopt") ([thoughtworks.com](https://www.thoughtworks.com/radar/techniques/lightweight-architecture-decision-records)); [MADR standard](https://adr.github.io/madr/).
* **Core mechanism:** Immutable, numbered Markdown files checked directly into the code repo (`/docs/adr/`). Captures **Status** (`Proposed / Accepted / Deprecated / Superseded by ADR-XXXX`), **Context & Decision Drivers**, **Considered Options** (with pros/cons in MADR), **Decision**, and **Consequences** (both positive and negative). Past decisions are never silently overwritten; they are superseded by a new numbered ADR.
* **Exact team-report failure prevented:** **Amnesia-driven rewrites (Chesterton's Fence violations)** — where engineers tear out weird-looking code or re-adopt a failed architecture because nobody knows what constraints forced the original decision.
* **Practical diagnostic check:** Are ADRs stored *inside the repo* alongside the code they govern, immutable once accepted (changed only via a superseding ADR), and explicit about *negative* consequences accepted?

#### 20. Rust RFCs (Request for Comments)
* **Origin/Source:** Rust Project ([github.com/rust-lang/rfcs](https://github.com/rust-lang/rfcs); [The Rust RFC Book](https://rust-lang.github.io/rfcs/)).
* **Core mechanism:** Pre-implementation consensus process via GitHub Pull Requests against a central RFC repository. Standardized template requires Motivation, Guide-level Explanation, Reference-level Explanation, **Drawbacks**, **Rationale & Alternatives**, **Prior Art**, and **Unresolved Questions**. Decisions conclude via a formal **Final Comment Period (FCP)** with explicit team sign-off boxes and a 10-day objection window before merge.
* **Exact team-report failure prevented:** **Silent stealth launches and surprise breaking changes** — where high-impact API/platform changes ship without stakeholder review, or objections surface only after implementation is merged.
* **Practical diagnostic check:** Does the RFC separate *Guide-level* (user mental model) from *Reference-level* (corner cases/mechanics), explicitly list *Drawbacks* and *Unresolved Questions*, and enforce a time-boxed Final Comment Period before commitment?

#### 21. Kubernetes Enhancement Proposals (KEPs)
* **Origin/Source:** Kubernetes SIG Architecture ([github.com/kubernetes/enhancements/tree/master/keps](https://github.com/kubernetes/enhancements/tree/master/keps)).
* **Core mechanism:** Full-lifecycle engineering design and tracking artifact combining RFC + ADR + release readiness. Tracks an enhancement across `Alpha → Beta → GA` with explicit **Graduation Criteria**, **Test Plan**, **Rollback / Downgrade Strategy**, **Production Readiness Review (PRR)** questionnaire (feature gates, metrics, SLO impact, troubleshooting), and machine-readable metadata (`kep.yaml`).
* **Exact team-report failure prevented:** **Perpetual beta graveyards and un-rollbackable launches** — where features ship to alpha/beta with no observability, no upgrade/downgrade path, and no objective bar for promotion or deprecation.
* **Practical diagnostic check:** For any multi-stage platform or infra rollout, does the doc specify concrete **stage graduation criteria**, a **rollback/kill-switch plan**, and **observability/troubleshooting signals** *before* initial rollout?

---

## Part 2: Decision-Theoretic, Epistemic & Measurement Concepts for Shared Reports

#### 1. Value of Information (VoI)
* **Origin/Source:** Ronald A. Howard, [*Information Value Theory*, IEEE TSSC (1966)](https://doi.org/10.1109/TSSC.1966.300074); popularized in business measurement by Douglas W. Hubbard, *How to Measure Anything* (Wiley).
* **Core mechanism:** Quantifies the maximum amount worth spending (in compute, calendar days, or reviewer attention) to gather additional data before deciding, bounded by the Expected Value of Perfect Information (EVPI) and Expected Value of Sample Information (EVSI). Information has **zero value** unless it has non-zero probability of changing the chosen action.
* **Exact team-report failure prevented:** **Analysis paralysis and expensive vanity benchmarks** — running 2-week ablations or writing 15-page deep-dives on uncertainties that cannot plausibly change the go/no-go decision.
* **Practical diagnostic check:** Ask before running another experiment or adding a report section: *"Name two plausible outcomes of this measurement that would cause us to take two different actions."* If every plausible outcome leads to the same decision, VoI = 0—stop measuring and decide.

#### 2. Completed Staff Work (CSW)
* **Origin/Source:** Col. Archer L. Lerch, U.S. Army (*Army and Navy Journal*, Jan 29, 1942) ([govleaders.org full text](https://govleaders.org/completed-staff-work.php)).
* **Core mechanism:** The author investigates the problem end-to-end, coordinates with affected parties, weighs trade-offs, and presents a **single, complete, ready-to-execute recommendation** rather than a dump of raw options, half-baked fragments, or "what should we do?" prompts. The decision-maker's job is reduced to informed approval, rejection, or targeted challenge.
* **Exact team-report failure prevented:** **Upward delegation ("monkey-passing")** — where a report dumps unanalyzed logs, 5 unranked options, and open questions onto reviewers/leadership, forcing readers to do the author's synthesis live.
* **Practical diagnostic check:** Apply Lerch's test: *"If you were the final approver, could you sign this document as written and stake your reputation on executing it tomorrow?"* If it ends with *"Thoughts?"* instead of *"Recommended action: X; approve/object by Date Y,"* it is incomplete staff work.

#### 3. Construct Validity
* **Origin/Source:** Lee J. Cronbach & Paul E. Meehl, [*Construct Validity in Psychological Tests*, Psychological Bulletin (1955)](https://doi.org/10.1037/h0040957); brought to ML evaluation by Abigail Z. Jacobs & Hanna Wallach, [*Measurement and Fairness* (FAccT 2021 / arXiv:1912.05511)](https://arxiv.org/abs/1912.05511).
* **Core mechanism:** Evaluates whether an observed proxy metric actually measures the unobservable theoretical property ("construct") the team cares about (e.g., does "BLEU score" or "thumbs-up rate" actually measure "clinical accuracy" or "agent reliability"?), checked via convergent, discriminant, and ecological alignment against a nomological network.
* **Exact team-report failure prevented:** **Proxy-target mismatch / Goodharting** — celebrating a "+12% benchmark gain" when the metric fails to reflect actual user outcomes or can be gamed without solving the underlying problem.
* **Practical diagnostic check:** State the real-world construct in plain language and the exact metric used; then ask *"How could our metric go up by 15% while the real construct gets worse?"* If an easy gaming or divergence path exists, construct validity is weak and must be flagged explicitly.

#### 4. Operational Definition
* **Origin/Source:** Percy W. Bridgman, *The Logic of Modern Physics* (1927) ([Stanford Encyclopedia of Philosophy: Operationalism](https://plato.stanford.edu/entries/operationalism/)); W. Edwards Deming, *Out of the Crisis* (1986).
* **Core mechanism:** Translates any abstract label (*"reliable," "hallucination," "active user," "fast," "resolved"*) into an unambiguous three-part specification shared by all parties: (1) the exact **measurement procedure/test**, (2) the **criterion/threshold**, and (3) the **binary classification/decision rule** (pass/fail).
* **Exact team-report failure prevented:** **Silent definition drift and apples-to-oranges disputes** — where two teams report "98% accuracy" and "85% accuracy" on the same system because one excludes timeouts, retries, or abstentions from the denominator.
* **Practical diagnostic check:** Hand the report's metric formula/definition to two engineers independently and ask them to write the SQL or Python query for it. If their denominators, null-handling, or boundary rules could differ, the term lacks an operational definition.

#### 5. Reference Class & Null Baseline
* **Origin/Source:** Daniel Kahneman & Amos Tversky (1979); Bent Flyvbjerg, [*Curbing Optimism Bias... Reference Class Forecasting*, European Planning Studies (2008)](https://doi.org/10.1080/09654310701747936) & [*From Nobel Prize to Project Management* (arXiv:1302.3642)](https://arxiv.org/abs/1302.3642).
* **Core mechanism:** Anchors forecasts and performance claims in an **outside view**: (a) for schedules/costs/rollouts, the historical empirical distribution of comparable past projects (reference class) rather than inside-view best-case plans; (b) for experiments/models, a trivial **null baseline** (majority class, random, current production heuristic, zero-shot prompt) to prove real lift above baseline complexity.
* **Exact team-report failure prevented:** **Inside-view optimism bias and baseline-free vanity numbers** — claiming *"82% accuracy"* or *"4-week migration"* when a trivial regex scores 80% or the last six migrations took 11–18 weeks.
* **Practical diagnostic check:** Check every headline metric and timeline for an explicit anchor: *"Compared against what trivial null baseline, and where does this estimate sit in the empirical distribution of our last 5–10 comparable projects?"*

#### 6. Ceteris Paribus / Delta Framing
* **Origin/Source:** Scientific controlled experimentation; Ron Kohavi, Diane Tang & Ya Xu, [*Trustworthy Online Controlled Experiments* (Cambridge Univ. Press, 2020)](https://experimentguide.com/).
* **Core mechanism:** Isolates the causal effect of a single change by holding all other variables constant (*ceteris paribus*—identical dataset snapshot, prompt template, decoding seed/temperature, harness, traffic slice, time window) and reporting explicit **paired deltas** ($\Delta$ vs. control, with confidence intervals and sample-ratio checks) rather than unmatched absolute snapshots.
* **Exact team-report failure prevented:** **Confounded multi-variable attribution** — swapping the base model, system prompt, retrieval index, and eval subset simultaneously, then attributing a score jump to whichever component the author built.
* **Practical diagnostic check:** Build a 2-column diff table (`Control` vs. `Treatment`) listing model version, prompt, tools, eval set hash, judge version, and run date. If more than one row changed without a factorial ablation, causal attribution is invalid and must be labeled *"bundled comparison, unattributed."*

#### 7. Decision-Reversing Threshold / Sensitivity / Flip Count
* **Origin/Source:** Decision sensitivity analysis; Michael Walsh et al., [*The statistical significance of randomized controlled trial results is frequently fragile: a case for a Fragility Index*, J. Clin. Epidemiol. (2014)](https://pubmed.ncbi.nlm.nih.gov/24508144/).
* **Core mechanism:** Computes the exact **tipping point** or **flip count** — the smallest number of flipped eval examples, re-graded labels, dropped outliers, or shifted parameter assumptions (e.g., cost/latency weight, base rate) required to reverse the report's conclusion or flip a ship/no-ship decision.
* **Exact team-report failure prevented:** **Fragile false-certainty decisions** — shipping an architectural change or model checkpoint based on "+3% on 50 items" when flipping just 2 ambiguous judge labels eliminates or reverses the win.
* **Practical diagnostic check:** State explicitly: *"How many individual test cases, mislabeled items, or assumption shifts would flip our recommendation?"* If the flip count is smaller than the known grader error rate or missing/excluded item count, the decision is not supported by the data.

#### 8. Instrument Drift (& Criteria Drift)
* **Origin/Source:** Metrology & psychometrics; Shreya Shankar, J.D. Zamfirescu-Pereira et al., [*Who Validates the Validators? Aligning LLM-Assisted Evaluation of LLM Outputs with Human Preferences* (UIST 2024 / arXiv:2404.12272)](https://arxiv.org/abs/2404.12272).
* **Core mechanism:** Recognizes that measurement instruments themselves change over time: (a) **Instrument drift** — silent API model updates, judge prompt tweaks, telemetry schema changes, or benchmark contamination shift scores even when the target system is unchanged; (b) **Criteria drift** — human annotators evolve their definition of "good" as they inspect real outputs. Requires pinned instrument versions, canary benchmarks, and periodic judge-vs-human TPR/TNR recalibration.
* **Exact team-report failure prevented:** **Phantom regressions/improvements caused by a moving ruler** — celebrating or panicking over a trend chart where the judge model, tokenizer, logging pipeline, or rubric silently changed mid-series.
* **Practical diagnostic check:** Pin and log exact instrument hashes (judge model snapshot, rubric prompt hash, eval harness commit, parser version) in every report; verify whether the judge's TPR/TNR against a frozen human-labeled holdout set was re-checked after the last system or judge change.

#### 9. Calibration vs. Hedging
* **Origin/Source:** Sherman Kent, [*Words of Estimative Probability* (CIA *Studies in Intelligence*, 1964)](https://www.cia.gov/readingroom/docs/CIA-RDP93T01132R000100020036-3.pdf) ([CIA CSI Collected Essays](https://www.cia.gov/resources/csi/books-monographs/sherman-kent-and-the-board-of-national-estimates-collected-essays-2/)); Glenn W. Brier ([*Verification of Forecasts*, Monthly Weather Review 1950](https://doi.org/10.1175/1520-0493(1950)078<0001:VOFEIT>2.0.CO;2)); Philip Tetlock & Dan Gardner, *Superforecasting* (2015).
* **Core mechanism:** Separates **calibration** (assigning explicit probability bands or numeric confidence intervals that can be empirically scored via Brier/log score—events called 70% happen ~70% of the time) from **hedging** (defensive vague prose like *"serious possibility," "might," "could potentially"* that readers interpret anywhere from 20% to 80% and that shields authors from ever being falsified).
* **Exact team-report failure prevented:** **Probability-word misinterpretation and CYA prose** — where an author writes *"a rollout outage is possible"* meaning 5% risk while leadership reads 60% and halts launch (or vice versa).
* **Practical diagnostic check:** Replace uncalibrated modal verbs (*could, may, likely, serious risk*) on high-stakes forecasts with an explicit probability or standardized estimative band (e.g., *"~20% probability (10–30%)"*) plus the key assumption that would move it up or down.

#### 10. Evidence Hierarchy (Raw Traces vs. Aggregates vs. LLM Judges)
* **Origin/Source:** Evidence-Based Medicine hierarchies adapted to AI/ML engineering by Hamel Husain ([*A Field Guide to Rapidly Improving AI Products*](https://hamel.dev/blog/posts/field-guide/)), Shreya Shankar ([arXiv:2404.12272](https://arxiv.org/abs/2404.12272)), and Anthropic ([*Demystifying Evals for AI Agents*](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)).
* **Core mechanism:** Ranks evidentiary weight explicitly instead of treating all metrics equally:
  1. **Direct verified outcomes & audited raw execution traces** (deterministic assertions + open/axial error analysis of real failures — highest diagnostic truth).
  2. **Human-calibrated domain evaluations** (blinded expert labels with measured inter-rater agreement).
  3. **Validated automated / LLM-as-a-judge metrics** (calibrated against human golden sets with reported TPR/TNR and bias-corrected estimates).
  4. **Uncalibrated aggregates & off-the-shelf LLM-judge scores** (lowest weight; useful only as noisy directional smoke checks).
* **Exact team-report failure prevented:** **Dashboard illusion ("94% LLM-judge pass rate" hiding broken traces)** — where unvalidated aggregate scores obscure catastrophic failure modes that 20 minutes of reading raw traces would expose immediately.
* **Practical diagnostic check:** Does the report include (a) explicit evidence tiering for every reported number, (b) a failure taxonomy derived from inspecting raw traces, and (c) concrete linked failure transcripts alongside aggregate percentages?

#### 11. Selection / Survivorship Bias & Silent Omissions
* **Origin/Source:** Abraham Wald (1943, Statistical Research Group) documented in Marc Mangel & Francisco J. Samaniego ([*Abraham Wald's Work on Aircraft Survivability*, JASA 1984](https://doi.org/10.1080/01621459.1984.10478038)); Robert Rosenthal ([*The "File Drawer Problem" and Tolerance for Null Results*, Psychological Bulletin 1979](https://doi.org/10.1037/0033-2909.86.3.638)).
* **Core mechanism:** Accounts explicitly for **what did not survive the filter**: crashed runs, timed-out requests, unparseable model outputs, filtered users, discarded seeds/hyperparameter runs, and unpublished null experiments. Requires complete **denominator accounting** (started → filtered/failed → evaluated) and logging negative results.
* **Exact team-report failure prevented:** **Filtered-denominator inflation & cherry-picking** — reporting *"96% task accuracy"* while silently dropping the 18% of runs that hit context limits, tool timeouts, or JSON parse errors, or publishing only the 1 of 12 prompt variations that beat baseline.
* **Practical diagnostic check:** Audit the **funnel accounting** on every table/chart: `N_attempted = N_succeeded + N_failed + N_errored/excluded`. If `N_excluded` is missing or dropped from the denominator—or if the number of exploratory variants tested before selecting the winner isn't disclosed—flag selection bias immediately.

---

## Part 3: Async Team Communication & Review Ergonomics

### 3.1 Channel-to-Artifact Matrix

* **Name:** Channel-to-Artifact Discipline (Right Medium for Lifecycle & Half-Life)
* **Origin/Source:** Jason Fried / Basecamp ([*Is Group Chat Making You Sweat?*, 2016](https://medium.com/signal-v-noise/is-group-chat-making-you-sweat-744659addf7d)); [GitLab Communication Handbook](https://handbook.gitlab.com/handbook/communication/); [The Linear Method](https://linear.app/method/introduction).
* **Core mechanism:** Matches each message to the artifact whose **permanence, structure, and notification urgency** fit its half-life. Ephemeral chat routes pointers and urgent coordination; durable decisions, specs, work items, and stable knowledge live strictly in their canonical systems of record and are linked—never duplicated—in chat.
* **Exact team-report failure prevented:** **Context fragmentation and scrollback amnesia** — where architectural decisions are buried in 150-message Slack threads, mutable policies rot in slide decks, or active debates clutter read-only wikis.
* **Practical diagnostic check:** Pick the last 3 technical decisions your team made; can you open a single canonical URL for each (not a Slack permalink) that shows the context, final choice, and date? If not, channel discipline has broken down.

| Channel / Artifact | Primary Job (What Belongs Here) | Expected Half-Life | What Breaks When Misused |
| :--- | :--- | :--- | :--- |
| **Chat (Slack / Teams)** | Urgent incident triage, quick clarifications, social bonding, and **pointers/links** to canonical artifacts. | Minutes–hours | **Decision burial & maker burnout:** creates "always-on" anxiety, fragments deep work, and traps rationale in unsearchable scrollback. |
| **Wiki / Notion / Handbook** | Stable **Single Source of Truth (SSOT)**: runbooks, onboarding, system architecture overview, team norms, metric definitions. | Months–years | **Stale graveyard or noisy scratchpad:** breaks when treated as a chronological feed, left unowned without review dates, or duplicated across pages. |
| **Issue Tracker (Linear / Jira / GitHub Issues)** | Scoped, actionable execution units with single DRI, acceptance criteria, status, blockers, and project health updates. | Days–weeks | **Spec-less backlog bloat:** breaks when used as an unshaped wish list or to debate sprawling cross-team architecture instead of bounded work. |
| **PR / Merge Request** | Implementation-level verification: code correctness, tests, local readability, small-scope invariants, and ADR/handbook sync. | Hours–days | **Late-stage architecture war:** breaks when fundamental design disagreements surface *after* code is written, causing sunk-cost friction. |
| **RFC / Design Doc / ADR** | **Pre-decision** alignment on non-trivial trade-offs (RFC/Design Doc) and **immutable post-decision** rationale (ADR) versioned near code. | Months–years (frozen record) | **Zombie docs or rubber-stamp theater:** breaks when written for trivial two-way doors (bureaucracy) or skipped for one-way doors (rework). |
| **Slide Deck** | Live visual storytelling, executive/external keynotes, spatial architecture diagrams accompanying a live narrator. | Single meeting | **Dense-logic camouflage:** breaks when mailed asynchronously as a standalone decision report ("slideument")—hides assumptions and nuance behind bullets. |

---

### 3.2 Review Modes & Psychological Safety

* **Name:** Explicit Review Modes & Psychologically Safe Critique
* **Origin/Source:** Amy Edmondson, [*Psychological Safety and Learning Behavior in Work Teams*, ASQ (1999)](https://doi.org/10.2307/2666999); Google re:Work ([Project Aristotle](https://rework.withgoogle.com/intl/en/guides/understand-team-effectiveness)); Atlassian ([*30/60/90 Feedback Framework*](https://www.atlassian.com/blog/innovation/avoid-the-seagull-effect-30-60-90-feedback-framework)); [Google Engineering Practices](https://google.github.io/eng-practices/); Lara Hogan ([feedback norms](https://larahogan.me/blog/performance-reviews-should-be-unsurprising-fair-and-motivating/)).
* **Core mechanism:** Pairs high psychological safety (interpersonal risk-taking without career/social penalty) with **explicitly declared review contracts** at the top of every shared artifact—stating the exact maturity gate (e.g., 30% direction / 60% draft / 90% polish) and review mode (**FYI Share**, **Open Review Invitation**, **Targeted Decision Sign-off**, or **Blameless Postmortem**). Protects against three symmetric pathologies:
  1. *Avoiding rubber-stamping:* Require reviewers to answer a specific falsification prompt (*"What assumption here is most likely to fail in prod?"*), ban silent passive approvals on Type 1 decisions, and separate author status from technical merit.
  2. *Avoiding offloading author work:* Enforce Completed Staff Work—authors must bring a concrete recommendation, explicit trade-off table, and pre-identified open questions, never dumping raw notes on reviewers to synthesize.
  3. *Avoiding over-directing reviewers (seagull management / bikeshedding):* Declare scope boundaries by maturity stage (30/60/90) so reviewers don't nitpick wording at 30% or swoop in to overturn architecture at 90%, while keeping critique directed at *specific risks/contracts* rather than scripting reviewer agreement.
* **Exact team-report failure prevented:** **Performative review theater** — where ambiguous shares either elicit meaningless *"LGTM"* rubber stamps, offload unformed homework onto peers, or trigger late-stage "seagull" rewrites that destroy psychological safety.
* **Practical diagnostic check:** Check the top 5 lines of any shared doc: does it state **(1) Review Mode** (`FYI / Open Review / Targeted Sign-off / Postmortem`), **(2) Maturity Stage** (`30% / 60% / 90%`), **(3) Specific Risk/Question to Probe**, and **(4) Response Deadline & Default Action if Silent**?

| Review Mode | Author's Obligation | Reviewer's Obligation | Primary Failure Mode | Guardrail |
| :--- | :--- | :--- | :--- | :--- |
| **FYI Share** | Self-contained 3-line TL;DR + canonical link; explicitly state *"No action needed."* | Read asynchronously if relevant; do not derail settled Type 2 choices unless spotting a severe unmitigated risk. | **Fake FYI (stealth railroading):** marking a contentious Type 1 decision "FYI" to dodge legitimate critique. | Reserve FYI strictly for outcomes already decided by rightful owner or reversible local updates. |
| **Open Review Invitation (30%/60%)** | Present clear problem, draft recommendation, known weak spots, and explicit out-of-scope polish boundary. | Challenge assumptions, surface blind spots, flag alternatives; label non-blocking remarks `Nit:`. | **Author offloading** (raw brain-dump) or **bikeshedding** (copy-editing at 30%). | Require a concrete thesis + top 3 open questions before inviting broad review. |
| **Targeted Decision Sign-off (60%/90%)** | Completed Staff Work: full evidence, trade-offs, rollback plan, explicit named Approver(s) and deadline. | Active verification of domain-specific risk (security, scale, eval validity) before explicit sign-off—no blind LGTM. | **Rubber-stamping** under deadline pressure or **90% seagull veto** reopening settled direction. | Name specific sign-off domains per reviewer; require written rationale for any block. |
| **Blameless Postmortem** | Objective timeline, quantified impact, systemic 5-Whys, "where we got lucky," tracked remediations. | Probe systemic gaps, missing guardrails, and detection latency—never individual fault. | **Blame-shifting / defensive scrubbing** that suppresses root causes and hides near-misses. | Peer-review draft specifically for blame language before wider publication. |

---

### 3.3 High-Leverage Decision & Stress-Testing Protocols

#### 1. Pre-mortem
* **Origin/Source:** Gary Klein, [*Performing a Project Premortem*, Harvard Business Review (Sept 2007)](https://hbr.org/2007/09/performing-a-project-premortem).
* **Core mechanism:** Held *after* a plan is drafted but *before* launch/execution. The facilitator announces: *"Imagine it is 6 months from now and this project has failed spectacularly."* Every participant **independently** writes down plausible failure narratives for 5–10 minutes (leveraging *prospective hindsight* to bypass optimism bias and social conformity), then shares round-robin starting with the quietest/most junior voices to produce concrete pre-launch mitigations.
* **Exact team-report failure prevented:** **Groupthink optimism and suppressed dissent** — where teammates sense a fatal flaw during planning but stay silent to avoid looking "unhelpful" or "not a team player."
* **Practical diagnostic check:** Did participants write failure modes *independently in silence before* group discussion (preventing anchoring on the senior person's view), and did the top 3 failure scenarios turn into tracked pre-launch guardrails or kill-switches?

#### 2. Red-Teaming
* **Origin/Source:** U.S. military/intelligence tradecraft; Micah Zenko, *Red Team: How to Succeed by Thinking Like the Enemy* (2015) ([CFR Book Guide](https://www.cfr.org/education/teach/book-guides/red-team-how-succeed-thinking-enemy)); operationalized in AI by [Anthropic Frontier Red Team](https://www.anthropic.com/research/team/frontier-red-team) and [OpenAI Red Teaming Network](https://openai.com/index/red-teaming-network/).
* **Core mechanism:** Assigns a structurally independent adversarial team (human experts and/or automated attackers) explicitly rewarded for breaking the system, invalidating core assumptions, or exploiting edge cases—operating outside the builder's incentive structure and reporting directly to leadership/ship-gates.
* **Exact team-report failure prevented:** **Builder confirmation bias ("grading your own homework")** — where the team that built a model, security control, or strategy unconsciously writes gentle tests that confirm their mental model.
* **Practical diagnostic check:** Is the red team incentivized and evaluated on *finding real failures* rather than hitting the launch date, and do they have direct escalation authority when critical failures remain unmitigated?

#### 3. One-Way vs. Two-Way Door Decisions (Type 1 vs. Type 2)
* **Origin/Source:** Jeff Bezos, [Amazon 2015 Letter to Shareholders](https://s2.q4cdn.com/299287126/files/doc_financials/annual/2015-Letter-to-Shareholders.PDF).
* **Core mechanism:** Classifies every decision upfront by **reversibility and blast radius**: **Type 1 (One-Way Doors)** are irreversible or hugely costly to undo (public APIs, data schemas, safety releases, pricing models) and demand heavy async RFCs, pre-mortems, and formal sign-off; **Type 2 (Two-Way Doors)** are cheaply reversible (internal flags, prompt experiments, UI copy) and should be decided locally at high speed by small teams with lightweight or post-hoc FYI updates.
* **Exact team-report failure prevented:** **Process-to-risk mismatch** — either applying heavyweight 6-pager/RFC bureaucracy to trivial reversible choices (organizational paralysis) or casually shipping irreversible schema/API bets via Slack (catastrophic rework).
* **Practical diagnostic check:** Tag every proposal explicitly as `Type 1 (One-Way)` or `Type 2 (Two-Way)` and write one sentence explaining *the concrete rollback cost and time*. If rollback takes <1 hour with zero external contract breakage, do not gate it behind a multi-week RFC committee.

#### 4. Disagree-and-Commit
* **Origin/Source:** Andy Grove (Intel management practice); popularized and codified by Jeff Bezos in the [Amazon 2016 Letter to Shareholders](https://www.aboutamazon.com/news/company-news/2016-letter-to-shareholders).
* **Core mechanism:** Separates **vigorous pre-decision debate** from **unified post-decision execution**. Once the designated decision owner makes a call despite remaining disagreement (especially on asymmetric-conviction bets), dissenters record their specific objections briefly in the decision log, then commit full execution energy without passive resistance—and pair the commitment with an objective review trigger/checkpoint to revisit if reality validates the dissent.
* **Exact team-report failure prevented:** **Consensus paralysis and passive-aggressive sabotage** — where teams either burn weeks trying to persuade the last holdout ("exhaustion-based consensus") or quietly slow-walk execution after losing an argument.
* **Practical diagnostic check:** When a contentious decision closes without unanimity, (1) is the dissenting risk recorded cleanly in 2–3 sentences in the ADR/doc (so the dissenter feels genuinely heard), and (2) is there a specific observable trigger/metric that would reopen the decision?

#### 5. Decision Ownership Frameworks: RAPID / DACI / RACI
* **Origin/Source:** **RAPID** — Bain & Company, Paul Rogers & Marcia W. Blenko, [*Who Has the D?*, HBR (Jan 2006)](https://hbr.org/2006/01/who-has-the-d-how-clear-decision-roles-enhance-organizational-performance) ([Bain Insights](https://www.bain.com/insights/who-has-d-how-clear-decision-roles-enhance-organizational-performance/)); **DACI** — popularized by Intuit & [Atlassian Team Playbook](https://www.atlassian.com/team-playbook/plays/daci) ([Atlassian DACI Guide](https://www.atlassian.com/blog/teamwork/daci-method-for-better-project-decisions)); **RACI** — classic project-management responsibility charting (PMI / Cleland & King).
* **Core mechanism:** Explicitly assigns non-overlapping decision or execution rights in the document header so there is **exactly one final decision-maker** and clear boundaries between advisory input and formal veto power.
* **Exact team-report failure prevented:** **Diffusion of responsibility ("death by committee") and hidden pocket vetoes** — where 8 stakeholders assume someone else owns the call, or an uninvolved function swoops in at launch claiming veto authority.
* **Practical diagnostic check:** Inspect the decision-roles block at the top of the doc: Is there **strictly ONE** `D` (RAPID) / `A` (DACI / RACI)? Are `Agree` (veto) roles strictly limited to genuine legal/security/platform gatekeepers rather than everyone who has an opinion (`Input`/`Contributor`)?

| Framework | Primary Scope | Roles Defined | Single Final Owner | Best Used For |
| :--- | :--- | :--- | :--- | :--- |
| **RAPID** (Bain) | High-stakes cross-functional / strategic decisions | **R**ecommend, **A**gree *(formal veto)*, **P**erform, **I**nput, **D**ecide | **D** (Decide) | Type 1 org-wide choices where legal/security/exec veto rights must be explicitly separated from advisory input. |
| **DACI** (Intuit / Atlassian) | Fast-moving product & engineering decisions | **D**river, **A**pprover, **C**ontributor, **I**nformed | **A** (Approver) | RFCs, design docs, and product specs where a single **Driver** shepherds synthesis to a single **Approver**. |
| **RACI** (PMI) | Ongoing operational execution & task workflows | **R**esponsible *(does work)*, **A**ccountable *(owns outcome)*, **C**onsulted, **I**nformed | **A** (Accountable) | Runbooks, incident response, release checklists, and repeatable cross-team delivery processes (weaker for one-off strategic choices). |

---

## Quick Synthesis: Minimal High-Rigor Team Report Checklist

For any shared technical or research report aiming to combine these gold standards, verify these 7 gates before publishing:
1. **Header Contract (Stripe / DACI / Review Modes):** Use `30/60/90` maturity and `Type 1 / Type 2` reversibility as internal framing tools, and render the shared header in plain stakeholder language matched to the review mode (`FYI`: finding + consequence only; `Feedback`: proposal + trade-off; `Sign-off`: authorized approver, deadline, rollback guardrail when operational, default = wait unless pre-authorized).
2. **Completed Staff Work & VoI:** Leads with a 3-line executive delta + single recommendation; every included chart/experiment actually informs the decision.
3. **Zero Weasel Words & Calibrated Uncertainty (Amazon / Sherman Kent):** Every magnitude claim carries exact numbers, units, and denominators; forecasts use explicit probability bands rather than hedges.
4. **Ceteris Paribus, Reference Class & Operational Definitions (Kohavi / Flyvbjerg / Deming):** Compares apples-to-apples against a named null baseline and historical reference class, with unambiguous metric definitions and pinned instrument/judge versions.
5. **Evidence Tiering, Funnel Accounting & Flip Count (Anthropic / Husain / Walsh / Wald):** Reports full `N_attempted → N_excluded → N_evaluated`, links raw failure traces behind aggregates, and states how many flipped items would reverse the verdict.
6. **Pre-mortem, Non-Goals & Alternatives Rejected (Google / Shape Up / Klein):** Explicitly records Non-Goals, Rabbit Holes, at least two rejected alternatives, and top failure modes with mitigations/rollback plans.
7. **SSOT Placement (GitLab / Nygard ADR):** Published in the right canonical artifact (Repo ADR / RFC / Project Update / Wiki)—linked in Slack, never buried in Slack.
