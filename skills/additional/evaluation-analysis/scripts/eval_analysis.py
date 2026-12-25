"""Estimates for eval_compare.py: per-model rates, paired differences, pass@k/pass^k, noise, and categories.

Every estimate starts from item scores (the mean of an item's K samples), never
from pooled sample rows, and every standard error is clustered by the item group
column when one is given. Intervals use t with C-1 degrees of freedom, where C is
the number of clusters, except independent K=1 binary model rates which use the
Wilson score interval. Degenerate clustered SE (<= 1e-12) never produces p = 0
or zero-width [d, d] intervals; instead it marks degenerate_se = True, sets CI
and t-test p_value to None (or p_value = 1.0 when estimate == 0), and exposes an
exact two-sided cluster sign-flip p-value separately.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import eval_stats as stats
from eval_table import GrainReport, InputError, ItemScore, ItemTable, OutcomeCounts

_SE_TOL: float = 1e-12


@dataclass
class Interval:
    estimate: float
    se: float
    df: int  # clusters - 1 (0 for Wilson or <2 clusters)
    low: float | None
    high: float | None
    p_value: float | None  # two-sided against zero, t(df); None for single-arm rates or degenerate nonzero SE
    degenerate_se: bool = False
    sign_test_p: float | None = None  # exact two-sided cluster sign-flip p when degenerate_se and estimate != 0
    method: str = "t"  # "t", "wilson", or "none"


@dataclass
class PassKSummary:
    """Item-averaged pass@k and pass^k over items with n >= k samples."""

    k: int
    threshold: float | None
    items_eligible: int
    items_insufficient_n: int  # items with n < k; never coerced to 0 or silently dropped
    pass_at_k: Interval | None
    pass_hat_k: Interval | None


@dataclass
class MetricSummary:
    """Per-model cost or latency summary over valid graded rows with values."""

    rows: int
    mean: float
    p50: float
    p95: float
    total: float


@dataclass
class PairedMetricSummary:
    """Paired cost or latency summary over valid graded rows of shared items."""

    baseline_rows: int
    candidate_rows: int
    baseline_mean: float
    baseline_p50: float
    baseline_p95: float
    candidate_mean: float
    candidate_p50: float
    candidate_p95: float
    mean_diff: float
    items_paired: int
    paired_item_mean_diff: float | None


@dataclass
class ModelRate:
    model: str
    items: int
    clusters: int
    graded_rows: int
    excluded_items: int
    excluded_rows: int
    manski_low: float | None
    manski_high: float | None
    rate: Interval
    se_items_independent: float
    se_rows_pooled: float
    pass_k: PassKSummary | None = None
    cost: MetricSummary | None = None
    latency: MetricSummary | None = None


@dataclass
class NoiseSplit:
    """Law of total variance for the per-item difference (Wang 2025) on the K >= 2 subset."""

    items_used: int
    shared_items: int
    total_variance: float
    prediction_variance: float  # mean over items_used of var_A/k_A + var_B/k_B
    data_variance: float  # total minus prediction; can come out <= 0 from sampling noise
    prediction_share: float


@dataclass
class CategoryRow:
    category: str
    items: int
    clusters: int
    difference: float
    se_items_independent: float
    se_clustered: float
    low: float | None
    high: float | None
    p_items_independent: float | None
    p_clustered: float | None
    degenerate_se: bool
    sign_test_p: float | None
    p_holm: float | None
    p_bh: float | None
    in_family: bool
    note: str


@dataclass
class PairComparison:
    baseline: str
    candidate: str
    items: int
    excluded_listwise_items: int
    only_baseline: int
    only_candidate: int
    baseline_rate_shared: float
    candidate_rate_shared: float
    manski_low: float | None
    manski_high: float | None
    changes: dict[str, int]
    clusters: int
    difference: Interval
    p_holm_across_pairs: float | None
    bootstrap_low: float | None
    bootstrap_high: float | None
    se_paired_items_independent: float
    se_unpaired_unclustered: float
    correlation: float
    noise: NoiseSplit | None
    pass_k: PassKSummary | None
    cost: PairedMetricSummary | None
    latency: PairedMetricSummary | None
    family: list[str]
    categories: list[CategoryRow]


def interval(values: list[float], clusters: list[str], level: float, *, compute_p: bool = True) -> Interval:
    """Clustered mean with a t(C-1) interval; handles degenerate SE without p=0 or [d, d]."""
    estimate: float = stats.mean(values)
    cluster_count: int = len(set(clusters))
    if cluster_count < 2:
        return Interval(
            estimate=estimate,
            se=math.nan,
            df=0,
            low=None,
            high=None,
            p_value=None,
            degenerate_se=False,
            sign_test_p=None,
            method="none",
        )
    se: float = stats.clustered_standard_error(values, clusters)
    df: int = cluster_count - 1
    if math.isnan(se) or se <= _SE_TOL:
        p_val: float | None = None
        sign_p: float | None = None
        if compute_p:
            if abs(estimate) <= _SE_TOL:
                p_val = 1.0
            else:
                p_val = None
                sign_p = stats.sign_flip_p(cluster_count)
        return Interval(
            estimate=estimate,
            se=0.0 if not math.isnan(se) else math.nan,
            df=df,
            low=None,
            high=None,
            p_value=p_val,
            degenerate_se=True,
            sign_test_p=sign_p,
            method="t",
        )
    critical: float = stats.t_quantile(0.5 + level / 2.0, df)
    p_value: float | None = stats.t_two_sided_p(estimate / se, df) if compute_p else None
    return Interval(
        estimate=estimate,
        se=se,
        df=df,
        low=estimate - critical * se,
        high=estimate + critical * se,
        p_value=p_value,
        degenerate_se=False,
        sign_test_p=None,
        method="t",
    )


def _metric_summary(values: list[float]) -> MetricSummary | None:
    if not values:
        return None
    return MetricSummary(
        rows=len(values),
        mean=stats.mean(values),
        p50=stats.percentile(values, 0.50),
        p95=stats.percentile(values, 0.95),
        total=math.fsum(values),
    )


def _paired_metric_summary(
    table: ItemTable,
    baseline: str,
    candidate: str,
    shared: list[str],
    item_map: dict[str, dict[str, list[float]]],
) -> PairedMetricSummary | None:
    base_by_item: dict[str, list[float]] = item_map.get(baseline, {})
    cand_by_item: dict[str, list[float]] = item_map.get(candidate, {})
    base_rows: list[float] = [v for item in shared for v in base_by_item.get(item, ())]
    cand_rows: list[float] = [v for item in shared for v in cand_by_item.get(item, ())]
    if not base_rows or not cand_rows:
        return None
    base_mean: float = stats.mean(base_rows)
    cand_mean: float = stats.mean(cand_rows)
    item_diffs: list[float] = [
        stats.mean(cand_by_item[item]) - stats.mean(base_by_item[item])
        for item in shared
        if base_by_item.get(item) and cand_by_item.get(item)
    ]
    return PairedMetricSummary(
        baseline_rows=len(base_rows),
        candidate_rows=len(cand_rows),
        baseline_mean=base_mean,
        baseline_p50=stats.percentile(base_rows, 0.50),
        baseline_p95=stats.percentile(base_rows, 0.95),
        candidate_mean=cand_mean,
        candidate_p50=stats.percentile(cand_rows, 0.50),
        candidate_p95=stats.percentile(cand_rows, 0.95),
        mean_diff=cand_mean - base_mean,
        items_paired=len(item_diffs),
        paired_item_mean_diff=stats.mean(item_diffs) if item_diffs else None,
    )


def _item_manski_bounds(table: ItemTable, model: str, item: str) -> tuple[float, float]:
    """Sharp [low, high] bounds for a model's mean score on one [0, 1]-bounded item."""
    unresolved: int = table.item_unresolved_counts.get(model, {}).get(item, 0)
    item_score: ItemScore | None = table.scores.get(model, {}).get(item)
    if item_score is None:
        return 0.0, 1.0
    if unresolved == 0:
        return item_score.mean, item_score.mean
    total_samples: int = item_score.samples + unresolved
    s_ok: float = math.fsum(item_score.raw_scores)
    return s_ok / total_samples, (s_ok + unresolved) / total_samples


