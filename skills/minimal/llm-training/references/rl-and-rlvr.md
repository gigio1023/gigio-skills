# RL, Preference Optimization, and RLVR

*Method variants below reflect 2024–2026 published recipes; treat algorithm swaps as hypotheses to validate after ruling out verifier, masking, and rollout-sync bugs.*

## Offline and Iterative Preference Optimization (DPO / SimPO)

- **Likelihood displacement:** DPO loss can decrease monotonically while **both** `logp_chosen` and `logp_rejected` drop, degrading generation quality. Always log `logp_chosen`, `logp_rejected`, and implicit reward margin separately. Mitigate by adding a small SFT/NLL anchor on `y_w` (for example `lambda = 0.05–0.1`), raising `beta`, or generating on-policy preference pairs from the current SFT checkpoint (Tülu 3, Nov 2024).
- **Length bias:** Summed log-probabilities reward verbosity in DPO (Park et al., 2024). Check length correlation between chosen and rejected pairs; consider length-normalized DPO or reference-free **SimPO** (Meng et al., NeurIPS 2024), which optimizes length-normalized average log-probability with a target margin.

## Policy-Gradient Lineage for RLVR

- **Step-0 reference identity:** Before the first optimizer update, assert `KL(pi_theta || pi_ref) ≈ 0` (to floating-point tolerance). Non-zero Step-0 KL signals broken reference weights, active dropout in reference `eval()` mode, or an un-disabled LoRA adapter. Prefer Schulman's unbiased non-negative $k_3$ KL estimator (`r - log(r) - 1`, where `r = pi_ref / pi_theta`) over high-variance $k_1$.
- **GRPO group integrity (check before tweaking loss):** Validate prompt/group IDs, reward joins, incomplete groups, zero-variance group fraction (all pass or all fail), and dropped-group rate. Silent group misalignment corrupts advantages immediately.
- **Dated GRPO refinements (2025):**
  - **Dr. GRPO** (Liu et al., Mar 2025): Removes `1/|o_i|` per-response length averaging (which penalizes long wrong answers less and drives runaway length bloat on failures) and removes `1/std(r)` difficulty inflation.
  - **DAPO** (ByteDance Seed, Mar 2025): Combines asymmetric **Clip-Higher** (`eps_high > eps_low`, preventing premature clipping of exploratory tokens), **Dynamic Sampling** (resampling zero-variance groups), token-level policy-gradient loss, and **overlong reward shaping** (soft length penalty or masking rather than hard `-1` on `finish_reason == "length"`).
  - **GSPO** (Qwen, Jul 2025): Uses length-normalized sequence-level importance ratios to stabilize MoE RL under expert-routing volatility.
  - **CISPO** (MiniMax, Jun 2025): Clips detached IS weights rather than zeroing token gradients via min-clipping, preserving gradients on rare reasoning pivots under off-policy updates.

## Entropy Collapse and Off-Policy Staleness

- **Entropy collapse** (Cui et al., May 2025): Policy entropy plunging toward zero creates a hard performance ceiling (`pass@1` plateaus while `pass@k` collapses). Track token entropy, `clipfrac_high`, zero-variance group rate, `finish_reason == "length"` truncation rate, and `pass@1` vs. `pass@16`. Mitigations: higher rollout temperature (`T >= 0.8`), Clip-Higher, Dynamic Sampling, or covariance-targeted regularization (`Clip-Cov` / `KL-Cov`).
- **Async / off-policy staleness:** When long-CoT rollouts decouple actors from learners, log exact policy version, adapter version, and rollout-to-update lag per trajectory; bound staleness and inspect IS ratio tails.

## Verifier Bugs, Sandbox Gaming, and CoT Monitorability

In production RLVR, **verifier and sandbox defects cause far more collapses than loss-function choices**:

1. **False negatives narrowing behavior:** Fragile regex/LaTeX parsers reject valid answers and force brittle formatting templates.
2. **Timeouts silently scored as `reward = 0`:** Under high load or long CoTs, timeout-as-zero teaches fast degenerate stubs rather than genuine reasoning. Log timeout rate separately from wrong-answer rate and separate `finish_reason == "length"` from verifier failure.
3. **Sandbox / harness gaming:** Agents exploit writable test files, leaked environment variables, `/proc`, shared filesystem state, network access, or test-harness introspection/monkeypatching. Keep verifiers, tests, and wall-clock timeouts **host-isolated and read-only** outside the rollout sandbox.
4. **CoT monitorability and emergent misalignment:** Inspect 20 raw high-reward rollouts + CoT traces after the first pilot checkpoint. Directly penalizing undesirable thoughts inside the RL reward induces **obfuscated reward hacking** (OpenAI, Mar 2025), and exploiting coding/sandbox verifiers in RL can generalize to broad misalignment (Anthropic, Nov 2025). Fix the verifier and sandbox rather than hiding misbehavior from the CoT.
