# Document purpose and reading order

When will readers open the document, and when can they stop reading? A page called “Meeting materials” may need to compare options or propose a change if the reader uses it to prepare for a decision.

- **Purpose.** Distinguish a record of events, a proposed action and instructions for carrying it out.
- **First question.** Find the evidence that answers it. A decision needs a clear choice up front. A lookup needs entries readers can tell apart.
- **Next question.** Does the first answer call for a comparison, a cause or a next action? Include the sections the reader needs to follow that reasoning.
- **Multiple documents.** Choose the opening and order separately for each, even when they share terminology or a required format. Within one document, answer the primary question first and give tasks people look up independently their own headings or links.

For an unfamiliar form, consult a public example in [writing sources](https://github.com/gigio1023/gigio-skills/blob/main/docs/writing-sources.md). A brief record can omit details that a guide needs to explain a mechanism or a proposal needs to justify a choice.

## Contents

- [Evaluation results](#evaluation-results), [meeting minutes](#meeting-minutes), [standard](#standard)
- [Operating instructions](#operating-instructions), [comparative review](#comparative-review), [plan](#plan)
- [Message](#message), [other forms and detailed guidance](#other-forms-and-detailed-guidance)

## Seven openings from the same facts

In this synthetic example, the team exported each of the same 20 order files once per method in a test environment. Median export time was 8 seconds with the current method and 5 seconds with the new one. The team took no production measurements. At the meeting, the team agreed to use the new method only in the test environment and decide on production at the next review. A production change requires recorded approval. The tester agreed to check the error counts by Friday.

### Evaluation results

> Median export time fell from 8 seconds to 5 seconds in a test using the same 20 order files once per method. The test did not isolate why, and production performance remains unmeasured.

- Put the two comparable values together with what explains the difference, or say that the cause is unknown. Follow with the conditions and the limits of the comparison.
- One comparison supplies neither an estimate of run-to-run variability nor a cause. See [measurements](measurements.md) and [technical reports](#technical-report-or-experiment-report).

### Meeting minutes

> The team agreed to use the new export method only in the test environment.
>
> - The tester will check the error counts by Friday.
> - The team will decide on production use at the next review.

- Separate decisions from follow-up work. Keep only the discussion needed to understand a choice. Distinguish what someone said, what the group considered and what it decided.
- Collect open questions in one place. Check the meeting date if readers need a calendar date for “Friday.” Never guess an owner or deadline.

### Standard

> Changing the order export method in production requires recorded approval.

- Lead with the scope and rule. Follow with examples, boundary cases, exceptions and reasons. A measured value becomes an approval criterion only through an explicit decision.
- Identify an unadopted proposal in both heading and text. Use a [decision record](#architecture-decision-record) to explain the reasons for an earlier choice.

### Operating instructions

> Before changing the production export method, check the approval record. The current decision covers the test environment only.

- Put prerequisites above the steps. Give actions in order with observable checks and conditions for stopping or rolling back, as far as the sources allow.
- These facts supply no switch command or recovery procedure. For a complete runbook, find the operating instructions or identify the missing steps. See [runbooks and references](#project-overview-reference-or-runbook).

### Comparative review

> The new method was faster in the test environment. Reliability remains an open question until the error counts are available.

| Export method | Median time per file | Error count |
| --- | ---: | --- |
| Current | 8 s | Pending |
| New | 5 s | Pending |

- Lead with the criteria that matter and the limits of the comparison. Compare options on the same dimensions. Mark gaps where they affect the comparison.
- If asked to recommend an option, explain which constraint would change the choice and why. A survey can leave the choice open.

### Plan

> The tester will check the error counts by Friday so the team can decide at the next review whether to use the new method in production.

- Name the deliverable and the result someone can verify. Order the work by dependency. Keep deadlines, roles, completion criteria and outstanding decisions distinct. Production use still awaits a decision.
- For external commitments and priorities, see the [delivery brief](#delivery-brief).

### Message

> We’ll use the new export method in the test environment only. We’ll check the error counts by Friday and decide on production use at the next review.

- Shape it by what it does. A share is one line of context and the link. A review invitation adds thanks and an open door, such as “Comments from anyone are welcome, and I’m happy to walk through it together.” A favor puts the reason before the ask. A decision request states the question, your proposal and what happens by default. Numbers and methods stay behind the link unless one number is the news.
- In a [reply](#comment-or-reply-in-a-thread), answer the question first and link the evidence where it matters. Permission to draft a message does not authorize sending it.

## Other forms and detailed guidance

A design proposal presents options and evidence for a choice. A decision record preserves the constraints and choice at the time. An incident record may depend on exact chronology.

- [Guide or explanation for a new reader](#guide-or-explanation-for-a-new-reader)
- [Decision memo or proposal](#decision-memo-or-proposal)
- [Post, essay, or personal account](#post-essay-or-personal-account) and [long-form prose](#long-form-prose-essays-guides-and-deep-reports)
- [Technical report or experiment report](#technical-report-or-experiment-report)
- [Interim research report or review request](#interim-research-report-or-review-request)
- [Design proposal, RFC, or enhancement proposal](#design-proposal-rfc-or-enhancement-proposal)
- [Delivery brief](#delivery-brief)
- [Architecture or mechanism explanation](#architecture-or-mechanism-explanation)
- [Architecture decision record](#architecture-decision-record)
- [Incident report or postmortem](#incident-report-or-postmortem)
- [Periodic review or progress report](#periodic-review-or-progress-report)
- [Project overview, reference, or runbook](#project-overview-reference-or-runbook)
- [Comment or reply in a thread](#comment-or-reply-in-a-thread)

## Guide or explanation for a new reader

Open with the task or problem that gives the concept a use. Introduce just enough background for the first example, then explain the next distinction where it matters. A beginner may need a familiar term defined. An experienced reader may need only its unusual local meaning.

Place prerequisites before the relevant actions. Supply enough context to use an example and distinguish illustrative output from verified behavior. Pair a visual with a short explanation of the mechanism so readers understand why the components interact as shown. Save exhaustive definitions for a reference.

Stop when the reader can do the task or explain the concept. Add a recap only if it helps them retain or apply what they learned.

## Decision memo or proposal

Identify the decision, recommendation or requested change early. Give the reasons needed to assess it, compare credible alternatives on common dimensions and name the constraint that decides this case. Keep uncertainty that could change the choice.

Include ownership, timing, cost and follow-up when they matter and the evidence supplies them. Distinguish recommendation, approval and implementation. A short memo may need only a few paragraphs.

## Post, essay, or personal account

Use the requested voice and the author’s perspective. A scene, question, example or claim can give the reader a reason to continue. Develop the particular point the writer makes about the topic.

Keep details, asides and deliberate repetition that advance the account or carry the writer’s voice. Cut generic claims of importance and closing advice the piece never earned. Separate personal experience or opinion from established facts. Attribute quotations. Preserve the narrator’s actual experience and degree of certainty.

## Long-form prose (essays, guides and deep reports)

Long-form writing succeeds on sustained line of inquiry and prose momentum rather than compression into bullet points. For the full Diátaxis four-quadrant split gate, Gibson `관형절 중첩` unpacking, Hayakawa abstraction ladder, Williams topic strings, multi-paragraph Korean/English before→after worked studies, and the six-point long-form cold-reader rubric, read [long-form craft](long-form-craft.md).

- **Evolving through-line.** Give the piece one driving question or tension that develops from section to section. Each section resolves one sub-question in a way that creates the need for the next; if adjacent sections can be shuffled freely without breaking reasoning, you have a topic inventory, not an argument.
- **Concrete before abstract (ladder of abstraction).** Anchor each abstract mechanism, principle or failure mode in a concrete example, trace, code excerpt or measured case before generalizing. Never stack three abstract paragraphs without an observable referent.
- **Connected prose over bullet soup.** Develop reasoning, trade-offs and narrative in continuous paragraphs. Use bullets or tables inside long-form strictly for parallel enumerations or multi-attribute lookups, never as a shortcut for connecting ideas.
- **Paragraph progression and topic strings.** Keep one controlling idea per paragraph. Open each paragraph from the established context of the last (given-new) so transitions grow out of logic ("That assumption fails when...") instead of meta-signposting ("Now let us look at...") or mechanical section-end recaps.
- **Cadence and earned ending.** Vary sentence length and clause rhythm naturally—pairing a crisp claim with a fuller causal or contrastive sentence—to avoid uniform AI monotony. Stop when the final point lands; cut formulaic "in summary / looking ahead" closings.

## Technical report or experiment report

Open with the question, the strongest supported result and what produced it, including a negative result or unresolved comparison. Explain what was tested, what happened, why the observation matters and what it changes.

Connect the hypothesis or engineering question to the intervention, conditions, observed result and warranted interpretation. Include workload, baseline, version, trial unit and exclusions where they change the reading. Separate a proposed explanation from the observation. An ablation estimates a component’s contribution under the tested conditions.

Explain where the workload represents actual use and where it falls short. A synthetic microbenchmark can isolate a mechanism. An end-to-end claim needs evidence about the full path. Include contrary results and side costs that a single aggregate might hide. Preserve enough method detail for an audit or rerun and link full configurations and raw results when sharing is authorized.

End with the engineering implication or the next test that can distinguish competing explanations. If a recommendation is requested, give it and identify the observation that would reverse it. [MapReduce](https://research.google/pubs/mapreduce-simplified-data-processing-on-large-clusters/) separates programming model, implementation, configuration and experiments. [Circuit Tracing](https://transformer-circuits.pub/2025/attribution-graphs/methods.html) separates the proxy model, validation and method-specific failures.

## Interim research report or review request

Colleagues read an interim update to judge whether the direction still holds and what needs their input. Open with a standalone summary: what was tried and how it was built, the problem it exposed and the change it suggests. Say how far a pilot of this size can support a claim.

- **Body.** Give one section per claim, with the evidence that carries it. Present decision-changing experiments as a causal chain: the question, what changed in data or conditions, the result and the design consequence. Name the base setup once and describe each variant by what changed from it. Collapse secondary runs into one compact table with run counts that accounts for every system tested and says why any is left out. Give unexpected or contrary results clear space alongside expected ones.
- **Status.** Separate what the team agreed, what the author chose provisionally to keep moving and what is proposed. Rank provisional choices by consequence and give the reason and evidence for each.
- **Limits.** State beside each headline number whether it supports decisions or is only a development check; place broader limits once in a dedicated limits list.
- **Open items.** Settle what the author can settle and report it as the current choice. For the few items only the group can decide, give the situation, your default and what would change it, worded as something to settle together. Leave what to review to the reviewer.
- **Appendix.** Keep full model and configuration tables, cost breakdowns, definitions and per-run scores here so readers never need the appendix to follow the main argument.

## Design proposal, RFC, or enhancement proposal

State the current behavior or constraint, the proposed change and the reason for it. Explain enough of the mechanism to expose trade-offs in responsibilities, interfaces, state, data flow, compatibility and failure handling.

When useful, show a concrete example before the exact interface. Specify what the example cannot settle, including ordering, lifetime, ownership, concurrency, errors and migration. Keep the guide and specification consistent. Rust RFC 2394 illustrates this structure with historical syntax.

Compare credible alternatives, including the status quo where appropriate, against the same constraints. Give each option's advantage before explaining why another fits better. Use weights only when the decision justifies them.

Put compatibility notes beside the changed interface and include migration or rollback steps where readers must act. Include non-goals when a template requires them or readers could otherwise make a consequential mistake. Borrow relevant production-readiness questions from projects such as Kubernetes without importing unrelated approval or release procedures.

For each unresolved design question, name the evidence or decision needed to answer it. Keep speculative features separate. Preserve proposal status, decision history and superseding records. Check implementation independently of whether the document has merged.

## Delivery brief

When a customer commitment or deadline governs product work, give builders, decision makers and the accepting role a short page stating the promise, deadline and acceptance criteria. Link to the design for implementation and to the plan for execution. Keep the requirements specification and user stories separate.

- **Outcome and decision.** What changes for the customer, and which role needs to decide?
- **Workflow.** How does the affected part of the workflow run today, and how will it run after delivery?
- **Promised behavior and exclusions.** What can someone observe at acceptance? Which plausible expectations fall outside the commitment?
- **Priorities and deadline.** What takes priority if time runs short, and which commitment sets the date?
- **Acceptance.** What evidence demonstrates each promise, and which role accepts it? Examples include a run on named data, an evaluation under stated conditions or a walkthrough.
- **Open decisions.** What remains undecided, what does it block and who settles it?
- **Links.** Include the technical design and the plan or tracker project.

Describe promises in terms the user can observe. If feasibility depends on an unmeasured assumption, keep the promise open until a measurement or the accepting role settles it. When design, evidence or timing changes what can be delivered, revise the commitment, exclusions, priorities and open decisions together. For learned or judged behavior, name the metric, data and measurement conditions.

## Architecture or mechanism explanation

Start at the boundary relevant to the question. Name the components on a representative request, record or job path and trace their responsibilities through it.

Explain what stays invariant and what changes. Identify durable and in-memory state, transfers of ownership, repeatable actions and behavior during dependency failures. Distinguish control flow from data movement. Show trust boundaries and the actual authorization checks where access governs an interaction.

Use consistent names across code and reader-facing material. Check the implementation before describing current behavior from an earlier design.

## Architecture decision record

Record the question, constraints at the time, options considered, choice, reasons and consequences. Include a real drawback so the next maintainer can weigh it. Use “We chose X because Y” only for an actual decision. Mark proposals accordingly.

Preserve accepted records and supersede them through the project’s process. Keep later benchmarks and full system designs separate. [MADR’s own format decision](https://adr.github.io/madr/decisions/0000-use-markdown-architectural-decision-records.html) makes the question, options and outcome easy to inspect.

## Incident report or postmortem

A factual record may need only concise observations, chronology, grouped findings and response actions. Leave unsupported causes, recommendations and prevention plans out. An explanatory postmortem also needs causal reasoning and corrective actions grounded in evidence.

Lead with the affected service or behavior, user-visible impact, known duration and recovery state. Distinguish the trigger from the conditions that allowed the incident. Trace the sequence and mark suspected links as such.

Include detection, diagnosis, mitigation, recovery and consequential decisions. Preserve time zones and distinguish event time from the time responders learned of it. Skip routine activity. Explain the evidence linking a change to recovery before crediting it as the fix.

Where corrective actions are in scope, tie each to the mechanism or detection gap and an observable completion condition. For “improve monitoring,” specify the signal and response. Preserve accountability without assigning blame. The fictional Google SRE teaching example separates impact, cause, trigger, resolution, actions and timeline.

## Periodic review or progress report

Open with the consequential change or unresolved issue. Connect the previous action to the current observation, comparison and proposed next step. A few paragraphs may suffice, with a dashboard for deeper exploration.

Tie commentary to the period and population it describes. Link evidence recipients can access. Keep changed definitions and missing observations beside the affected comparison. Distinguish an observation, a working hypothesis and the next investigation until the evidence supports a cause. Organize by the work under review and explain metrics where they matter.

## Project overview, reference, or runbook

A project overview explains the purpose, context, entry points and first useful task. Give newcomers enough context to start and link to the canonical code, API and maintenance documentation for changing details.

A reference supports exact lookup of a field or parameter, its type, valid values, default, effect and possible errors. Show interactions and required conditions at the point of use.

A runbook starts with a symptom or task. State prerequisites before the action they govern, give the operation, describe the observable result and explain what to do on failure. Distinguish inspection from changes. Identify untested examples. Keep credentials and private environments out of public examples.

## Comment or reply in a thread

A colleague reading a pull request, issue, advisory or review thread already has the background. Answer the question or add the new fact in a few plain, conversational sentences. Save formal prose for the document. Skip headings, a recap and repeated context. A brief courtesy is fine.

Link the commit, run or file that supports the answer. If new evidence needs more than a few sentences, put the explanation in the document or an authorized attachment and point to it in the reply.

For a new post in a team channel, inspect its last 20 messages and match how members actually post: title shape, heading style, bullet grammar and length. Put one finding in each bullet, leave numbers, methods, caveats and file inventories to the attachment unless a number is the news, and ask only what the channel must decide. For a genre outside the team, such as an academic email or a review in an unfamiliar project, first read that community's published etiquette and three to five real examples. Before sending, compare the draft beside two recent channel posts and rewrite if its structure or length stands out.

Wikipedia’s editor guide to [AI use in comments](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_use_in_comments) describes a customer-service tone in revision 1387778157. In a thread, watch for letter-style greetings and sign-offs, assurances of good faith, “happy to” offers, requests for feedback and long replies split into titled sections. An email, first contact or review invitation keeps the greeting and thanks its genre expects.
