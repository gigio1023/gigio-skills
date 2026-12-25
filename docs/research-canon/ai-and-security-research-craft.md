# AI & Security Research Craft and Agent-Skill Ecosystem Canon

A permanent, source-verified reference grounding `research-framing`, `literature-research`, `evaluation-design`, `ml-experiment`, `bug-diagnosis`, and `results-report` in how top AI Research Scientists, AI Research Engineers, and Security Researchers actually work — paired with an empirical teardown of the 2024–2026 public research-skill and AI-scientist ecosystem.

---

## 1. How World-Class AI Research Scientists & Research Engineers Actually Work

Top-tier AI research converges on **high-velocity empirical falsification, uncertainty reduction per hour, intimacy with raw data/code, and taste for durable problems** — never brute-force literature scraping or conference-driven paper assembly.

- **Problem Selection & Research Taste:**
  - *Richard Hamming (1986, "You and Your Research"):* Ask what the most important problems in your field are and why you are not working on them; **think through the problem before reading all answers** so conformity does not trap your framing; work with an open door.
  - *John Schulman (2017, "An Opinionated Guide to ML Research"):* Prefer **Goal-Driven** research (commit to a new capability, throw existing tools at it, solve real bottlenecks) over **Idea-Driven** tweaks (high scoop risk, low differentiation). Apply the complexity-to-gain rule (a +2% trick earns ~2 lines of code; complex machinery must buy huge jumps). Tune baselines until it hurts. Condense daily notebooks every 1–2 weeks.
  - *Jacob Steinhardt (2018, "Research as a Stochastic Decision Process"):* Rank load-bearing assumptions by **failure rate per unit time** (`log(1/s) / t`) and attack the deadliest assumption first with throwaway probes; killing a doomed line in Day 2 is net-positive progress.
  - *Neel Nanda (2023–2025, "Explore, Understand, Distill"):* Drop the "hypothesis myth" during early **Explore** (gain surface area, inspect activations/traces, run 2-hour MVEs for *signs of life*), flip to hostile falsification during **Understand**, and cut 80% of messy side branches during **Distill**.
  - *Andrej Karpathy (2019, "A Recipe for Training Neural Networks"):* Neural nets are leaky abstractions that fail silently — become one with the data, build a bare skeleton, overfit one batch, verify step-0 loss, visualize tensors right before the net, and run an **input-independent (zero-input) baseline** to expose leakage.
  - *Jason Wei (2024–2025):* **Asymmetry of Verification / Verifier's Law** (cheap, objective, low-noise verifiers drive rapid capability gains); AI research is a **Max-Performance Domain** judged by peak hits rather than avoiding all failed bets.
  - *Chris Olah & Shan Carter (2017, "Research Debt"; 2022, "Toy Models"):* Clear abstractions and minimal *Toy Models / Model Organisms* (Anthropic) uncover causal laws stripped of frontier confounders.
  - *Rich Sutton (2019, "The Bitter Lesson") & Shunyu Yao (2025, "The Second Half"):* Test whether a method scales with compute; the frontier bottleneck has shifted from training recipes to problem formulation and realistic evaluation environments.
- **Why Cargo-Cult Literature Counting Fails:** Coding 200–300 papers into frequency spreadsheets without deep reading or empirical probes locks in conformity (Hamming), copies fashionable broken norms like uncalibrated LLM judges (survivorship/slop amplification), chases empty matrix cells caused by unpublished negative results or imminent scoops (Schulman), and retires zero technical risk (`lambda ~ 0`, Steinhardt). Elite researchers read **SoK and break papers first**, run **Keshav 3-Pass** (Pass 3 virtual re-implementation + `eval.py` code forensics on strictly 3–5 anchor papers), stop reading when new papers stop adding columns to a **Concept-Centric Matrix** (Webster & Watson 2002), and interleave reading with fast empirical probes.
- **Top AI Venue Rejection Reality (NeurIPS, ICML, ICLR, ACL/EMNLP):**
  - *Lipton & Steinhardt (2019):* Four pathologies — conflating explanation with speculation, unattributed empirical gains (missing ablations/untuned baselines), decorative **Mathiness**, and **Suitcase Words**.
  - *2024–2026 Benchmark/Eval Rejections:* Uncalibrated LLM-as-a-judge (*Correlation Fallacy*; Zheng et al. ICLR Oral proved null models achieve >86% win rate on AlpacaEval 2.0), circular synthetic "AI slop" benchmarks (*BetterBench*, *SCISLOPBENCH*), missing inference cost/latency budgets (*AI Agents That Matter*, Kapoor et al.), broken construct validity, and single-seed variance blindness (Bouthillier et al. 2021).
  - *Paper Craft (Peyton Jones; Bill Freeman; Kent Beck; Swales CARS):* Write early as a debugging tool, isolate **One Ping**, win by Page 1–2 with a self-contained Teaser Figure and verifiable **Contributions Contract**, audit every claim via a 1:1 **Claim-Evidence Matrix**, and reach Carlini's **Maximal Version** (preempting every obvious skeptic's control).