def _validate_pass_k(table: ItemTable, pass_k: int | None, pass_threshold: float | None) -> None:
    if pass_k is None:
        if pass_threshold is not None:
            raise InputError("--pass-threshold requires --pass-k")
        return
    if pass_k < 1:
        raise InputError(f"--pass-k must be at least 1, got {pass_k}")
    if pass_threshold is not None and (math.isnan(pass_threshold) or math.isinf(pass_threshold)):
        raise InputError("--pass-threshold must be finite")
    if not table.binary and pass_threshold is None:
        raise InputError("scores are not binary (0/1); pass --pass-threshold to define success for pass@k and pass^k")


def _count_successes(scores: tuple[float, ...], threshold: float | None) -> int:
    if threshold is not None:
        return sum(1 for s in scores if s >= threshold)
    return sum(1 for s in scores if s == 1.0)


def _model_pass_k(
    table: ItemTable,
    model: str,
    *,
    pass_k: int,
    pass_threshold: float | None,
    level: float,
) -> PassKSummary:
    at_vals: list[float] = []
    hat_vals: list[float] = []
    clusters: list[str] = []
    insufficient: int = 0
    for item in sorted(table.scores[model]):
        item_score: ItemScore = table.scores[model][item]
        c: int = _count_successes(item_score.raw_scores, pass_threshold)
        p_at: float | None = stats.pass_at_k(item_score.samples, c, pass_k)
        p_hat: float | None = stats.pass_hat_k(item_score.samples, c, pass_k)
        if p_at is None or p_hat is None:
            insufficient += 1
            continue
        at_vals.append(p_at)
        hat_vals.append(p_hat)
        clusters.append(table.cluster_of[item])
    return PassKSummary(
        k=pass_k,
        threshold=pass_threshold,
        items_eligible=len(at_vals),
        items_insufficient_n=insufficient,
        pass_at_k=interval(at_vals, clusters, level, compute_p=False) if at_vals else None,
        pass_hat_k=interval(hat_vals, clusters, level, compute_p=False) if hat_vals else None,
    )


