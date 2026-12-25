# Train–Inference Mismatch in RLVR

When rollout generation runs on an inference engine (vLLM, SGLang) while policy updates run on a separate training backend (FSDP2, DeepSpeed, Megatron-Core), the two engines can assign different token log-probabilities to the exact same sequence—silently turning on-policy RL into biased, high-variance off-policy RL and triggering sudden mid-run reward collapse on long-horizon reasoning and MoE models.

## Root Causes

1. **Stale rollout weights or un-flushed caches (check first!):** Failed weight synchronization, an unloaded or stale LoRA adapter, mismatched sampling transforms, or **inference prefix/KV caches not flushed after an optimizer weight update**.
2. **String retokenization drift:** Passing detokenized rollout strings to the trainer and re-tokenizing them instead of passing the exact sampled `token_ids` and rollout `logprobs`.
3. **Non-batch-invariant kernels** (Horace He / Thinking Machines, Sept 2025): Continuous batching alters reduction tile shapes across RMSNorm, GEMMs, and attention kernels; floating-point non-associativity shifts logits across batch sizes even at temperature 0.
4. **BF16 7-bit mantissa rounding drift** (Qi et al., Oct 2025): Coarse BF16 mantissa precision amplifies tiny implementation differences between PagedAttention/FlashInfer and FlashAttention-2/3, fused RoPE/RMSNorm, or quantized KV caches into large probability-ratio errors on tail tokens.
5. **MoE router tie-break flips:** Small pre-router numerical differences flip top-$k$ expert routing between inference EP and training FSDP/Megatron.

## Mandatory Two-Point Parity Protocol

Do **not** check parity only at Step 0 (Step 0 passes even when weight sync or prefix-cache invalidation is broken). Always specify the exact distributions, supervised/response token mask, estimator, and aggregation, and verify parity at **two points**:

1. **Step 0 (before first optimizer step):** Sample 8–16 rollouts from the exact inference engine, pass raw `token_ids` to the trainer on identical weights, and compute per-token `Δlogp = log pi_train(y_t) - log pi_rollout(y_t)` strictly over response tokens.
2. **Step 1 (immediately after the first weight sync):** Flush the rollout engine's prefix cache, sync updated weights, verify recorded policy/adapter version IDs match, and repeat the exact parity measurement.

**Metrics to log continuously every RL step:**
- Mean and max `|Δlogp|` on response tokens, and mean token-level divergence between trainer and rollout logprobs.
- Sequence perplexity ratio (`ppl_ratio`), importance-ratio tail fraction (`|Δlogp| > tau`), Effective Sample Size (ESS), and $\chi^2$-divergence (variance bound for importance sampling).
- Avoid hardcoding a single universal pass/fail threshold across all architectures; establish a baseline tolerance for the model family/dtype and alert on sudden drift or tail explosions.

## Mitigations (Ordered from Root Fix to Algorithmic Compensation)

1. **Exact `token_ids` handoff + explicit prefix-cache flush** on every weight update, logging policy and adapter version tags on every rollout batch.
2. **Importance-sampling correction in the RL loss:**
   - **Truncated IS (TIS)** (Yao et al., Aug 2025): weight policy gradients by `min(rho_t, C)` using actual rollout behavior logprobs.
   - **Masked IS (MIS) / sequence rejection** (Liu et al., Sept 2025): mask or reject tokens/trajectories whose geometric IS ratio or $\chi^2$ divergence exceeds a trust region.
   - **Calibrated IS (CIS)** / **GSPO** (sequence-level IS clipping) / **Routing Replay (R3)** when MoE expert routing divergence dominates.
3. **Diagnostic precision & kernel checks:** Test **FP16** (10-bit mantissa with loss scaling; Qi et al., Oct 2025) as a diagnostic comparison—not an automatic universal default—to measure whether BF16 mantissa drift drives the gap, or enable batch-invariant kernels (`KL0` parity) where supported so any non-zero step-0 divergence immediately surfaces an infrastructure bug.
