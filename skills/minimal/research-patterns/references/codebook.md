# Codebook

One JSON row per paper. Leave a field `null` when not read; never guess. Add `loc` (page, section, or table) for every non-null decision field.

| Field | Values or form |
| --- | --- |
| `id`, `title`, `venue`, `year`, `track` | Official metadata; `track` in `main`, `findings`, `short`, `D&B`, `workshop` |
| `depth` | `abstract`, `partial`, `full` |
| `dimensions` | List of neighbor sets the paper belongs to |
| `claim` | Headline finding in one line, quoted where possible |
| `gap` | What the introduction says prior work misses, in one line |
| `contribution_type` | `benchmark`, `method`, `analysis`, `resource`, `metric` |
| `unit` | What one scored item is (`task`, `episode`, `turn`, `pair`) and how many |
| `data_source` | `human-written`, `expert-written`, `crowd`, `logs`, `transformed-existing`, `LLM-generated`, `mixed` |
| `generation_controls` | If generated: who wrote seeds, filters, human verification, and verification rate |
| `answer_verification` | How gold labels or end states were checked; independent annotators; agreement statistic |
| `difficulty_control` | `adversarial-filtering`, `model-in-the-loop`, `none`; against which models |
| `metric` | `exact-match`, `end-state`, `pass@k`, `pass^k`, `accuracy`, `F1`, `win-rate`, `pairwise-accuracy`, `custom` |
| `judge` | `none`, `rule/program`, `LLM-judge` (model), `human`; judge-vs-human validation and statistic |
| `pairwise` | Whether pairwise preference or pairwise accuracy is used and why |
| `baselines_controls` | Trivial baselines, oracle, ablations, contrast or counterfactual pairs |
| `repetitions_stats` | Runs per item, variance, intervals, clustering, significance tests |
| `headline_numbers` | Best model score and what it is compared against |
| `locale_argument` | For localized data: why the locale changes the result |
| `release` | Data, code, license |
| `avoided` | Methods the paper explicitly argues against, quoted |
| `notes` | Anything decision-relevant not covered above |