def _pair_pass_k(
    table: ItemTable,
    baseline: str,
    candidate: str,
    shared: list[str],
    *,
    pass_k: int,
    pass_threshold: float | None,
    level: float,
) -> PassKSummary:
    at_diffs: list[float] = []
    hat_diffs: list[float] = []
    clusters: list[str] = []
    insufficient: int = 0
    for item in shared:
        a: ItemScore = table.scores[baseline][item]
        b: ItemScore = table.scores[candidate][item]
        ca: int = _count_successes(a.raw_scores, pass_threshold)
        cb: int = _count_successes(b.raw_scores, pass_threshold)
        a_at: float | None = stats.pass_at_k(a.samples, ca, pass_k)
        b_at: float | None = stats.pass_at_k(b.samples, cb, pass_k)
        a_hat: float | None = stats.pass_hat_k(a.samples, ca, pass_k)
        b_hat: float | None = stats.pass_hat_k(b.samples, cb, pass_k)
        if a_at is None or b_at is None or a_hat is None or b_hat is None:
            insufficient += 1
            continue
        at_diffs.append(b_at - a_at)
        hat_diffs.append(b_hat - a_hat)
        clusters.append(table.cluster_of[item])
    return PassKSummary(
        k=pass_k,
        threshold=pass_threshold,
        items_eligible=len(at_diffs),
        items_insufficient_n=insufficient,
        pass_at_k=interval(at_diffs, clusters, level, compute_p=True) if at_diffs else None,
        pass_hat_k=interval(hat_diffs, clusters, level, compute_p=True) if hat_diffs else None,
    )


