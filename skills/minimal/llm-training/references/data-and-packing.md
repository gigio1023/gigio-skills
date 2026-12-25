# Data Curation, Packing, and Loss Normalization

## Decontamination and contamination detection

Filter training corpora against every evaluation split in both directions before training:

1. **Exact and normalized string hashes** for verbatim duplicates.
2. **Normalized $n$-gram overlap** (for example 8–13-gram token or word matching, as in Tülu 3) for copy-edited or excerpted overlaps.
3. **Dense embedding retrieval** with manual spot-review on borderline pairs to catch paraphrases and translations.

Split by the **unit of generalization** (repository, document family, user, conversation, or time period) *before* synthetic paraphrasing, multi-turn expansion, or chunking. Post-hoc repartitioning cannot undo leakage once descendants cross splits.

**Limits of black-box checks:** Canary GUIDs, Min-K%++ (Zhang et al., ICLR 2025), and exchangeability permutation tests (Oren et al., ICLR 2024) provide positive evidence of contamination when triggered. A negative result does **not** certify clean training data.

## Mixture ratios and synthetic data

- Treat domain and skill sampling weights as hyperparameters rather than accepting raw file sizes (dated mixing methods: DoReMi, RegMix, Tülu 3 persona/safety balancing).
- **Accumulate synthetic data; do not recursively replace real anchors.** Recursive replacement drives tail truncation and diversity collapse (Shumailov et al., *Nature* 2024), whereas accumulating synthetic generations alongside real data bounds error (Gerstgrasser et al., COLM 2024). Track lexical and embedding diversity across synthetic rounds.

## Chat templates and assistant-only loss masking

Inspect 20–30 collated samples *after* tokenization, truncation, and packing before starting a run:

- **Assistant-only masking (`labels = -100` on non-assistant tokens):** Mask system prompts, user turns, and deterministic tool outputs (`tool` role stdout). Supervise assistant reasoning/answers **and** the assistant's end-of-turn/EOS token so the model learns when to stop.
- **Double-templating:** Verify that a trainer (TRL, Axolotl, LLaMA-Factory) is not calling `apply_chat_template` on already-rendered strings (symptom: duplicated `<|im_start|>` headers).
- **`pad_id == eos_id` trap:** Many tokenizers default `pad_token = eos_token`. If a collator masks every token equal to `pad_token_id` with `-100`, it silently strips EOS supervision and causes endless generation at inference. Assign a distinct pad token or mask padding strictly via sequence length / attention mask.
- **Truncation death:** When prompts exceed `max_seq_length`, right-truncation removes the entire assistant turn (`0%` supervised tokens), silently producing NaN or zero-gradient microbatches. Log fraction of zero-label samples and filter or budget sequence length explicitly.

## Gradient-accumulation and cross-rank loss normalization

Standard cross-entropy averaged per microbatch and then averaged across `gradient_accumulation_steps` and DP ranks over-weights short completions and biases the effective learning rate whenever microbatches contain unequal numbers of supervised tokens.

- **Required invariant:** Sum token losses across all accumulation microbatches and DP ranks, then divide by the **global count of supervised tokens** (`labels != -100`) in the effective optimizer step.
- **Verification probe:** Compare the gradient norm and parameter update of 1 large batch (containing one short and one long sequence) against 2 accumulated microbatches (short in microbatch 1, long in microbatch 2) on the same weights.

## Sequence packing and isolation testing

Concatenating multiple documents separated only by EOS allows cross-document attention and corrupts RoPE positions.

- Use padding-free varlen packing (`DataCollatorWithFlattening`, `padding_free=True`) passing cumulative sequence lengths `cu_seqlens` to `flash_attn_varlen_func` and resetting `position_ids` to `0` at every boundary.
- **VLM 3D `mRoPE` warning:** Models with 3D `position_ids` (`[3, B, L]`) break naive 2D packing collators and can cause silent position corruption or CUDA illegal memory access. Verify `position_ids` shape and visual-token alignment after collation.
- **Reliable isolation probe (avoid BF16 false alarms):** Do **not** require `max(|logits_B - logits_B'|) == 0.0` under BF16 FlashAttention varlen kernels, because changing preceding token lengths shifts threadblock reduction order (`~1e-3` BF16 jitter). Instead:
  1. Disable dropout and construct a packed batch `[Doc A, Doc B]`.
  2. Compute `loss_B` strictly over `Doc B` tokens and check **`grad(loss_B, embed_A).abs().max() == 0.0`** in autograd (exact `0.0` even under BF16 FlashAttention), OR run FP32 math-SDPA (`atol=1e-5`) against a repeat-run noise floor.
  3. Always run a **deliberately leaky positive control** (remove `cu_seqlens` / boundary reset) to prove the test actually fails when cross-document attention leaks.
