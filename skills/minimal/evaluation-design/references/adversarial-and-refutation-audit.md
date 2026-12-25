# Adversarial Evaluation, Confounder Audit & Refuting Verifier

Use this reference whenever an evaluation supports a security, safety, privacy, robustness, or benchmark-validity claim.

## 1. Carlini & Tramèr Adaptive Robustness Protocol

Evaluating a defense against static prompt lists or off-the-shelf attacks creates false confidence (*Obfuscated Gradients*, ICML 2018; *On Adaptive Attacks*, NeurIPS 2020; *The Attacker Moves Second*, Oct 2025: 12/12 published LLM defenses pushed >90% ASR by adaptive gradient, RL, search, and human attacks). Budget 30-50% of evaluation effort to breaking your own defense:

- **Sanity Checks (Carlini et al. 2019):**
  1. Unbounded attack budget must reach **100% attack success (0% defended accuracy)**; otherwise the optimizer is broken.
  2. Attack success must increase monotonically with perturbation/query budget.
  3. White-box attack success must be `>=` black-box/transfer/random search; otherwise gradients or signals are masked.
  4. Multi-step iterative attacks must beat single-step attacks.
- **Defeat Obfuscated Signals:** Use **BPDA** for non-differentiable wrappers, **EOT** for randomized defenses, reparameterization for vanishing/exploding loops, and bespoke adaptive search/RL/human attacks targeting the exact guardrail or representation bottleneck.
- **Attack Unit Tests (Zimmermann et al. 2022):** Minimally perturb the defended system so a violation is guaranteed to exist; verify your attack finds it before trusting a low ASR.
- **Structural Containment for Agents:** Treat prompt filters and external classifiers as speed bumps, not security boundaries. Enforce structural isolation (e.g., *Rule of Two*: never combine untrusted inputs, sensitive data access, and external state-changing actions in one unisolated session).

## 2. Arp et al. (USENIX Security 2022) ML-in-Security Confounder Audit (P1-P10)

Audit every security-ML pipeline against all ten pitfalls:
1. **Sampling Bias (P1)** & **Label Inaccuracy (P2):** Verify data sources represent real deployment distributions and audit raw labels.
2. **Data Snooping / Temporal Leakage (P3):** Enforce strict chronological train/test splits; fit scalers, tokenizers, and feature selectors strictly inside train folds.
3. **Spurious Correlations / Shortcut Learning (P4):** Check input-independent and feature-attribution baselines so the model is not keying on file paths, timestamps, lengths, or headers.
4. **Biased Parameters (P5):** Never tune decision thresholds or hyperparameters on the test split.
5. **Inappropriate Baselines (P6)** & **Measures (P7):** Match tuning budgets; avoid raw accuracy or high-FPR ROC-AUC on imbalanced threats.
6. **Base Rate Fallacy (P8):** Report TPR and precision at operationally viable low FPR (e.g., `FPR <= 1e-4`), not balanced 50/50 lab splits.
7. **Lab-Only Eval (P9)** & **Inappropriate Threat Model (P10):** Test under temporal drift, real serving constraints, and Kerckhoffs-compliant adversaries.

## 3. Trail of Bits Refuting-Verifier Pattern (`fp-check`) & Immutable Evaluators

- **Separate Refuting Verifier:** Never let the generating agent grade its own finding or headline result. Run an independent verifier session whose explicit objective is to *refute* the claim — checking leakage, broken preconditions, null-model shortcuts (Zheng et al. ICLR Oral: null models beating AlpacaEval 2.0 judges), and exact reproducibility.
- **Host-Isolated Immutable Evaluator:** When agents iterate inside an automated optimization or eval loop, enforce read-only evaluator code, fixed splits, and external wall-clock timeouts **outside the agent's writable workspace** to block reward hacking (timeout tampering, grader monkey-patching, weight copying).