def model_rates(
    table: ItemTable,
    level: float,
    *,
    pass_k: int | None = None,
    pass_threshold: float | None = None,
) -> list[ModelRate]:
    """Each model's mean item score with Wilson (binary K=1 independent) or clustered t(C-1) CI."""
    _validate_pass_k(table, pass_k, pass_threshold)
    rates: list[ModelRate] = []
    bounded: bool = table.unit_scale == 100.0
    for model in sorted(table.scores):
        items: list[str] = sorted(table.scores[model])
        values: list[float] = [table.scores[model][item].mean for item in items]
        clusters: list[str] = [table.cluster_of[item] for item in items]
        rows: list[float] = table.graded_rows[model]
        max_k: int = max((table.scores[model][item].samples for item in items), default=0)

        if table.binary and table.clusters_are_items and max_k == 1 and values:
            k_ones: int = sum(1 for v in values if v == 1.0)
            n_items: int = len(values)
            w_low, w_high = stats.wilson_interval(k_ones, n_items, level)
            se_indep: float = stats.standard_error(values) if n_items > 1 else math.nan
            rate_interval: Interval = Interval(
                estimate=k_ones / n_items,
                se=se_indep,
                df=0,
                low=w_low,
                high=w_high,
                p_value=None,
                degenerate_se=bool(n_items > 1 and (math.isnan(se_indep) or se_indep <= _SE_TOL)),
                sign_test_p=None,
                method="wilson",
            )
        else:
            rate_interval = interval(values, clusters, level, compute_p=False)

        excluded_rows: int = sum(table.item_unresolved_counts.get(model, {}).values())
        model_excluded_set: set[str] = table.excluded_items.get(model, set())
        missing_items: set[str] = set(table.all_items) - set(items)
        excluded_item_count: int = len(model_excluded_set | missing_items)

        manski_low: float | None = None
        manski_high: float | None = None
        if bounded and table.all_items:
            bounds: list[tuple[float, float]] = [_item_manski_bounds(table, model, item) for item in table.all_items]
            manski_low = math.fsum(lo for lo, _ in bounds) / len(bounds)
            manski_high = math.fsum(hi for _, hi in bounds) / len(bounds)

        pass_k_summary: PassKSummary | None = (
            _model_pass_k(table, model, pass_k=pass_k, pass_threshold=pass_threshold, level=level)
            if pass_k is not None
            else None
        )
        rates.append(
            ModelRate(
                model=model,
                items=len(items),
                clusters=len(set(clusters)),
                graded_rows=len(rows),
                excluded_items=excluded_item_count,
                excluded_rows=excluded_rows,
                manski_low=manski_low,
                manski_high=manski_high,
                rate=rate_interval,
                se_items_independent=stats.standard_error(values) if len(values) > 1 else math.nan,
                se_rows_pooled=stats.standard_error(rows) if len(rows) > 1 else math.nan,
                pass_k=pass_k_summary,
                cost=_metric_summary(table.cost_rows.get(model, [])),
                latency=_metric_summary(table.latency_rows.get(model, [])),
            )
        )
    return rates


