---
name: llm-training
description: >
  Debug, configure, or preflight LLM/VLM weight updates across SFT, LoRA, DPO, GRPO, RLVR, torchrun, FSDP, TRL, verl, packing, OOM, resume, and train-inference parity. Use for "why did RL collapse", "check loss mask", "학습 안정화", or "RLVR 디버깅". NOT for ablation design (ml-experiment) or GPU spend (gpu-rental).
---

# LLM Training

Use for hands-on weight-update engineering: data masking and packing, SFT/LoRA/VLM adaptation, DPO/GRPO/RLVR mechanics, rollout-to-trainer parity, distributed stability, exact checkpoint resume, and live training failure triage. For experimental design, competing hypotheses, ablation structure, or standalone serving attribution without weight updates, hand off to `ml-experiment`.

## Authority boundary

- Diagnosis, config and code review, dataset/mask spot-checks, and read-only preflight inspection proceed within the request.
- Launching paid or multi-GPU training runs, modifying shared-node environments, or deleting checkpoints requires explicit user approval stating the run scope, hardware, and budget. Invoking this skill never authorizes compute spend on its own.

## Preflight before expensive runs

Run the bundled static preflight first from this skill directory using `uv run --no-project python` (fall back to system `python3` when `uv` is unavailable; for opt-in PyTorch/GPU probes, use the active training environment via `uv run python` or its `python3`, and note that GPU probes return `NOT_RUN` when `torch` is absent—never `PASS`):

```bash
uv run --no-project python scripts/preflight_train.py check-node --checkpoint-dir <dir>
uv run --no-project python scripts/preflight_train.py check-data --train <train.jsonl> --eval <eval.jsonl>
```

Before launching a multi-GPU or RLVR run, confirm all six mechanical invariants:

1. **Template and loss mask**: Inspect 20–30 collated samples after truncation and packing. Verify assistant-only labels (`-100` on system/user/tool stdout), supervised EOS/EOT, no double chat-templating, `pad_id != eos_id` (or explicit attention-mask protection so EOS is not masked), and `modules_to_save` for newly added special tokens.
2. **Global token normalization**: Under gradient accumulation and data parallelism, normalize loss by global supervised token count across microbatches and ranks—not by averaging per-microbatch means.
3. **Packing isolation**: Verify `cu_seqlens` and reset `position_ids` (including 3D `mRoPE` for VLMs). Do not rely on `max(|logits_B - logits_B'|) == 0.0` under BF16 FlashAttention (tiling jitter causes false alarms); test autograd isolation `grad(loss_B, embed_A) == 0.0` (or FP32 math-SDPA against a repeat-run noise floor) paired with a deliberately leaky positive control.
4. **Two-point rollout parity (RLVR)**: Pass raw `token_ids` (never detokenized strings) from rollout engine (vLLM/SGLang) to trainer (FSDP2/Megatron), flush prefix caches on weight update, and check train-vs-rollout logprob divergence (with declared token mask, estimator, and aggregation) at **Step 0 AND immediately after Step 1 weight sync**.
5. **Exact resume check**: Persist sharded model, optimizer states (PyTorch DCP), scheduler, GradScaler, per-rank RNG, and `StatefulDataLoader` cursor. On a tiny stop-and-resume test, assert exact sample-ID order and scheduler state, comparing loss against repeat-run noise.
6. **Node hygiene**: Verify `CUDA_VISIBLE_DEVICES` against physical GPU UUIDs and free VRAM, check `/dev/shm` size (>= 4 GiB) and systemd `RemoveIPC=yes`, isolate `MASTER_PORT`, and keep caches and checkpoints off small root disks.

## Live failure triage

Diagnose the cheapest discriminating cause before changing recipes or hyperparameters:

