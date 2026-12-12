# Planning and progress tracking

All observations below are synthetic. Suppose the user thinks writing a plan before acting raises long-task completion by at least ten percentage points because it prevents repeated steps.

## Strongest case

An explicit plan can preserve future dependencies as tasks unfold. A progress log can preserve completed actions too. If the plan helps only by reminding the agent of past work, both strategies should perform similarly where future dependencies are irrelevant. The plan has a stronger prediction on tasks where an early action makes a later step impossible.

## Existing evidence

In an illustrative benchmark of 100 tasks, the baseline completed 22. Reviewers inspected all 78 failures. Only seven failures involved repeated steps, even counting two disputed cases. Fixing exactly those cases without introducing failures adds at most seven points on this set. That bounds the proposed explanation if the review captured all relevant repeats. It says little about a different task population or gains from avoiding irreversible choices.

The ten-point gain from preventing repeats alone is **contradicted** under those conditions. The plan's overall effect is **unmeasured**. Keep these findings separate when reporting back.

## Next observation

The inexpensive first check is to review existing traces of early commitments with the future dependency visible. If none were visible, advance planning had little opportunity to account for them. If the cases justify a run, propose a paired comparison of the baseline, a progress log and a plan with comparable inference budgets. Measure completion and repeated actions on the same held-out tasks and examine disagreements.

A gain over baseline alone leaves the contribution of planning unresolved. A gain over the log concentrated where future dependencies were visible would support the alternative explanation. An imprecise estimate spanning both small and material gains would leave the comparison inconclusive. The alternative mechanism remains a hypothesis until measured.