def compare_pair(
    table: ItemTable,
    baseline: str,
    candidate: str,
    *,
    level: float,
    family: list[str] | None,
    bootstrap: int,
    seed: int,
    pass_k: int | None = None,
    pass_threshold: float | None = None,
) -> PairComparison:
    """Candidate minus baseline on listwise-clean shared items, paired and clustered."""
    _validate_pass_k(table, pass_k, pass_threshold)
    for model in (baseline, candidate):
        if model not in table.scores:
            raise InputError(f"model {model!r} has no graded rows; models with graded rows: {', '.join(sorted(table.scores))}")

    a_scores: dict[str, ItemScore] = table.scores[baseline]
    b_scores: dict[str, ItemScore] = table.scores[candidate]
    a_excl: set[str] = table.excluded_items.get(baseline, set())
    b_excl: set[str] = table.excluded_items.get(candidate, set())
    union_items: list[str] = sorted(set(a_scores) | set(b_scores) | a_excl | b_excl)
    pair_excluded: set[str] = (a_excl | b_excl) & set(union_items)

    clean_a: set[str] = set(a_scores) - pair_excluded
    clean_b: set[str] = set(b_scores) - pair_excluded
    shared: list[str] = sorted(clean_a & clean_b)
    if len(shared) < 2:
        raise InputError(
            f"{candidate} and {baseline} share {len(shared)} cleanly graded item(s) after listwise exclusion "
            f"({len(pair_excluded)} item(s) excluded for instrument error/missing score); a paired comparison needs at least 2"
        )

    a_values: list[float] = [a_scores[item].mean for item in shared]
    b_values: list[float] = [b_scores[item].mean for item in shared]
    differences: list[float] = [b - a for a, b in zip(a_values, b_values, strict=True)]
    clusters: list[str] = [table.cluster_of[item] for item in shared]
    difference: Interval = interval(differences, clusters, level, compute_p=True)

    boot_low: float | None = None
    boot_high: float | None = None
    if bootstrap > 0 and len(set(clusters)) >= 2 and not difference.degenerate_se:
        boot_low, boot_high = stats.cluster_bootstrap_interval(differences, clusters, level=level, replicates=bootstrap, seed=seed)

    manski_low: float | None = None
    manski_high: float | None = None
    if table.unit_scale == 100.0 and union_items:
        min_diffs: list[float] = []
        max_diffs: list[float] = []
        for item in union_items:
            a_lo, a_hi = _item_manski_bounds(table, baseline, item)
            b_lo, b_hi = _item_manski_bounds(table, candidate, item)
            min_diffs.append(b_lo - a_hi)
            max_diffs.append(b_hi - a_lo)
        manski_low = math.fsum(min_diffs) / len(union_items)
        manski_high = math.fsum(max_diffs) / len(union_items)

    n: int = len(shared)
    pair_pass_k: PassKSummary | None = (
        _pair_pass_k(table, baseline, candidate, shared, pass_k=pass_k, pass_threshold=pass_threshold, level=level)
        if pass_k is not None
        else None
    )
    return PairComparison(
        baseline=baseline,
        candidate=candidate,
        items=n,
        excluded_listwise_items=len(pair_excluded),
        only_baseline=len(clean_a - clean_b),
        only_candidate=len(clean_b - clean_a),
        baseline_rate_shared=stats.mean(a_values),
        candidate_rate_shared=stats.mean(b_values),
        manski_low=manski_low,
        manski_high=manski_high,
        changes={
            "higher": sum(delta > 0 for delta in differences),
            "lower": sum(delta < 0 for delta in differences),
            "equal": differences.count(0.0),
        },
        clusters=len(set(clusters)),
        difference=difference,
        p_holm_across_pairs=None,
        bootstrap_low=boot_low,
        bootstrap_high=boot_high,
        se_paired_items_independent=stats.standard_error(differences),
        se_unpaired_unclustered=math.sqrt(stats.sample_variance(a_values) / n + stats.sample_variance(b_values) / n),
        correlation=stats.pearson(a_values, b_values),
        noise=_noise_split(table, baseline, candidate, shared, differences),
        pass_k=pair_pass_k,
        cost=_paired_metric_summary(table, baseline, candidate, shared, table.item_costs),
        latency=_paired_metric_summary(table, baseline, candidate, shared, table.item_latencies),
        family=_family(table, family),
        categories=_categories(table, shared, differences, family, level),
    )


def adjust_pairs_holm(pairs: list[PairComparison]) -> None:
    """When comparing multiple pairs (>1), apply Holm across pair p-values retaining full pair count."""
    if len(pairs) <= 1:
        for pair in pairs:
            pair.p_holm_across_pairs = None
        return
    adjusted: list[float | None] = stats.holm_adjust([pair.difference.p_value for pair in pairs])
    for pair, p_holm in zip(pairs, adjusted, strict=True):
        pair.p_holm_across_pairs = p_holm


