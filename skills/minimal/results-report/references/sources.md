# Sources and Scope

Written 2026-11-30. Each entry says what was adopted, what was not, and how far the source was checked for this version. Bracketed tags in the reference files name these entries; "convention" marks a threshold this pack chose without a hard source.

## Papers and books

- [Evan Miller, "Adding Error Bars to Evals", arXiv 2411.00640](https://arxiv.org/abs/2411.00640): PDF checked for sections 2.2, 3.1, 4.2, and 5. Adopted the standard error over items, clustered standard errors, averaging K samples within an item, and paired differences. Its section 5 example of about 969 questions for a 3-point paired difference at 80% power rests on assumed variances, so no rule quotes it. The 300-unit and 10-event thresholds for CLT use are a convention.
- [Sam Bowyer, Laurence Aitchison, Desi R. Ivanova, "Don't Use the CLT in LLM Evals With Fewer Than a Few Hundred Datapoints", ICML 2025, arXiv 2503.01747](https://arxiv.org/abs/2503.01747): PDF checked for sections 3.1 to 3.3. Adopted the under-coverage of CLT and bootstrap intervals at small n, Wilson or Beta posterior intervals for independent binary items, and Bayesian models for clustered and paired designs. The paper gives no numeric cutoff; the 100-to-300 band in [interval choice](methods/interval-choice.md) is a convention.
- Lawrence D. Brown, T. Tony Cai, Anirban DasGupta, "Interval Estimation for a Binomial Proportion", Statistical Science 16(2), 2001: cited for the Wilson interval's coverage over the Wald interval; not re-read.
- James A. Hanley and Abby Lippman-Hand, "If Nothing Goes Wrong, Is Everything All Right?", JAMA 249(13), 1983: the rule of three, an upper 95% bound near 3/n after 0 events in n. Checked only through a later JAMA item that credits it.
- Thomas G. Dietterich, "Approximate Statistical Tests for Comparing Supervised Classification Learning Algorithms", Neural Computation 10(7), 1998: PDF checked. Adopted McNemar's test for two systems run once on the same items. The 25-discordant-pair switch to the exact test is a convention.
- Nathaniel Schenker and Jane F. Gentleman, "On Judging the Significance of Differences by Examining the Overlap Between Confidence Intervals", The American Statistician 55(3), 2001: checked through the abstract only. Adopted that overlap is a conservative rule with lower power than the test of the difference.
- Sarah Belia, Fiona Fidler, Jennifer Williams, Geoff Cumming, "Researchers Misunderstand Confidence Intervals and Standard Error Bars", Psychological Methods 10(4), 2005: abstract checked. Adopted the need to name what an interval is in every caption.
- Michael Correll and Michael Gleicher, "Error Bars Considered Harmful", IEEE TVCG 20(12), 2014: full text checked. Adopted the within-the-bar bias as the reason to draw estimates as dots. Its gradient and violin encodings were not adopted as defaults; the studies were small crowdsourced samples.
- William S. Cleveland and Robert McGill, "Graphical Perception", JASA 79(387), 1984, and Tamara Munzner, Visualization Analysis and Design, 2014: cited for position on a common scale and choosing a form by task; not re-read.
- [Sayash Kapoor et al., "AI Agents That Matter", arXiv 2407.01502](https://arxiv.org/abs/2407.01502): PDF checked. Adopted cost-controlled comparison and accuracy against cost with a Pareto frontier.
- [Mark Chen et al., arXiv 2107.03374](https://arxiv.org/abs/2107.03374) and [Shunyu Yao et al., tau-bench, arXiv 2406.12045](https://arxiv.org/abs/2406.12045): PDFs checked. Adopted the definitions and unbiased estimators of pass@k and pass^k.
- [Wei-Lin Chiang et al., Chatbot Arena, arXiv 2403.04132](https://arxiv.org/abs/2403.04132): PDF checked. Adopted intervals on scores and ranks shown as approximate; the paper uses bootstrap and sandwich intervals, and the rank display here is independently written.
- John M. Hoenig and Dennis M. Heisey, "The Abuse of Power", The American Statistician 55(1), 2001: checked. Adopted that observed power restates the p-value; the sensitivity statement replaces it.
- Alvan R. Feinstein and Domenic V. Cicchetti, "High Agreement but Low Kappa", J Clin Epidemiol 43(6), 1990: abstract checked. Adopted that kappa falls under prevalence imbalance; reporting raw agreement and prevalence beside it is this pack's wording of the remedy.
- [Sida I. Wang, arXiv 2512.21326](https://arxiv.org/abs/2512.21326), Holm 1979, Benjamini and Hochberg 1995, and Little 1961: used as `evaluation-analysis` and `load-testing` record them.
- Gil Tene on coordinated omission and the [wrk2 README](https://github.com/giltene/wrk2): checked through a summary of the README. Adopted measuring from the intended send time and rejecting steps where the generator fell behind.

## Agent skills read for ideas

No text was copied from these; ideas are credited here.

- Braintrust eval skills (Apache-2.0): analyze-experiment estimators, report-results presentation checklist, and the eval objective card. Adopted count reconciliation before averages, the worst run shown, a claim-language table, bundle-change wording, search disclosure, and the quoted-alone test. Not adopted: a point estimate, interval, n, and K in every headline; status tags; error bars on every figure; and its reading of overlap as "cannot distinguish".
- [K-Dense `statistical-analysis`](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/statistical-analysis) (MIT): adopted the sensitivity statement in place of observed power and design-first test choice. Not adopted: APA templates, effect-size benchmarks, and normality screens.
- 10x-bench-kit `bench-analysis` (MIT): adopted cost per acceptable result, undefined at zero passes, and class claims resting on tasks. Not adopted: its reading of overlap as unresolved.
- OpenAI `statistical-and-uncertainty-visualization`: the idea of naming the statistical question in a chart title. Not adopted: the finding goes in the sentence above the chart, and the image carries no title. No license stated.
- Repo skills `load-testing`, `evaluation-analysis`, `evaluation-design`, `evaluation-audit`, `clear-writing`, and `insight-dashboard` remain the homes of their rules; this skill points to them.

The trap ledger, the strength words, and the thresholds marked "convention" came from reviewing agent-written reports in private trials, where reports stated tail percentiles without the requests behind them and called derived capacity figures measured. Those reports and their data are not included, and every example here is synthetic. The text is independently authored. The sources do not establish that these instructions improve agent behavior.
