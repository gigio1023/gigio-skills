# Protocol Reference, Worked Example, and Canon Brief Template

Use this reference to calibrate density, distinguish real threshold concepts from glossary fluff, and structure persistent `canon` briefs when requested.

## Contents

- [Quality bar for every section](#quality-bar-for-every-section)
- [Worked synthetic example (`quick` mode)](#worked-synthetic-example-quick-mode)
- [Durable `canon` brief template](#durable-canon-brief-template-use-only-on-explicit-canon-request)

## Quality bar for every section

| Section | Pass bar | Fail sign |
| --- | --- | --- |
| **0. Problem split** | Distinguishes genuinely different problem classes with an observable sign | Splits wording trivia or skips split when input is clearly multi-way |
| **1. Threshold concepts** | 4–6 decision-changing concepts, each tied to a concrete failure mode, verified anchor, and agent ask | 12+ textbook definitions with no mapping to the user's task or unverified links |
| **2. Cross-field analogies** | Maps relational structure *and* states where the analogy breaks | Decorative metaphors ("like an orchestra") with no failure boundary |
| **3. Top-practitioner lens** | Names rawest unfiltered artifact, separates settled vs. contested, gives an external oracle | Cites summaries, presents heuristics as law, or leaves "does it look good?" as the oracle |
| **4. Blind spots** | 2–3 silent confounders or constraints missing from the prompt | Generic reminders ("don't forget edge cases") |
| **5. Handoff** | Actionable rewritten prompt + one immediate first probe | Open-ended reading list that invites endless vocabulary loops |

## Worked synthetic example (`quick` mode)

**User input:** *"I want a monitor that warns us when our search ranking gets worse after a model update, without spamming Slack with false alarms."*

### 0. Problem split

This description can name three distinct problems:

1. **Online change-point detection** (post-deploy silent degradation on live traffic) — *sign:* regressions appear after rollout or due to query drift, not just offline model swaps.
2. **Offline interleaving / counterfactual evaluation** (pre-deploy ranking gate) — *sign:* you want to block bad models before traffic ever sees them.
3. **Alert fatigue / false-discovery control** (statistical decision threshold on noisy daily metrics) — *sign:* the metric already exists, but repeated peeking triggers false positives.

**Selected frame:** #1 + #3 combined (**sequential online regression detection for ranking**) because the user asked for a live post-update monitor with false-alarm control. Redirect if you want a pre-deploy gate (#2) instead.

### 1. Threshold concepts (ranked by decision leverage)

1. **Always-valid p-values / sequential testing** — Hypothesis tests whose false-positive rate stays bounded even when you check the dashboard continuously rather than once at a fixed sample size.
   - *Maps to:* "warns us after an update without spamming false alarms."
   - *Failure mode without it:* Running a fixed-horizon t-test every hour inflates a nominal 5% false-alarm rate above 30% (*peeking problem*).
   - *Anchor:* Johari et al., *Always Valid Inference* (Operations Research, 2022) — verify URL before citing in live runs.
   - *Ask an agent for:* "Implement a mixture sequential probability ratio test (mSPRT) or group-sequential boundary instead of a rolling z-test."
2. **Sample Ratio Mismatch (SRM)** — A chi-square check verifying that traffic split ratios match the configured allocation before reading any quality metric.
   - *Maps to:* comparing old vs. new ranker behavior after rollout.
   - *Failure mode without it:* A logging bug or bot filter drops 2% of new-model traffic and creates a phantom ranking regression or fake win.
   - *Anchor:* Fabijan et al., *Diagnosing Sample Ratio Mismatch in Online Controlled Experiments* (KDD, 2019).
   - *Ask an agent for:* "Add a hard SRM chi-square gate (`p < 1e-4`) that halts quality alerts and flags instrumentation drift first."
3. **Position bias & click-model debiasing** — Users click top slots because of rank position, not pure relevance; raw CTR conflates relevance with layout.
   - *Maps to:* measuring whether "search ranking gets worse" from live clicks.
   - *Failure mode without it:* A UI snippet change shifts clicks down one slot and triggers a fake model-regression alert.
   - *Anchor:* Joachims et al., *Unbiased Learning-to-Rank with Biased Feedback* (WSDM, 2017).
   - *Ask an agent for:* "Track inverse-propensity-weighted (IPW) NDCG or query-reformulation / abandonment rate alongside raw top-3 click share."
4. **CUSUM / EWMA control charts** — Cumulative-sum or exponentially weighted detectors that catch small, persistent shifts faster than single-window thresholds.
   - *Maps to:* catching a subtle 1–2% ranking drop without reacting to single-hour noise spikes.
   - *Failure mode without it:* Point-in-time z-score alerts either miss steady drift or fire on transient traffic bursts.
   - *Anchor:* E. S. Page, *Continuous Inspection Schemes* (Biometrika, 1954).
   - *Ask an agent for:* "Replay the last 30 days of historical logs to calibrate CUSUM drift `k` and threshold `h` to at most one false alarm per quarter."

*Secondary terms worth knowing:* `interleaving (Team Draft)`, `CUPED variance reduction`, `zero-result rate`, `guardrail vs. OEC metric`, `seasonality decomposition`.

### 2. Cross-field analogies

- **Statistical Process Control (manufacturing QA)**
  - *Carries over:* Separating common-cause noise from special-cause shift via CUSUM/EWMA and calibrating Average Run Length (`ARL0`) to bound false-alarm frequency.
  - *Where it breaks:* Factory parts are roughly stationary and i.i.d.; search traffic has sharp diurnal/weekly seasonality, power-law head queries, and correlated user sessions.
  - *Borrow back:* `ARL0` (mean time between false alarms), `ARL1` (mean detection delay), `control limits`.
- **Radar / Signal Detection Theory (electrical engineering)**
  - *Carries over:* Treating alert tuning as an explicit operating-point choice on a precision-delay-false-alarm frontier rather than picking `p < 0.05` by habit.
  - *Where it breaks:* Search relevance lacks an instantaneous ground-truth label; delayed feedback and query-mix shifts distort the noise floor.
  - *Borrow back:* `constant false-alarm rate (CFAR)`, `operating point`, `detection delay`.

### 3. Top-practitioner lens

- **Rawest starting material:** Raw per-query impression + click + timestamp logs for 30+ days (including at least two past real regressions or synthetic rank-degradation injections), not pre-aggregated daily CTR charts.
- **Settled vs. contested:** *Settled:* fixed-horizon tests fail under continuous peeking; SRM must run before metric alerts. *Contested:* whether click-based surrogates beat LLM-judged offline query panels for long-tail relevance drift.
- **External oracle:** Inject known synthetic ranking regressions (e.g., swapping positions 1 and 3 on 5% of queries) into historical logs and measure actual detection delay (`ARL1`) alongside true historical false-alarm rate (`ARL0`).

### 4. Unmentioned blind spots

1. **Query-mix shift vs. ranker regression**: A breaking news event shifts query distribution without any model bug; slice or stratify by head/torso/tail query buckets.
2. **Logging / pipeline latency**: Late-arriving click events look like a sudden CTR crash at the trailing edge of a real-time window.
3. **Unit of randomization**: Multiple clicks inside one search session are correlated; computing variance per click instead of per session/user understates noise and spikes false alarms.

### 5. Rewritten prompt + first probe (`quick`)

> **Rewritten prompt:**
> Inspect our raw search impression/click logs from the past 30 days (grouped by user session, excluding incomplete trailing latency windows). First add an SRM health check and slice head vs. tail query mix. Prototype two sequential online detectors—(a) session-clustered CUSUM on abandonment + top-3 IPW click share and (b) seasonality-adjusted EWMA—and benchmark both against synthetic rank-swap injections (1%, 3%, 5% position 1↔3 swaps) and clean historical days. Report measured false-alarm rate (`ARL0`) and detection delay (`ARL1`) so we can pick the operating point; leave the tolerable Slack alert cadence for me to choose.
>
> **Immediate first probe (before further reading):** Pull 14 days of raw session-level impression/click logs, plot hourly session volume and click-completeness lag, and verify whether past deploys show any SRM or trailing-window drop.

---

## Durable `canon` brief template (use only on explicit `canon` request)

```markdown
# Domain Brief: <Topic>

- **Date:** YYYY-MM-DD
- **Selected problem frame:** <Term + 1-line rationale; rejected candidate frames>
- **Rawest starting material:** <Exact artifact / log / file>
- **External oracle:** <Objective verification signal>

## Threshold Concepts

| Concept | Plain Meaning | Failure Mode Without It | Primary Anchor | Agent Instruction |
| --- | --- | --- | --- | --- |

*Secondary index:* `term-1`, `term-2`, `term-3`

## Cross-Field Map

| Neighboring Field | Carries Over | Where Analogy Breaks | Borrowed Terms |
| --- | --- | --- | --- |

## Settled vs. Contested

- **Settled:** ...
- **Contested:** ...

## Blind Spots & Immediate First Probe

- **Blind spots:** ...
- **First probe:** ...
```