def collect_warnings(
    grain: GrainReport,
    outcomes: list[OutcomeCounts],
    rates: list[ModelRate],
    pairs: list[PairComparison],
    *,
    allow_conflicting_duplicates: bool = False,
) -> list[str]:
    """Collect methodological and data-hygiene warnings for stdout and JSON output."""
    warnings: list[str] = []
    if grain.extra_pairs:
        warnings.append(
            f"{len(grain.extra_pairs)} (model, item) pair(s) have more than the expected {grain.expected_samples} samples"
        )
    if allow_conflicting_duplicates and grain.duplicate_keys:
        conflicting: int = sum(1 for d in grain.duplicate_keys if d.conflicting)
        if conflicting > 0:
            warnings.append(
                f"kept first row for {conflicting} duplicate key(s) with conflicting score/status (--allow-conflicting-duplicates)"
            )
    for outcome in outcomes:
        if outcome.exclusion_rate > 0.02:
            warnings.append(
                f"model {outcome.model} exclusion rate is {outcome.exclusion_rate:.1%} (> 2%: "
                f"{outcome.excluded_status} excluded status, {outcome.missing_score} missing score of {outcome.rows} rows); "
                "check Manski sensitivity bounds"
            )
    if len(outcomes) >= 2:
        excl_rates: list[float] = [outcome.exclusion_rate for outcome in outcomes]
        if max(excl_rates) - min(excl_rates) > 1e-12:
            summary: str = ", ".join(f"{o.model} {o.exclusion_rate:.1%}" for o in outcomes)
            warnings.append(
                f"exclusion rates differ across models ({summary}); differential attrition can bias rates (MNAR risk)"
            )
    for rate in rates:
        if rate.pass_k is not None and rate.pass_k.items_insufficient_n > 0:
            warnings.append(
                f"model {rate.model}: {rate.pass_k.items_insufficient_n} item(s) have fewer than k={rate.pass_k.k} "
                "graded samples and are excluded from pass@k/pass^k (not scored as 0)"
            )
        if not pairs and rate.clusters < 6:
            warnings.append(
                f"model {rate.model} has {rate.clusters} cluster(s) (< 6); clustered intervals are approximate"
            )
    for pair in pairs:
        if pair.clusters < 6:
            min_p: float = stats.sign_flip_p(max(1, pair.clusters))
            warnings.append(
                f"pair {pair.candidate} - {pair.baseline} has only {pair.clusters} cluster(s) (< 6); "
                f"exact two-sided cluster sign-flip p cannot reach 0.05 (min p = {min_p:.4f}) and t({max(0, pair.clusters - 1)}) intervals are approximate"
            )
        if pair.difference.degenerate_se:
            if pair.difference.sign_test_p is not None:
                warnings.append(
                    f"pair {pair.candidate} - {pair.baseline} has degenerate clustered SE (<= 1e-12) with nonzero mean; "
                    f"t-test CI and p_value are null (exact cluster sign-flip p = {pair.difference.sign_test_p:.4f})"
                )
            else:
                warnings.append(
                    f"pair {pair.candidate} - {pair.baseline} has degenerate clustered SE (<= 1e-12) with zero mean; "
                    "t-test CI is null and p_value = 1.0"
                )
        if pair.noise is not None and pair.noise.items_used < pair.noise.shared_items:
            warnings.append(
                f"pair {pair.candidate} - {pair.baseline} noise split used {pair.noise.items_used} of {pair.noise.shared_items} "
                "shared items (only items with >= 2 samples in both models); both total and prediction variance were computed on that subset"
            )
        if pair.pass_k is not None and pair.pass_k.items_insufficient_n > 0:
            warnings.append(
                f"pair {pair.candidate} - {pair.baseline}: {pair.pass_k.items_insufficient_n} shared item(s) have fewer than "
                f"k={pair.pass_k.k} graded samples in at least one model and are excluded from paired pass@k/pass^k (not scored as 0)"
            )
    return warnings


def _noise_split(table: ItemTable, baseline: str, candidate: str, shared: list[str], differences: list[float]) -> NoiseSplit | None:
    """Split per-item difference variance into prediction and data noise on the exact same K >= 2 subset."""
    within: list[float] = []
    used_diffs: list[float] = []
    for item, diff in zip(shared, differences, strict=True):
        a: ItemScore = table.scores[baseline][item]
        b: ItemScore = table.scores[candidate][item]
        if a.samples >= 2 and b.samples >= 2:
            within.append(a.variance / a.samples + b.variance / b.samples)
            used_diffs.append(diff)
    if len(used_diffs) < 2:
        return None
    total: float = stats.sample_variance(used_diffs)
    prediction: float = stats.mean(within)
    return NoiseSplit(
        items_used=len(used_diffs),
        shared_items=len(shared),
        total_variance=total,
        prediction_variance=prediction,
        data_variance=total - prediction,
        prediction_share=prediction / total if total > 0 else math.nan,
    )