| Symptom | First rival causes | Cheapest discriminating check |
|---|---|---|
| Loss / grad-norm spike or NaN | Bad/repetitive microbatch; attention-logit blowup (no QK-Norm/z-loss); FP8/FP16 overflow; packing OOB | Replay exact failing batch with anomaly detection + decode batch text; skip single batch vs FP32 step |
| Train loss drops, eval regresses | Double-templating; EOS masked or tool stdout supervised; train-eval template skew; catastrophic forgetting | Dump 5 collated batches `(token, label != -100)` + byte-compare train vs eval template + 20-case error diff |
| Loss flat near step 0 | Pure-BF16 update swamping (no FP32 master weights); LoRA LR copied from Full FT or attn-only; 0% unmasked tokens | Log trainable param count, unmasked token %, and `\|\|ΔW\|\|/\|\|W\|\|` on 10-step 1-batch overfit |
| RL reward up, benchmark flat/down | Verifier bug (regex/LaTeX FN, timeout scored 0); sandbox/test-harness gaming; proxy RM Goodhart | Read 20 high-reward rollouts + raw CoT traces; re-score on host-isolated hidden tests |
| RL entropy crashes, `pass@k` drops | Symmetric clipping crushing rare tokens; low rollout temp; zero-variance/dropped prompt groups | Plot entropy, `clipfrac_high`, zero-variance group %, truncation %, and `pass@1` vs `pass@16` |
| RL collapses mid-run (long CoT / MoE) | Train-inference logprob mismatch; stale weights or un-flushed prefix cache; MoE router flips | Check Step-0 and Step-1 train-vs-rollout KL, `ppl_ratio`, ESS, and policy/adapter version tags |
| Wrong completions bloat in length | GRPO `1/\|o_i\|` length bias; DPO summed-logprob verbosity; missing EOS or hard truncation penalty | Plot completion length split by correct vs incorrect rollouts; check `finish_reason == "length"` rate |
| DPO loss drops, quality worsens | Likelihood displacement (`logp_chosen` and `logp_rejected` both falling); off-policy pairs | Plot `logp_chosen` and `logp_rejected` separately; test small SFT/NLL anchor or length normalization |
| Loss jumps right after resume | Missing optimizer/scheduler/RNG state; dataloader restarted at epoch 0; DCP shard mismatch | Compare first post-resume batch sample-ID hash and `optimizer.state` keys against continuous run |
| Safety drops or broad odd behavior | Benign-FT safety erosion; Emergent Misalignment from undisclosed flawed-code SFT; RL reward-hack generalization | Run 3-axis retention probe: target skill + general capability + refusal/XSTest over-refusal |
| VLM becomes visually blind | Text-heavy mix; ViT unfrozen at LLM LR; PIL vs torchvision resize/EXIF skew; image-token truncation | Run 50-item blank/shuffled-image ablation + verify image placeholder count vs vision features post-collation |
| Distributed hang or OOM | Systemd `RemoveIPC=yes` `/dev/shm` wipe; 64 MB Docker shm; uneven final batch or conditional vision branch; eager attention fallback | Check `logind.conf` / `df -h /dev/shm`, `TORCH_NCCL_ASYNC_ERROR_HANDLING=1`, per-rank batch counts, SDPA backend |

## References

Read only the reference needed for the current stage (dated algorithm recipes are empirical hypotheses, not universal defaults):

- [data and packing](references/data-and-packing.md) — decontamination, synthetic accumulation, loss masking, global token normalization, and `cu_seqlens`/`mRoPE` packing.
- [SFT, LoRA, and VLM adaptation](references/sft-lora-vlm.md) — LoRA capacity/LR scaling (and `rsLoRA` stacking caution), new special tokens, WSD, On-Policy Distillation, 3-axis safety retention, and VLM skew.
- [RL and RLVR](references/rl-and-rlvr.md) — DPO/SimPO, GRPO/Dr. GRPO/DAPO/GSPO/CISPO lineage, entropy collapse, verifier/sandbox gaming, and CoT monitorability.
- [train–inference mismatch](references/train-inference-mismatch.md) — vLLM/SGLang vs FSDP/Megatron parity diagnostics, prefix-cache invalidation, TIS/MIS/CIS, and FP16/batch-invariance options.
- [distributed stability and node hygiene](references/distributed-and-stability.md) — FSDP2/ZeRO/Megatron, selective AC, QK-Norm/z-loss/BF16 master weights, NCCL debugging, exact DCP resume, and `/dev/shm` `RemoveIPC`.
- [sources](references/sources.md) — dated 2020–2026 primary literature and scope boundaries.

## Completion

Report the exact invariant checked, preflight statuses (`PASS` / `FAIL` / `WARN` / `NOT_RUN`), the observed numbers or failure trace that localized the issue, and any untested risk (such as missing GPU verification). Hand off controlled ablation design or causal interpretation to `ml-experiment`, spend accounting to `gpu-rental`, and item-level eval statistics to `evaluation-analysis`.
