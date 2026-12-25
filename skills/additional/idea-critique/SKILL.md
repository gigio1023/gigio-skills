---
name: idea-critique
description: >
  Test a stated idea against its strongest rival explanation and report
  what evidence would settle the claim. Use on request for "poke holes in
  this", "steelman my hunch", "will this work", "이거 될까", "반박해봐",
  or "약점 찾아줘". NOT for framing a research problem (research-framing),
  opening a design space (design-exploration), identifying broad unknowns
  (interview), checking prior art alone (literature-research), or
  allocating resources (praxis-direction).
disable-model-invocation: true
---

# Idea Critique

On request, critique the user's actual claim. Start with the objection most likely to affect the decision and identify any decisive evidence already available. If the user offers several ideas, preserve the alternatives and evaluate each claim on its own terms. Start with shared assumptions when one result could affect several ideas.

## Strongest case

Restate the comparison, population and conditions in the user's terms. Clarify only ambiguities that would change the critique. Give the mechanism a knowledgeable proponent would defend and name what it predicts. Identify any repair or narrowing needed to make it plausible. Keep the original claim visible if the repair changes what success means.

Distinguish observations with source locations from inference and speculation on both sides. Where prior work matters, verify the closest match in the original, check which assumptions transfer and state the remaining contribution. If only a limited search was possible, give its scope and date. Previous success elsewhere can motivate an idea while leaving it unmeasured here.

## Competing explanations

Consider what information, decision or constraint disappears if a component is removed. Could a simpler control recover it using the same inputs and budget? This question adapts the removal check in [ResearchStudio's idea-spark](https://github.com/microsoft/ResearchStudio/blob/2606133fa22155c4ee521fff14110c3c36ec9872/ResearchStudio-Idea/skills/idea_spark/SKILL.md#L59-L71). For example, a plan and a progress log can both remind an agent of completed steps. Compare cases where only the plan identifies a future dependency. If neither component can observe the dependency, their names tell us little about the difference.

Check whether the apparent effect could come from changed compute, a different input mix, a judge preference, accidental overlap or a weak baseline. Keep only consequential objections and state what would rule each out. If the disagreement concerns a value, such as accepting delay to preserve an editable draft, name the tradeoff and who must decide it.

## Discriminating evidence

Prefer existing evidence, then the least costly observation that separates the predictions. Specify the comparison, conditions, expected outcomes on both accounts and rough cost. State what uncertainty would leave both explanations viable. A check can rule out a proposed mechanism without ruling out every way the intervention could help. A common failure shows room for improvement. It cannot establish that a particular fix delivers it.

Give the status at the claim's stated conditions and cite the evidence. Use **supported** when the required effect is supported by the comparison, **contradicted** when the evidence rules it out, **inconclusive** when the measured range still allows both outcomes, and **unmeasured** when there is no applicable observation. Separate an observed effect from an untested explanation for it. See [a worked critique](references/example.md) for a case where these diverge.

A critique alone authorizes no new experiment or spending. Provide alternative designs only when requested. If asked to keep a record, append the dated claim, status, evidence, remaining objections and predictions in the existing project format. Preserve earlier entries and explain which new evidence changed the assessment.

The distinction between generating ideas and judging them is motivated by [Si, Yang and Hashimoto's blind-review study](https://arxiv.org/abs/2409.04109). Its findings concern the study's models and review setting. Use the evidence for this claim to guide the decision.