def _family(table: ItemTable, declared: list[str] | None) -> list[str]:
    observed: list[str] = sorted(set(table.category_of.values()) - {""})
    return list(declared) if declared is not None else observed


def check_family(table: ItemTable, declared: list[str] | None) -> None:
    """A declared category with no graded item is an input error, not a silent gap."""
    if declared is None:
        return
    observed: set[str] = set(table.category_of.values())
    empty: list[str] = [category for category in declared if category not in observed]
    if empty:
        raise InputError(f"declared category {', '.join(empty)} has no rows; categories in the input: {', '.join(sorted(observed))}")


def _categories(
    table: ItemTable,
    shared: list[str],
    differences: list[float],
    declared: list[str] | None,
    level: float,
) -> list[CategoryRow]:
    """Per-category paired differences; Holm and BH run over the declared family retaining full size m."""
    family: list[str] = _family(table, declared)
    if not family:
        return []
    names: list[str] = family + sorted(set(table.category_of[item] for item in shared) - set(family) - {""})
    rows: list[CategoryRow] = [_category_row(table, shared, differences, name, level, name in family) for name in names]
    in_family: list[CategoryRow] = [row for row in rows if row.in_family]
    # Retain full planned family size m without coercing None/NaN tests to p = 1.0.
    family_p: list[float | None] = [row.p_clustered for row in in_family]
    for row, holm, bh in zip(in_family, stats.holm_adjust(family_p), stats.benjamini_hochberg_adjust(family_p), strict=True):
        row.p_holm = holm
        row.p_bh = bh
    return rows


def _category_row(
    table: ItemTable,
    shared: list[str],
    differences: list[float],
    category: str,
    level: float,
    in_family: bool,
) -> CategoryRow:
    picked: list[int] = [index for index, item in enumerate(shared) if table.category_of[item] == category]
    values: list[float] = [differences[index] for index in picked]
    clusters: list[str] = [table.cluster_of[shared[index]] for index in picked]
    notes: list[str] = []
    if not in_family:
        notes.append("exploratory, outside the declared family")
    cluster_count: int = len(set(clusters))
    if cluster_count < 2:
        notes.append("no paired items" if not values else "fewer than 2 clusters, not estimable")
        return CategoryRow(
            category=category,
            items=len(values),
            clusters=cluster_count,
            difference=stats.mean(values) if values else math.nan,
            se_items_independent=math.nan,
            se_clustered=math.nan,
            low=None,
            high=None,
            p_items_independent=None,
            p_clustered=None,
            degenerate_se=False,
            sign_test_p=None,
            p_holm=None,
            p_bh=None,
            in_family=in_family,
            note="; ".join(notes),
        )
    clustered: Interval = interval(values, clusters, level, compute_p=True)
    se_items: float = stats.standard_error(values)
    p_items: float | None
    if math.isnan(se_items) or se_items <= _SE_TOL:
        p_items = 1.0 if abs(clustered.estimate) <= _SE_TOL else None
    else:
        p_items = stats.normal_two_sided_p(clustered.estimate / se_items)
    if clustered.degenerate_se:
        if clustered.sign_test_p is not None:
            notes.append(f"degenerate SE (sign_test_p={clustered.sign_test_p:.4f})")
        else:
            notes.append("degenerate SE (zero diff)")
    if cluster_count < 6:
        notes.append(f"C={cluster_count} < 6")
    return CategoryRow(
        category=category,
        items=len(values),
        clusters=cluster_count,
        difference=clustered.estimate,
        se_items_independent=se_items,
        se_clustered=clustered.se,
        low=clustered.low,
        high=clustered.high,
        p_items_independent=p_items,
        p_clustered=clustered.p_value,
        degenerate_se=clustered.degenerate_se,
        sign_test_p=clustered.sign_test_p,
        p_holm=None,
        p_bh=None,
        in_family=in_family,
        note="; ".join(notes),
    )