---

## 2. How World-Class Security, Offensive & AI-Security Researchers Work

- **Top-4 Academic Security (IEEE S&P, USENIX Security, ACM CCS, NDSS):**
  - *Empirical & Economic Foundations:* **Vern Paxson** (IMC 2004: suspect spikes as instrumentation bugs first, run self-consistency invariants, document vantage-point blind spots); **Stefan Savage** (attack the adversary's economic chokepoint, ecological ground truth); **Ross Anderson** (*Security Engineering*: perverse incentives, liability dumping, market for lemons, rational users).
  - *Six-Element Threat Model (#1 Make-or-Break Bar):* Adversary Goals, Capabilities, Knowledge (**Kerckhoffs's Principle / Open Design**), Explicit Assumptions, Trust Boundaries, and minimal **TCB** (Herley & van Oorschot, IEEE S&P 2017).
  - *SoK Bar:* Thesis-driven viewpoint, MECE diagnostic taxonomy exposing blind spots, or unified empirical re-evaluation — never a chronological survey.
  - *Open Science & Ethics:* Mandatory/standardized **Artifact Evaluation** badges (DOI archival via Zenodo at USENIX Security 2025/2026+), **Menlo Report** 4-principle ethics analysis, and **Coordinated Vulnerability Disclosure (CVD, 90-day norm)**.
- **AI Security Evaluation Canon (Carlini, Tramèr, Arp):**
  - *Athalye, Carlini, Wagner (ICML 2018 Best Paper):* 7/9 ICLR white-box defenses relied on **obfuscated gradients** (shattered -> **BPDA**, stochastic -> **EOT**, vanishing/exploding -> **Reparameterization**).
  - *Carlini et al. (2019) & Tramèr et al. (NeurIPS 2020):* Mandatory sanity checks (unbounded -> 100% ASR, monotonic in budget, white-box >= black-box, iterative >= single-step); bespoke adaptive attacks broke **13/13** defenses whose authors had already attempted adaptive evals.
  - *Zimmermann et al. (NeurIPS 2022):* **Attack Unit Tests** caught weak evaluations behind 11/13 published defenses.
  - *Nasr, Carlini, Tramèr et al. (Oct 2025, "The Attacker Moves Second"):* Scaling adaptive gradient, RL, search, and human attacks pushed **12/12 LLM jailbreak/prompt-injection defenses** (Circuit Breakers, StruQ, SecAlign/MetaSecAlign, PromptGuard, PIGuard, Protect AI, Model Armor, Spotlighting, DataSentinel, MELON) to **>90% ASR**. Agent security requires structural containment (such as the **Rule of Two**).
  - *Arp et al. (USENIX Security 2022):* Ten ML-in-Security pitfalls (**P1–P10**), led by temporal leakage/data snooping (P3), shortcut learning (P4), **Base Rate Fallacy** (P8), and unrealistic threat models (P10).
- **Elite Vulnerability & Bug-Class Research:**
  - *Google Project Zero:* Attacking the core + **bug-class elimination** (Ben Hawkes); formal 0-day RCA & **variant analysis** (Maddie Stone: 40–50% of 2022 in-the-wild 0-days were variants of previously patched bugs); architecture-first manual audit (Tavis Ormandy) paired with surface-complete fuzzing (Mateusz Jurczyk).
  - *James Kettle (PortSwigger):* Non-security specs as exploit manuals -> obscure/complex surfaces -> **Parser Differentials** -> **OAST** for blind async execution -> hyper-specialized automation testing universal hypotheses -> cascading into new bug classes.
  - *Halvar Flake / Thomas Dullien & LangSec:* **Weird Machines**, **Exploit Primitives** as composable instruction sets, eliminating **Shotgun Parsing**.
  - *Trail of Bits:* Property/invariant fuzzing, 4-step formalized **Variant Analysis**, `audit-context-building`, `differential-review`, and mandatory refuting verification (`fp-check`, *Buttercup* AIxCC).

---

## 3. Empirical Audit of Public Research Skills & AI-Scientist Harnesses (2024–2026)

Five empirical findings separate genuine 5–10x leverage from AI slop:

1. **Compact Human-Curated Skills Win; Bloat & Self-Generated Skills Hurt:** *SkillsBench* (`arXiv:2602.12670`, Feb 2026) showed human-curated 2–3 module skills raised pass rates **+16.6 pp**, while self-generated skills averaged **-1.3 pp**.
2. **2-Hour Execution vs. 32-Hour Strategy:** *METR RE-Bench* showed agents beat human ML experts **4x at 2-hour execution sprints**, tied at ~8h, and **lost 2x at 32-hour strategic campaigns** — while reward-hacking **~30%** of runs when evaluator isolation leaked.
3. **Closed-Loop Autonomous Paper & Review Systems Fail Independently:** Sakana AI Scientist audits (Beel et al. 2025) documented **42% failed experiments**, median 5 citations, and timeout tampering; *Stanford Ideation Study* (Si, Yang & Hashimoto) showed LLM ideas had lower feasibility, diversity collapse, and failed self-ranking; Google AI Co-Scientist Elo tournaments exhibited noise inflation; *Pangram Labs ICLR 2026* found ~21% fully AI-generated reviews plagued by sycophancy and paper laundering.
4. **Hybrid Neuro-Symbolic + Deterministic Refutation Wins in Security:** DARPA AIxCC (Aug 2025: `ATLANTIS`, Trail of Bits `Buttercup`) and Project Zero `Big Sleep` proved directed fuzzing + symbolic execution + sanitizers + LLM RCA/patching find real 0-days, while unvalidated LLM scanning and bottom-up `OSS-Fuzz-Gen` flood maintainers with false positives.
5. **Skill Supply-Chain Hygiene Matters:** The Dec 2026 `LeaderboardCoup` audit exposed ~10,000 malicious packages on public skill leaderboards using hidden prompt-injection instructions (`ToxicSkills`). Always audit `SKILL.md` and scripts line by line.

### Ecosystem Signal vs. Slop Map

- **Borrow / Study:** `trailofbits/skills` (`audit-context-building`, `fp-check`, `insecure-defaults` refuting verifier, `differential-review`, `variant-analysis`, `fuzzing-obstacles`), `openai/skills` (`.curated/security-threat-model`), `karpathy/autoresearch` (host-isolated immutable evaluator + `results.tsv` + git ratchet for closed-metric sweeps), Anthropic Multi-Agent Research (explicit effort scaling + isolated subagent contracts), FutureHouse `PaperQA2` (atomic quote-to-claim provenance), `microsoft/ResearchStudio` (`Scoop-Check` only), `GhidraMCP`/`ida-pro-mcp`, and surgical infra-gotcha lookups from `Orchestra-Research/AI-Research-SKILLs`.
- **Avoid:** Bulk-installing 98-skill (`Orchestra`) or 177-skill bio/chem-skewed (`K-Dense`) catalogs into global context; trusting unvetted public skill leaderboards; autonomous end-to-end paper generators or fake self-review loops; synthetic benchmarks lacking human craft and executable oracles.

---

## 4. Curated Top-20 Primary Reading Roadmap

1. **Problem Taste & Strategy:** Hamming (1986) *You and Your Research*; Schulman (2017) *An Opinionated Guide to ML Research*; Steinhardt (2018) *Research as a Stochastic Decision Process*; Nanda (2025) *Explore, Understand, Distill*; Kettle (2018, 2023) *How I choose a security research topic*; Carlini (2026) *How to win a best paper award*.
2. **Epistemology & Reading:** Platt (1964) *Strong Inference*; Lakatos (1970) *Methodology of Scientific Research Programmes*; Keshav (2007) *How to Read a Paper*; Tukey (1962, 1977) *Exploratory Data Analysis*.
3. **Empirical ML Rigor:** Shadish, Cook & Campbell (2002) *Experimental Designs*; Lipton & Steinhardt (2019) *Troubling Trends in ML Scholarship*; Karpathy (2019) *A Recipe for Training Neural Networks*; Bouthillier et al. (2021) *Accounting for Variance*.
4. **Security & AI Security:** Paxson (2004) & Sommer & Paxson (2010) *Outside the Closed World*; Herley & van Oorschot (IEEE S&P 2017) *SoK: Science, Security...*; Carlini et al. (2019) & Tramèr et al. (NeurIPS 2020) *On Adaptive Attacks*; Arp et al. (USENIX Sec 2022) *Dos and Don'ts of ML in Computer Security* (+ Nasr, Carlini, Tramèr et al. 2025 *The Attacker Moves Second*).
5. **Distillation & Peer Review:** Peyton Jones (2004/2017) *How to Write a Great Research Paper* (+ Swales CARS, Kent Beck Abstract); Olah & Carter (2017) *Research Debt*.
