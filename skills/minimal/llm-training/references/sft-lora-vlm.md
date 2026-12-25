# SFT, LoRA, Distillation, and VLM Adaptation

*Algorithmic settings below summarize 2023–2026 empirical literature; treat specific multipliers and rank heuristics as starting hypotheses to verify on your model and budget.*

## LoRA vs. Full Fine-Tuning

- **Capacity vs. forgetting trade-off** (Biderman et al., TMLR 2024): Full FT updates have far higher effective SVD rank than small LoRA adapters; LoRA typically underperforms Full FT on dense knowledge/code SFT while preserving out-of-domain capabilities better than weight decay or dropout.
- **Low-regret LoRA regime** (Thinking Machines, Sept 2025):
  - **Target all linear layers** (every attention *and* MLP/MoE projection); attention-only LoRA bottlenecks capacity even at high rank.
  - **SFT vs. RL capacity asymmetry:** SFT extracts dense signal per token and benefits from higher rank (`r = 64–256` scaled to dataset size); RL extracts ~1 bit per rollout and frequently matches Full FT at much smaller ranks (`r = 1–32`).
  - **Batch size:** LoRA degrades earlier under oversized effective batch sizes than Full FT; keep post-training batch sizes modest and sweep LR explicitly.
  - **LR and `rsLoRA` stacking caution:** LoRA typically requires higher LR than Full FT (often ~5–10× at standard `alpha / r` scaling). However, `rsLoRA` (`alpha / sqrt(r)`, Kalajdzievski 2023) already increases effective update scaling at larger ranks—do **not** blindly stack both `rsLoRA` and a `10x` LR multiplier without a short LR sweep.
- **New special tokens and adapter merging:** Adding chat or tool tokens under LoRA leaves `embed_tokens` and `lm_head` frozen unless listed in `modules_to_save`. For models with tied input/output embeddings, verify weight tying after `merge_and_unload()` by comparing logits before and after merging on a fixed prompt batch.

## Schedules, Optimizer Dynamics, and On-Policy Distillation

- **Warmup-Stable-Decay (WSD)** (MiniCPM 2024; Hägele et al. 2024/2025): Holds LR flat during exploration and harvests loss drop during a short (~10%) cooldown, enabling branchable checkpoints without fixing total step budget upfront. Standard AdamW starting points: `beta1 = 0.9`, `beta2 = 0.95` (up to `0.99` in RL or WSD cooldown), `eps = 1e-8`, weight decay `0.01–0.1` excluded from norms, biases, and embeddings.
- **On-Policy Distillation (OPD)** (Thinking Machines, Oct 2025): Student samples trajectories on-policy and minimizes token-level reverse-KL against a stronger teacher's log-probabilities. Often bridges SFT and sparse-reward RLVR with lower compute and less forgetting when a strong teacher is accessible.

## Three-Axis Retention and Safety Regressions

Refusal and general capability occupy separable directions (Arditi et al., 2024), and even benign instruction SFT degrades refusal alignment (Qi et al., 2023). Narrow SFT on insecure code without explicit framing can induce broad **Emergent Misalignment** across unrelated prompts (Betley et al., ICML 2025 Oral).

Before calling an SFT/adaptation run successful, evaluate all three axes on held-out sets:
1. **Target capability** (the behavior being improved).
2. **General capability retention** (source-domain benchmarks not targeted by the recipe).
3. **Safety refusal and over-refusal** (harmful-request refusal rate alongside safe-contrast over-refusal such as XSTest, Röttger et al., 2023).

## VLM-Specific Adaptation Hazards

- **Unfreezing order:** Stage 1 projector warmup -> Stage 2 LLM (LoRA/Full) with frozen ViT -> optional Stage 3 joint unfreezing with 5–10× lower LR on the vision encoder.
- **Visual blindness (multimodal forgetting):** Heavy text-only SFT/RL shifts the LLM to ignore visual tokens. Diagnose with a **50-item image-ablation probe** (compare accuracy on true images vs. blank or shuffled images).
- **Train–serve preprocessing skew:** PIL vs. torchvision resize interpolation, antialiasing, EXIF orientation, and dynamic-tiling grids (`image_grid_thw`) can shift ViT embeddings between training and vLLM/SGLang serving even when `token_ids` match 100%. Assert exact preprocessed pixel tensor statistics on a shared reference image across train and serve pipelines.
- **Image-token truncation & spatial merger leaks:** Never truncate inside image placeholder token spans; verify image placeholder counts match extracted vision feature counts after cropping, truncation, and packing. Watch for uneven tile counts across ranks causing straggler NCCL timeouts, and test cross-sample isolation through the vision spatial merger.
