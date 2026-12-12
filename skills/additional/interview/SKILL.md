---
name: interview
description: >
  Give a one-pass assessment of consequential blind spots or interview the user toward a confirmed brief, only on request. Use for "what am I missing?", "interview me", "grill me on this plan", "내가 놓친 게 뭐야?", "인터뷰해줘", "질문하면서 정리해줘". NOT for comparing technical designs (design-exploration) or writing an implementation plan (work-plan).
---

# Interview

Use the mode the user requested. A request to surface blind spots gets one pass. Only an explicit request for sustained questioning starts interview rounds. Neither mode authorizes implementation on its own.

## Blind spots

Read the relevant artifacts and prior decisions first. Ask how a sound-looking result could still disappoint, who depends on it, which assumptions both sides share, and which costs or compatibility choices are hard to reverse. Look for an alternative the user may have missed. For unfamiliar work, check comparable cases and current sources within the task's scope.

Lead with the finding most likely to change the decision, its evidence and your recommendation. Check discoverable facts and run cheap authorized measurements. For a remaining uncertainty, name the smallest useful observation and what each outcome would change. Group only consequential user decisions, with options and a recommendation, in one early batch. If none remain, say so and finish. Keep unaccepted recommendations open. Continue any separately authorized work that does not depend on an answer.

## Before asking

- Ground on the conversation, files, repository, and prior artifacts; never make the user repeat what can be inspected.
- Gauge where the user is (a hunch, a draft, a near-final plan) and what they know. State the inference in a line so they can correct it.
- Start from the work itself. For systems and research, ask which outcome would change direction and what evidence would count. For a feature, identify the intended user and outcome. For a rollout, clarify compatibility and ownership.
- Apply the blind-spot check before the first round. With rich prior material, summarize what is confirmed, inferred, ambiguous and left for the user to decide.

## Rounds in dependency order

Map the open decisions as a tree in which each hangs off the decisions it depends on. Ask every consequential decision whose prerequisites are settled as one numbered round, ordered by impact, and wait. A question that depends on another open question waits for a later round, so the user never answers a hypothetical. After each round, recap briefly, put contradictions into the next round, look again at territory the answers opened, and ask what they unblocked. Go one question per turn only when the user asks for it.

Explain why each answer matters. Offer concrete options and a recommended default when they capture the real choice. Allow a different answer. Silence, a skipped question or "I don't know" leaves the decision open. Say when it becomes necessary.

## Show, do not ask to describe

Some criteria the user recognizes on sight but cannot describe: an output format, a level of detail, a tone, an interface shape. Asking "what format do you want?" yields a vague or invented answer that later reads as a decision. Show two to four short samples that differ on the criterion, or a reference (existing code first), ask which is closest and what is wrong with the rest, and record only what the reaction establishes. Build a runnable prototype only with the user's consent.

## Facts, measurements, decisions

- A discoverable fact (current behavior, file contents, configuration, a documented limit) is the agent's job: look it up, never ask the user.
- A question only a measurement or experiment can answer is an investigation item, not a question for the user. The user can still decide what to do with each plausible outcome. A cheap, authorized check can simply be run.
- Goals, priorities, scope, acceptable risk, ownership, and tradeoffs are the user's to decide.

## Interview close

Close when the next action is determined, not when every branch is visited. Restate the outcome in one sentence for the user to confirm, then give the brief in chat: confirmed decisions, evidence and inferences, investigation and open items, and the next step. Shape it to the work. The user controls the stop; if asked, summarize where things stand without arguing for more rounds. Write a file, create tickets, or message anyone only when asked.
