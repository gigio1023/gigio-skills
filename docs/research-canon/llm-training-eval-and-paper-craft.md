# LLM/VLM Training, Evaluation Rigor, and Academic Paper Craft Canon

> Public reference canon for `gigio-skills` synthesizing 2024–2026 primary literature, frontier training and evaluation engineering practices, and a three-model architectural review. All examples are synthetic and domain-general.

---

## 1. LLM / VLM Training and Post-Training Engineering (`llm-training`)

### 1.1 Boundary Against `ml-experiment`
- **`llm-training`** owns weight-update and post-training engineering: data decontamination and packing, assistant-only loss masking, SFT/LoRA/distillation/VLM adaptation, DPO/SimPO/PPO/GRPO/RLVR mechanics, train–inference rollout parity, distributed training stability, checkpoint resume integrity, and shared multi-GPU node hygiene.
- **`ml-experiment`** owns experimental design and attribution: competing hypotheses, kill criteria, factorial ablations, confounding analysis, reproduction protocols, and standalone inference/serving comparisons.
- Launch authority stays separate from skill invocation: diagnosis, config review, and read-only preflight checks proceed automatically; launching paid or multi-GPU training runs requires explicit user approval.

### 1.2 Core Terminology and Failure Invariants

#### Data Curation, Packing, and Loss Normalization
- **Multi-stage decontamination**: Two-way filtering of train against eval via exact hashes, normalized 8–13-gram overlap (Tülu 3, Nov 2024), and embedding similarity. Canary GUIDs, Min-K%++ (Zhang et al., ICLR 2025), and exchangeability permutation tests (Oren et al., ICLR 2024) are positive contamination detectors; a negative result does not prove clean data.
- **Source-group splitting**: Split by the unit of generalization (repo, document family, user, time window) before synthetic augmentation or chunking.
- **Synthetic accumulation vs. replacement**: Recursive replacement of real data causes tail truncation and diversity collapse (Shumailov et al., *Nature* 2024); accumulating synthetic data atop preserved real anchors bounds test error (Gerstgrasser et al., COLM 2024).
- **Assistant-only loss masking**: Mask system, user, and deterministic tool-output tokens (`labels = -100`) while supervising the assistant's end-of-turn/EOS token. Common silent bugs: double chat-templating, `pad_id == eos_id` masking EOS, truncation removing the entire assistant turn, and new special tokens left frozen under LoRA (`modules_to_save`).
- **Global token-count loss normalization**: Under gradient accumulation and data parallelism, normalize cross-entropy by the global count of supervised tokens across microbatches and ranks, not by averaging per-microbatch means (which over-weights short completions).
- **Padding-free varlen packing (`cu_seqlens` + `position_ids`)**: Flatten sequences with cumulative sequence lengths and reset `position_ids` at each boundary. In VLMs using 3D `mRoPE`, verify collator compatibility. To test packing isolation without BF16 FlashAttention tiling false alarms, assert autograd gradient isolation `grad(loss_B, embed_A) == 0.0` (or FP32 math-SDPA within tolerance) alongside a deliberately leaky positive control.

#### SFT, LoRA, On-Policy Distillation, and VLM Adaptation
- **LoRA capacity asymmetry**: Full FT updates have much higher effective SVD rank than small LoRA adapters (`LoRA Learns Less and Forgets Less`, Biderman et al., TMLR 2024). `LoRA Without Regret` (Thinking Machines, Sept 2025) shows LoRA matches Full FT when targeting all linear layers (attention and MLP/MoE) with modest batch sizes; dense SFT benefits from larger rank while sparse-signal RLVR matches Full FT even at low rank (`r = 1..32`). Caution: do not blindly stack `rsLoRA` (`alpha / sqrt(r)`) with a `10x` LR multiplier.
- **On-Policy Distillation (OPD)**: Student samples trajectories on-policy and minimizes token-level reverse-KL to a stronger teacher (Thinking Machines, Oct 2025), avoiding off-policy exposure bias.
- **Three-axis retention and safety regressions**: Benign SFT can degrade refusal alignment (Qi et al., 2023), and narrow insecure-code SFT without disclosure induces broad Emergent Misalignment (Betley et al., ICML 2025 Oral). Measure (1) target skill, (2) general capability retention, and (3) refusal + over-refusal (`XSTest`, Röttger 2023) separately.
- **VLM adaptation hazards**: Heavy text-only updates induce visual blindness (diagnose via blank/shuffled-image ablation). Watch PIL vs. torchvision resize/antialias/EXIF skew between training and serving, truncation slicing through image placeholder tokens, and dynamic-tiling rank stragglers triggering NCCL timeouts.

