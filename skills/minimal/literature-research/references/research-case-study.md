# Research case study

Find the observation that changed the next decision. Start with a specific question, such as why a technically promising option stayed optional. Pair a contemporaneous record of the experiment with a subsequent implementation decision. A later retrospective can explain a decision and still omit the paths the team abandoned.

Trace the versions and dates. Check that the records describe comparable workloads and the same implementation before combining numbers. Keep the authors' rationale, measured outcomes and your own interpretation distinct. If the records disagree, look for a change in constraints, data, scale or objective. Preserve the disagreement if the cause remains unclear. A later commit can establish what shipped on that branch. It cannot establish every reason behind the decision.

## Sparse experts in nanochat

The [experiment log](https://github.com/karpathy/nanochat/blob/92d63d4e8bb4df75c3b71618f31ddde2378b2bcd/dev/LOG.md#L127-L147) describes an attempt to improve grouped matrix multiplication by padding each expert's token count. With many tokens per expert the counts were already close to aligned. The authors report model FLOP utilization dropping from 35% to 33% and reverting the padding. That diagnosis concerns one optimization.

The [optional implementation commit](https://github.com/karpathy/nanochat/commit/3a76bb9c00c9b2a6451d23de65cb2e47d850b20f) explains a broader choice. The authors report better bits per byte for a given compute budget, yet longer elapsed time at their training horizon. The change retained dense layers by default and exposed sparse experts as an option on that branch. The two records document related investigations. The padding comparison alone cannot account for the full training-time difference.

The transferable question is which resource determines success. For a new workload, compare time and compute to the same held-out quality at a comparable token distribution. If elapsed time still diverges, a profile can separate routing and memory costs from useful computation. The original observations leave that result open for other scales, kernels and hardware.

## Reports with incomplete evidence

If only a post survives, attribute its account and identify the missing artifact that would test it. If code exists without a decision record, report the observable change and competing explanations. End with the one observation that would change the reader's next move. A useful outcome can be a narrower claim or a failed mechanism worth avoiding under the documented conditions.
