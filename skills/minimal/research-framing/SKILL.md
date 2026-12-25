---
name: research-framing
description: >
  Frame an AI or security research problem, choose venue and threat model, order de-risking probes by failure rate, and audit active tracks for research theater or suspected slop before spending weeks building. Use for "frame this research", "is this worth a paper?", "what should I test first?", "threat model", "check for research theater", "연구 방향 잡아줘", "이 주제로 논문 될까?", "뭐부터 검증할까?", "위협 모델 잡아줘", "이 방법이 AI slop인지 판단해줘". NOT for reading papers or checking prior art (literature-research), designing detailed rubrics or adaptive eval suites (evaluation-design), or running experiments (ml-experiment).
---

# Research Framing

Turn a vague research hunch into a falsifiable problem, a realistic threat model, a cheapest-first de-risking plan, and explicit kill criteria before writing infrastructure or paper prose. Problem choice caps impact; no amount of execution rescues a trivial or misframed question.

## 1. Separate mode before acting

Name which regime the work is in and match the rigor to it:

- **Explore (gain surface area):** Do not invent a polished hypothesis on Day 1. Run fast disposable probes and inspect raw data, traces, or targets directly to find real bottlenecks and anomalies.
- **Frame & De-risk:** Lock the problem, threat model, competing hypotheses, and cheapest kill test before committing weeks or compute.
- **Confirm / Distill:** Lock the protocol, run ablations and adaptive attacks, and audit claim-to-evidence alignment.

Never start from "what conference paper can I write?" (conference-driven research) or "where can I apply technique X?" (law of the instrument). Start from a concrete bottleneck, failure mode, or broken assumption in the real world (*Goal-Driven*, not *Idea-Driven*).

## 2. One-page Heilmeier & venue contract

Answer these six questions without buzzwords before scaling work (full template in [Heilmeier and de-risking](references/heilmeier-and-derisking.md)):

1. **Problem & current limit:** What breaks today, and why do existing methods or baselines fail?
2. **Core insight & *Why Now?*:** What new mechanism, data, shift, or boundary makes this newly tractable?
3. **Who cares & stakes:** What real decision, capability, or security boundary changes if this succeeds?
4. **Threat model / operating regime:** For any security or AI-safety claim, formalize all six elements — Adversary Goals, Capabilities, Knowledge (Kerckhoffs's principle), Assumptions, Trust Boundaries, and TCB — and verify venue fit ([venue and threat model](references/venue-and-threat-model.md)).
5. **Mid-term & final exams:** Exact quantitative or empirical conditions that prove or falsify the thesis.
6. **Kill / pivot criteria:** Pre-committed `(signal, budget or date)` trigger that stops a degenerating line cleanly.

## 3. De-risk in reverse order of survival

List the assumptions that must all hold for the project to matter. Order tests by **Steinhardt failure rate per unit time** (`log(1/s) / t`, where `s` is survival probability and `t` is test time) — attack the deadliest assumption first with a 2-hour to 2-day **Minimum Viable Experiment (MVE)** on the smallest model, data slice, or target that shows the phenomenon.

Bracket headroom immediately with two cheap bounds before building complex methods:

- **Dumb / Null Lower Bound:** random, constant, heuristic, zero-input, or unadapted baseline you must decisively beat.
- **Oracle Upper Bound:** cheating/ground-truth access showing whether enough headroom exists at all.

If `Oracle - Dumb` is tiny, or the MVE shows zero signs of life after basic sanity checks, kill or reframe immediately. Discovering a dead end in Day 2 saves months.

## 4. Circuit breaker: research theater & suspected slop

Before scaling compute, drafting a paper, or running a broad survey, run the 10-flag circuit breaker and suspected-slop audit in [slop and theater audit](references/slop-and-theater-audit.md). Stop and repair methodology if 2 or more flags fire (such as literature paralysis, single-hypothesis confirmation bias, Lakatos epicycle patching, non-adaptive security theater, or aggregate-metric blindness).

Do not brute-force code 200-300 papers to discover a topic or validate taste. Check specific suspected habits (such as uncalibrated LLM-as-a-judge or single-model adversarial filtering) against targeted critiques and your own empirical controls instead.

## 5. Living state & deterministic check

Keep one <=1-screen `STATE.md` per active track (overwritten in place, separating verified findings from `[UNVERIFIED]` agent outputs) and run the bundled check script on `STATE.md` or paper drafts before scaling:

```bash
python3 <skill-dir>/scripts/check_research_state.py STATE.md
python3 <skill-dir>/scripts/check_research_state.py --draft paper-draft.md
```