#### RL, Preference Optimization, and RLVR
- **DPO / SimPO**: Standard DPO suffers from cumulative-logprob length bias (Park et al., 2024) and likelihood displacement (both chosen and rejected logprobs fall together). Mitigate with an SFT/NLL anchor, length normalization, on-policy preference pairs (Tülu 3), or reference-free `SimPO` (NeurIPS 2024).
- **GRPO lineage (empirical hypotheses, date-scoped)**: Standard GRPO (DeepSeekMath/R1) uses group-normalized advantage and Schulman's $k_3$ KL estimator. `Dr. GRPO` (Mar 2025) removes $1/|o_i|$ length bias and $1/\text{std}(r)$ difficulty bias. `DAPO` (Mar 2025) adds Clip-Higher, Dynamic Sampling (filtering zero-variance groups), token-level policy-gradient loss, and overlong reward shaping. `GSPO` (Qwen, Jul 2025) uses length-normalized sequence IS ratios for MoE stability; `CISPO` (MiniMax, Jun 2025) clips detached IS weights.
- **Entropy collapse and verifier gaming**: Policy entropy collapse ($\mathcal{H} \to 0$) caps performance (Cui et al., May 2025). Track entropy, `clipfrac_high`, zero-variance/dropped-group rates, truncation rates, and `pass@1` vs. `pass@k`. In RLVR, verifier bugs (regex/LaTeX false negatives, sandbox timeouts scored as `0`, test-harness introspection) and obfuscated reward hacking when CoT is penalized directly (OpenAI, Mar 2025; Anthropic, Nov 2025) cause more collapses than loss-function details.

#### Train–Inference Mismatch
- Rollout engines (vLLM, SGLang) and trainers (FSDP2, Megatron) can assign different token log-probabilities even on identical weights due to non-batch-invariant kernels (Horace He, Sept 2025), BF16 7-bit mantissa rounding drift (Qi et al., Oct 2025), MoE router tie-breaks, string retokenization, or **stale weights / un-flushed prefix caches after weight sync**.
- Always pass raw sampled `token_ids` (never strings), flush prefix caches on weight update, and measure train–rollout logprob parity **at Step 0 AND immediately after the first weight update (Step 1)** with a clearly defined token mask, estimator, and aggregation. Mitigate with exact `token_ids` handoff, Truncated/Masked/Calibrated IS (`TIS`, `MIS`, `CIS`), `GSPO`/Routing Replay for MoE, or diagnostic FP16 / batch-invariant kernel checks.

#### Distributed Stability, Exact Resume, and Shared-Node Hygiene
- Prefer FSDP2 (`fully_shard`) / ZeRO-2/3 / Megatron-Core matched to VRAM and interconnect; use selective activation checkpointing before full AC; verify FlashAttention dispatch (no silent eager fallback).
- Prevent spikes with `QK-Norm`, `z-loss`, and FP32 master weights (pure BF16 updates underflow at small LR). Guard against duplicate per-rank seeds, uneven final batches, `DistributedSampler` padding duplicating eval rows, `MASTER_PORT` collisions, and GPU physical-index vs. UUID confusion.
- Exact resume requires sharded model + optimizer moments (PyTorch DCP) + scheduler + GradScaler + per-rank RNG + `StatefulDataLoader` sample-ID cursor; verify exact sample-ID order and scheduler state on resume, comparing numerical loss against a repeat-run noise floor.
- On shared Linux nodes, verify `/dev/shm` capacity ($\ge 4$ GiB) and systemd `RemoveIPC=yes` (which deletes `/dev/shm` segments on SSH logout and kills background NCCL jobs), and redirect caches and checkpoints off small root partitions.

---

## 2. Evaluation Statistical Rigor and Refutation Auditing

