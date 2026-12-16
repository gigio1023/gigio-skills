# Experiment interpretation

Choose the comparison that matches the decision. The worked cases below are synthetic except for the linked serving result.

## Training signal

A fine-tune improves average loss while tool use gets worse. Inspect a representative conversation and a long example after the actual trainer's rendering, packing, truncation and collation. Decode the spans selected by the final loss mask. Check where the assistant's tool call ends, where the tool result begins and whether a final answer still has supervised tokens. Use synthetic inputs for debugging. If tool results carry most of the loss, the training curve can improve while the behavior of interest receives little supervision. Compare token counts by role and check the behavior directly on held-out examples.

The [Hugging Face training skill](https://github.com/huggingface/skills/blob/b6c2970abe68217cdca8236c92c1cb82cbb1b0c7/skills/trl-training/SKILL.md#L34-L37) describes automatic rendering of conversational data. Inspect the resulting batch without feeding pre-rendered data through a second template. For TRL, check the installed version and its [chat template requirements](https://huggingface.co/docs/trl/en/chat_templates) before relying on assistant-only loss. A correct mask still leaves open whether the examples teach the intended behavior.

## Overlap and future value

Suppose 120 labeled questions come from 12 manuals. If deployment involves unseen manuals, keep editions, excerpts, translations and generated variants from each manual family on one side of the split. Look for shared templates across families too. A random row split can answer a narrower question about familiar manuals. Report both settings separately if both matter. With only a few independent families, show how the result changes when an influential family is omitted. A narrow interval over questions can conceal that dependence.

If model A leads today but the decision is where to spend the next annotation day, compare the change within each model under the same additional labeling budget. Hold evaluation families apart, track what the annotators selected and keep the selection rule comparable. A difference between current scores cannot predict the gain from new labels. A small pilot bounds the inference to that increment and population.

## Attribution and reproduction

A new engine plus quantization improves answer acceptance. Compare input token IDs, the first divergence in generated tokens and the raw text received by each parser. Check checkpoint identity separately against the loaded artifact. Matching tokens do not identify the weights. Repeat disputed cases under the deployed sampler to investigate intermittent failures. Rescore both sets of raw outputs with the same parser. Inspect newly accepted and newly rejected answers, including truncations and missing results. If the gain survives, compare both engines at a common supported precision, then change precision within one engine. With one missing cell, those local comparisons leave the interaction unresolved. If no supported bridge exists, report the stack comparison and leave the individual effects open.

A successful job confirms execution. For reproduction, recover the original denominator, sampling, preprocessing, scoring and uncertainty. State which conclusion recurred and which comparison changed. Separate a result matched under the original setup from one obtained only after retuning.

## Serving under load

In [one published A100 comparison](https://github.com/zuhalsicim/spec-decode-under-load/blob/d68dc49dc8069e319c5e86a7434ecae2995e04dc/results/a100/report/tables.md#L1-L22), Qwen3-8B BF16 with EAGLE-3 and three draft tokens on MT-Bench had reported throughput ratios of 2.03 at a concurrency limit of 1 and 0.94 at 128 relative to the baseline at each limit. The mean number in flight at the higher limit was 111.5 for the candidate. The authors' numbers apply to their workload.

Before transferring that result, identify which load range matters, whether the service limits first-token delay or completion time and what proportion of requests can fail. Match the arrival process and length mix, retain failures in the denominator and report useful completions meeting the target alongside token throughput. A faster isolated request can coexist with lower capacity.
