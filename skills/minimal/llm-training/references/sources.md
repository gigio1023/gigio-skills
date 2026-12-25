# Sources and Scope Boundaries

Primary 2019–2026 papers and technical reports synthesized into `llm-training` (empirical recipes are date-scoped hypotheses, not universal laws; verify framework flags against the installed version):

## Data, Contamination, and Packing
- Oren et al., *Proving Test Set Contamination in Black-Box Language Models* (ICLR 2024) — exchangeability permutation tests.
- Zhang et al., *Min-K%++: Improved Baseline for Detecting Pre-Training Data from Large Language Models* (Apr 2024 / ICLR 2025) — normalized low-probability membership scoring.
- Shumailov et al., *AI models collapse when trained on recursively generated data* (*Nature*, Jul 2024) & Gerstgrasser et al., *Is Model Collapse Inevitable?* (COLM 2024) — replacement collapse vs. accumulation stability.
- Xie et al., *DoReMi* (2023); Liu et al., *RegMix* (Jul 2024 / ICLR 2025); Lambert et al., *Tülu 3* (AllenAI, Nov 2024, `arXiv:2411.15124`) — data mixing, multi-stage decontamination, on-policy preference pairs, RLVR.

## SFT, LoRA, Distillation, and Safety Retention
- Karpathy, *A Recipe for Training Neural Networks* (2019) — step-0 loss, single-batch overfit, input-independent sanity checks.
- Qi et al., *Fine-tuning Aligned Language Models Compromises Safety, Even When Users Do Not Intend To!* (Oct 2023, `arXiv:2310.03693`); Röttger et al., *XSTest* (2023, `arXiv:2308.01263`); Arditi et al., *Refusal in Language Models Is Mediated by a Single Direction* (Jun 2024, `arXiv:2406.11717`).
- Kalajdzievski, *A Rank Stabilization Scaling Factor for Fine-Tuning with LoRA (rsLoRA)* (Dec 2023, `arXiv:2312.03732`); Biderman et al., *LoRA Learns Less and Forgets Less* (TMLR, Aug 2024, `arXiv:2405.09673`).
- Betley et al., *Emergent Misalignment: Narrow Finetuning Can Produce Broadly Misaligned LLMs* (Feb 2025 / ICML 2025 Oral, `arXiv:2502.17424`).
- Thinking Machines Lab, *LoRA Without Regret* (Sept 2025) & *On-Policy Distillation* (Oct 2025).
- Hu et al., *MiniCPM / WSD* (2024) & Hägele et al., *Scaling Laws and Compute-Optimal Training Beyond Fixed Training Durations* (2024/2025).

## RL, RLVR, and Reward Hacking
- Schulman, *Approximating KL Divergence* (2020) — $k_1/k_2/k_3$ estimators; Gao et al., *Scaling Laws for Reward Model Overoptimization* (ICML 2023).
- Rafailov et al., *DPO* (2023); Park et al., *Disentangling Length from Quality in DPO* (Mar 2024); Meng et al., *SimPO* (NeurIPS 2024).
- Shao et al., *DeepSeekMath / GRPO* (Feb 2024, `arXiv:2402.03300`); DeepSeek-AI, *DeepSeek-R1* (Jan 2025, `arXiv:2501.12948`).
- Liu et al., *Understanding R1-Zero-Like Training / Dr. GRPO* (Mar 2025, `arXiv:2503.20783`); ByteDance Seed, *DAPO* (Mar 2025, `arXiv:2503.14476`); Cui et al., *The Entropy Mechanism of RL for Reasoning LLMs* (May 2025, `arXiv:2505.22617`); MiniMax, *CISPO* (Jun 2025, `arXiv:2506.13585`); Qwen Team, *GSPO* (Jul 2025, `arXiv:2507.18071`).
- Denison et al., *Sycophancy to Subterfuge* (Anthropic, Jun 2024); Baker et al., *Monitoring Reasoning Models for Misbehavior and Risks of Promoting Obfuscation* (OpenAI, Mar 2025); MacDiarmid et al., *Natural Emergent Misalignment from Reward Hacking in Production RL* (Anthropic, Nov 2025).

## Distributed Stability and Train–Inference Mismatch
- Zamirai et al., *Revisiting BFloat16 Training* (2020) — Kahan summation / BF16 update swamping.
- DeepSeek-AI, *DeepSeek-V3* (Dec 2024, `arXiv:2412.19437`); OLMo Team, *2 OLMo 2 Furious* (Jan 2025, `arXiv:2501.00656`); HuggingFace, *The Ultra-Scale Playbook* (2025).
- Yao et al., *Your Efficient RL Framework Secretly Brings You Off-Policy RL Training* (Aug 2025); Horace He / Thinking Machines Lab, *Defeating Nondeterminism in LLM Inference* (Sept 2025); Liu et al., *When Speed Kills Stability* (Sept 2025); Qi et al., *Defeating the Training-Inference Mismatch via FP16* (Oct 2025, `arXiv:2510.26788`).