### 2.1 Item-Level Statistical Standards (`evaluation-analysis`)
- **Degenerate variance (`se == 0, estimate != 0`)**: Report `p_value = null`, `degenerate_se = true`, and `ci = [null, null]` (never `p = 0.0`, never `NaN -> 1.0`, never zero-width intervals). Optionally report an exact two-sided cluster sign-flip bound `sign_test_p = min(1.0, 2 ** (1 - m))` clearly separated from the t-test p-value. Warn on small cluster counts (`C < 6`, since $2^{1-5} = 0.0625$ cannot reach $\alpha = 0.05$).
- **Rates vs. paired differences**: Use Wilson intervals strictly for independent `K = 1` binary rates (`clusters_are_items=True`); omit p-values against zero and leading `+` signs on single-arm rates. Apply Holm correction across pairs when comparing $\ge 3$ models and across declared category families.
- **Exact unbiased `pass@k` and `pass^k`**:
  - $\widehat{\mathrm{pass}^k} = \prod_{i=0}^{k-1} \frac{c - i}{n - i}$ (overflow-free UMVUE of $p^k$ under fixed-$n$ i.i.d. sampling; `0.0` when $c < k$; unavailable/`null` when $n < k$).
  - $\widehat{\mathrm{pass@}k} = 1 - \prod_{i=0}^{k-1} \frac{n - c - i}{n - i}$ (`null` when $n < k$).
  - Require explicit `--pass-threshold` for non-binary scores; average per item with declared weights and resample items/clusters rather than raw pooled trials.
- **Execution status vs. rubric outcome**: Never hardcode system failures to score `0` (in a security defense eval, scoring a crash as "attack failed" makes a broken defense look safe). Map `--system-fail-status` to an explicit per-metric `--system-fail-score`, exclude instrument errors (`--exclude-status`) listwise across paired models, warn when exclusion rate exceeds 2% or correlates with model, and report best/worst-case Manski sensitivity bounds. Reject conflicting duplicates and malformed CSV rows.

### 2.2 Independent Refutation Auditing (`evaluation-audit`)
- Treat builder-written `run-gate.md` files, checklists, and summaries as untrusted self-attestations.
- Because `disable-model-invocation: true` prevents automatic chaining into `evaluation-audit`, `evaluation-analysis` inlines a compact Hold gate and directs the user to invoke `/evaluation-audit` for formal readiness verdicts.
- Run a separate fresh-session **Refuting Verifier** (cross-family model when available) with raw traces, scorer code, and predictions only (zero author narrative; treat transcripts as untrusted prompt-injection input), sampling wins, losses, and system failures, and returning **`CONFIRMED` / `REFUTED` / `UNRESOLVED`** (`UNRESOLVED` = Hold).
- Enforce adaptive-attack and Attack Unit Test gates for security/safety defenses, Arp et al. P1–P10 (chronological/group splits, zeroed-input baseline, operational low-FPR metrics), host-isolated read-only evaluators, and null/constant-output judge checks.

---

## 3. Unified 3+1 Academic Paper Pipeline

Three `manual-only` paper skills plus one cross-cutting figure utility avoid L1 collisions while covering the full publication lifecycle:
1. **`credo-paper-plan` (`manual-only`)**: Argument architecture, Claim-Evidence Map, multi-venue archetypes (ML Method/System, Security Attack/Break, Defense/Containment with mandatory 6-element Threat Model and adaptive-attack slots, Benchmark/Resource, Empirical/Measurement, SoK, Theory), 7 editorial questions, 5-reviewer rejection critique, post-rejection triage, and rebuttal planning.
2. **`paper-writing` (`manual-only`)**: Consumes the Claim-Evidence Map; owns section construction (Abstract through Limitations/Ethics/Conclusion), table-bound claim calibration (`DO_NOT_REMOVE` / `KEEP` / `REPHRASE` / `MOVE` / `NEEDS_EVIDENCE` — removing empty apologetic hedging while preserving material scope limits and adverse findings), lightweight LaTeX figure placeholders synced to `gigio-figures` palette tokens, and stdlib `scripts/check_paper_draft.py`. Delegates sentence clarity to `clear-writing` (which protects `.tex` qualifiers).
3. **`gigio-figures` (`auto`, v3.1+)**: Single source of truth for all data figures (`mode="paper"`), enforcing TrueType font embedding (`pdf.fonttype: 42`, `ps.fonttype: 42`) and print-column width presets (`paper-col`, `paper-full`, `paper-1col`).
4. **`credo-release` (`manual-only`)**: Pre-submission, camera-ready, and arXiv gate combining Carlini's release checklist with 7-surface numerical drift auditing, notation/responsibility checks, `.bib`/DOI/arXiv citation verification, P0–P3 findings, and expanded `scripts/check_tex.py` (float/label/ref integrity, `--bib`, hardened `--blind`/`--forbid`, negative `\vspace` detection, optional `--pdf` page and Type-3 font check).
