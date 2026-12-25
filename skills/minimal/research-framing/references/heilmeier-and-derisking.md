# Heilmeier Framing, Steinhardt De-Risking & Kill Criteria

## One-Page Heilmeier Catechism (Jargon-Free Test)

Adapted from George Heilmeier (DARPA, 1975) and John Schulman (*An Opinionated Guide to ML Research*):

1. **What are you trying to do?** State the objective in plain language without naming your proposed technique.
2. **How is it done today, and what are the limits of current practice?** Name the real failure mode or bottleneck.
3. **What is new in your approach, and why do you think it will succeed?** State the causal mechanism, not buzzwords.
4. **Why now?** What changed (compute, model capability, system architecture, deployment boundary) that makes this tractable now?
5. **Who cares?** If you succeed, what decision, capability, or security guarantee actually changes?
6. **What are the risks?** Name the top 2-3 assumptions whose failure kills the project (run a 5-minute *Pre-mortem*: assume it failed 3 months from now — why?).
7. **Cost and timeline?** Compute, human verification time, and data acquisition budget.
8. **Mid-term and final "exams"?** The concrete falsifiable experiments that decide continue, pivot, or kill.

Check against **ITN** (*Impact × Tractability × Neglectedness*) and **Rich Sutton's Bitter Lesson**: ask whether the gain scales with compute or will be swallowed by the next base model release.

When choosing between **competing research topics** under the same time and compute budget, compare them side by side on: (1) strongest realistic contribution if everything works, (2) closest precedent under any name, (3) riskiest assumption and cheapest first discriminating probe, (4) result that would justify dropping it, and (5) **opportunity cost** (what the other track forfeits).

## Steinhardt Failure-Rate Priority

Adapted from Jacob Steinhardt (*Research as a Stochastic Decision Process*):

A research project succeeds only if every load-bearing assumption holds. Running easy or fast low-risk steps first burns weeks before testing the fatal unknown. Rank candidate probes by **expected risk retired per hour**:

$$\lambda = \frac{\log(1 / s)}{t}$$

where $s \in (0, 1)$ is the estimated probability the assumption holds and $t$ is the hours required to test it.

| Probe candidate | Survival prob `s` | Test time `t` (h) | Priority `log(1/s)/t` | Order |
| --- | ---: | ---: | ---: | --- |
| Does an adaptive attacker bypass the core defense on 20 cases? | 0.40 | 4 | 0.229 | **1st (run today)** |
| Does the dumb heuristic baseline already hit 85% of oracle? | 0.50 | 3 | 0.231 | **1st (run today)** |
| Build distributed multi-node benchmark harness | 0.95 | 40 | 0.001 | **Last (only after survival)** |

## Dumb / Oracle Headroom Bracket

Before designing a complex method or training pipeline, measure two bounds on a small fixed slice:

- **Dumb / Null Lower Bound:** majority class, random, zero-input (Karpathy input-independent baseline), regex/BM25, or unadapted prompt.
- **Oracle Upper Bound:** give the pipeline ground-truth labels, perfect retrieval, or exact trigger locations.

Proceed to custom method engineering only when `Oracle - Dumb` leaves meaningful headroom and your first MVE shows genuine *signs of life* above `Dumb`.

## Pre-Committed Kill Criteria & Living `STATE.md`

Adapted from Annie Duke (*Quit*) and Leroy & Glomb (*Ready-to-Resume Plans*):

Write the stop rule *before* running the experiment so sunk cost cannot move the goalposts:

- **Format:** `"Unless [specific verified metric or mechanism] reaches [threshold] within [budget or date], stop and [pivot / archive / reframe as negative diagnostic]."`
- **Living `STATE.md` (<=60 lines, overwritten in place):**
  - `Mode`: `Explore` | `Frame/De-risk` | `Confirm/Harden`
  - `Hypothesis & Rival`: H1 vs. H2 (including a boring/artifact null hypothesis)
  - `Verified Belief`: directly checked numbers/paths only (tag unverified agent results `[UNVERIFIED]`)
  - `Highest-VOI Next Test`: cheapest discriminating probe + what decision it changes
  - `Kill / Pivot Criteria`: concrete stop rule
  - `Ready-to-Resume`: exact file/command to open next session
  - `Decision Log`: latest 5 dated 1-line entries recording rejected paths and reopening conditions
