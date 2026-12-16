# Agent Traces

**Applies when:** results come from multi-step agent tasks with trials, tool calls, and budgets.

**Compute and write in the trap ledger:** tasks per family, trials per task, which of pass@k or pass^k each figure is, and outcomes per trial: success, failure, budget exhaustion, infrastructure error.

If the computed number shows the trap does not apply, write nothing about it.

## Rules

- The hierarchy is task family, task, trial, step. Average trials within a task before any interval, and resample from the top level down. Steps within one trial are not independent. [Miller]
- pass@k, the chance that at least one of k trials succeeds, and pass^k, the chance that all k succeed, answer different questions: capability under retries and reliability per attempt. Name the one reported and estimate it with the unbiased estimator over n trials per task. [Chen et al., Yao et al.]
- Turns, tokens, and wall time are comparison conditions, equal or declared across compared systems. [`evaluation-audit`]
- Budget exhaustion is its own outcome; infrastructure failures are excluded and counted. [`evaluation-analysis`, `evaluation-design`]
- A sample of trajectories is read before a failure is attributed to the model rather than the harness. [`evaluation-audit`]
- A claim about a task family rests on the number of tasks in it, not on trials.

## Chart

A task by trial grid of outcomes, sorted by task difficulty, and pass^k against k per system.

See [sources](../sources.md).
