# Threat Model Rigor & AI vs. Security Venue Alignment

## Six-Element Threat Model Contract

Required for any security, offensive, privacy, or AI-safety claim (Herley & van Oorschot, IEEE S&P 2017; OpenAI repo-grounded threat-modeling pattern; Saltzer & Schroeder Open Design):

1. **Adversary Goals:** Exact security property violated (confidentiality, integrity, availability, privilege escalation, unauthorized tool execution, cross-tenant leakage, evasion, poisoning).
2. **Adversary Capabilities:** Exact actions, query/compute budgets, and entry points (unauthenticated remote, co-located tenant, untrusted web content, poisoned training slice, adaptive API caller).
3. **Adversary Knowledge (Kerckhoffs's Principle):** Assume full knowledge of system architecture, source code, and defense mechanism; only cryptographic keys or explicitly isolated runtime secrets remain hidden. Justify any weaker black-box/gray-box boundary from real deployment constraints.
4. **Explicit Assumptions:** Environmental invariants that must hold (trusted hypervisor, verified boot, intact OS isolation).
5. **Trust Boundaries:** Exact lines where privilege or trust shifts (user vs. kernel, tenant A vs. tenant B, system instructions vs. untrusted tool output).
6. **Trusted Computing Base (TCB):** Minimal set of hardware, firmware, and software whose compromise breaks the claim.

**Instant-reject traps:** Strawman/toy adversaries; waving away load-bearing adaptive attacks or side channels as "out of scope"; treating probabilistic prompt filters or guardrails as hard security boundaries (apply structural containment such as the *Rule of Two*: never combine untrusted inputs, sensitive data access, and external state-changing actions in one unisolated agent session).

**AI-system operational failure-mode scan** (check alongside adversarial threat models): silent upstream context/revision loss, untrusted data treated as instructions across tool boundaries, partial completion or duplicate retries mutating state, hidden dataset/distribution skew, and uncalibrated automated graders masking rare-class failures.

## Venue Clash Matrix: AI Venues vs. Top-4 Security Venues vs. IEEE SaTML

Choose the target venue *from the nature of the contribution*, not retroactively after failing elsewhere.

| Dimension | AI / ML Venues (NeurIPS, ICML, ICLR, ACL/EMNLP) | Top-4 Security (IEEE S&P, USENIX Security, CCS, NDSS) | Bridge Venue (IEEE SaTML) |
| --- | --- | --- | --- |
| **Core Winning Signal** | New algorithm, mechanism insight, scaling/theory, or broad benchmark exposing a real capability gap | Systemic flaw in deployed systems, realistic threat model, end-to-end attack/defense impact, ecological ground truth | ML depth combined with S&P-level threat modeling and adaptive evaluation |
| **Threat Model Bar** | Stylized settings sometimes pass, though scrutiny is rising | **Make-or-break.** Missing any of the 6 elements or Kerckhoffs = desk/instant reject | Strict ML-adapted S&P bar |
| **Defense Scrutiny** | Demands matched baselines and ablations; adaptive rigor varies by reviewer | Deeply skeptical of heuristic/ML defenses; requires custom **adaptive attacks** and deployment cost | Authors expected to break their own defense before submitting |
| **Attack Scrutiny** | Demands generalizable mechanism across models/settings; single-system bugs look narrow | Rewards real-world impact on deployed engines/clients even if the mechanism is simple | Beyond toy datasets; fundamental or practical significance |
| **Evaluation & Metrics** | Average-case performance, ablations, variance, cost/latency (`pass@k` and `pass^k`) | Worst-case adaptive ASR, chronological splits, low-FPR operating points (*Base Rate Fallacy* check), real overhead | Adaptive worst-case ASR + Carlini sanity checks + utility trade-off |
| **Open Science & Ethics** | Paper checklist, AI-use disclosure, reproducibility | Strict AE badges (DOI archival at USENIX Sec), **Menlo Report** ethics appendix, **CVD** (90-day disclosure) | Mandatory artifact policy and disclosure norms |

## Systematization of Knowledge (SoK) Bar

An SoK paper (IEEE S&P) is **not** a chronological survey. It must deliver at least one of:
1. A sharp **new unifying thesis** challenging or clarifying field assumptions;
2. A **MECE diagnostic taxonomy** exposing blind spots or empty quadrants;
3. **Empirical re-evaluation** benchmarking competing claims under one unified threat model and testbed.
