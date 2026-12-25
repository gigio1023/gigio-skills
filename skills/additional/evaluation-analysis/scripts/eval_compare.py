#!/usr/bin/env python3
"""Analyze a per-sample LLM eval result table: grain, outcomes, rates, pass@k/pass^k, and paired comparisons.

Usage:
    python3 scripts/eval_compare.py results.jsonl --item prompt_id --sample sample_idx \
        --score correct --cluster source_id --category category \
        --status judge_status --ok-status ok \
        --system-fail-status timeout,no_answer --system-fail-score 0 \
        --exclude-status grader_error,infra_error \
        [--pair model_a model_b] [--pass-k 3] [--cost cost_usd] [--latency latency_ms] \
        [--json out.json]

Input is JSONL, CSV, or TSV with one row per (model, item, sample). The report
prints, in order:

1. Grain: rows, distinct keys, duplicate keys (exact or conflicting), the
   expected models x items x K row count, missing (model, item) pairs, pairs
   with fewer than K or more than K samples, and items whose cluster or
   category disagrees.
2. Outcome classes per model: status values, ok rows, system-fail rows (kept in
   denominator at --system-fail-score), instrument exclusions (--exclude-status)
   and missing scores (excluded from denominator), exclusion rate, and for
   binary scores the counts of 1 and 0.
3. Per-model rate: mean of item means, with Wilson score CI for independent
   K=1 binary rates or clustered t(C-1) CI otherwise (no p-value against zero),
   Manski sensitivity bounds when exclusions or missing items exist, optional
   pass@k / pass^k, and optional cost / latency summaries.
4. For each pair, candidate minus baseline on listwise-clean shared items:
   counts of higher, lower, and unchanged item means, paired clustered
   difference with t(C-1) CI and p-value (never p=0 or [d, d] on degenerate SE,
   exposing exact cluster sign-flip p separately), across-pair Holm p-value when
   comparing >1 pair, Manski sensitivity bounds on the paired difference, seeded
   cluster bootstrap CI, unclustered and unpaired-unclustered SEs for contrast,
   correlation of item means, prediction/data noise split on the exact K>=2
   subset, optional paired pass@k / pass^k and cost / latency summaries, and a
   per-category table with Holm and Benjamini-Hochberg retaining full family
   size m without coercing unestimable tests to 1.0.
5. Warnings: exclusion attrition (>2% or differential across models), small
   cluster count (C < 6), degenerate SE, partial noise-split subset, pass@k
   insufficient-n items, extra sample pairs, or allowed conflicting duplicates.

Scores in [0, 1] are shown in percentage points; other scores in their own unit.
Without --cluster each item is its own cluster. Without --pair, two models are
compared in sorted order and three or more in every sorted pair.

Use a fresh path for --json. Existing files and links are never overwritten.
Exit status: 0 on success; 2 on a file error or invalid input.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
import sys
from dataclasses import asdict
from pathlib import Path

# `python3 -I` leaves the script's directory off sys.path; the sibling modules live there.
sys.path.insert(0, str(Path(__file__).resolve().parent))

from eval_analysis import (
    CategoryRow,
    Interval,
    MetricSummary,
    ModelRate,
    NoiseSplit,
    PairComparison,
    PairedMetricSummary,
    PassKSummary,
    adjust_pairs_holm,
    check_family,
    collect_warnings,
    compare_pair,
    model_rates,
)
from eval_table import (
    MAX_LISTED,
    Columns,
    GrainReport,
    InputError,
    ItemTable,
    OutcomeCounts,
    Row,
    count_outcomes,
    inspect_grain,
    keep_first_of_each_key,
    parse_rows,
    read_records,
    reduce_to_items,
    validate_status_config,
)

EXIT_INPUT_ERROR: int = 2


def main(argv: list[str] | None = None) -> int:
    args: argparse.Namespace = _parse_args(argv)
    columns: Columns = Columns(
        model=args.model,
        item=args.item,
        score=args.score,
        sample=args.sample,
        cluster=args.cluster,
        category=args.category,
        status=args.status,
        ok_statuses=_split_csv(args.ok_status) if args.status is not None else (),
        system_fail_statuses=_split_csv(args.system_fail_status),
        system_fail_score=args.system_fail_score,
        exclude_statuses=_split_csv(args.exclude_status),
        cost=args.cost,
        latency=args.latency,
    )
    family: list[str] | None = list(_split_csv(args.family)) if args.family is not None else None
    try:
        validate_status_config(columns)
        rows: list[Row] = parse_rows(read_records(args.input, args.format), columns)
        print(_header(args, columns, len(rows)))
        grain: GrainReport = inspect_grain(rows, args.samples)
        print(_render_grain(grain, args.on_duplicate, args.allow_conflicting_duplicates))
        _raise_on_grain_errors(grain, args.on_duplicate, args.allow_conflicting_duplicates)
        if grain.duplicate_keys:
            rows = keep_first_of_each_key(rows)
        outcomes: list[OutcomeCounts] = count_outcomes(rows, columns)
        print(_render_outcomes(outcomes, columns))
        table: ItemTable = reduce_to_items(rows, columns)
        check_family(table, family)
        rates: list[ModelRate] = model_rates(
            table,
            args.level,
            pass_k=args.pass_k,
            pass_threshold=args.pass_threshold,
        )
        print(_render_rates(rates, table, args.level, columns))
        pair_specs: list[tuple[str, str]] = _pairs(args.pair, sorted(table.scores))
        pairs: list[PairComparison] = [
            compare_pair(
                table,
                a,
                b,
                level=args.level,
                family=family,
                bootstrap=args.bootstrap,
                seed=args.seed,
                pass_k=args.pass_k,
                pass_threshold=args.pass_threshold,
            )
            for a, b in pair_specs
        ]
        adjust_pairs_holm(pairs)
        for pair in pairs:
            print(_render_pair(pair, table, args, columns, len(pairs)))
        warnings: list[str] = collect_warnings(
            grain,
            outcomes,
            rates,
            pairs,
            allow_conflicting_duplicates=args.allow_conflicting_duplicates,
        )
        if warnings:
            print(_render_warnings(warnings))
    except (InputError, OSError) as err:
        sys.stdout.flush()  # keep the grain report ahead of the error when both streams share a terminal
        print(f"error: {err}", file=sys.stderr)
        return EXIT_INPUT_ERROR
    if args.json is not None:
        report: dict[str, object] = {
            "input": str(args.input),
            "columns": asdict(columns),
            "unit_scale": table.unit_scale,
            "level": args.level,
            "grain": asdict(grain),
            "outcomes": [asdict(outcome) for outcome in outcomes],
            "rates": [asdict(rate) for rate in rates],
            "pairs": [asdict(pair) for pair in pairs],
            "warnings": warnings,
        }
        payload: str = json.dumps(_finite(report), indent=2) + "\n"
        try:
            with args.json.open("x", encoding="utf-8") as output:
                output.write(payload)
        except FileExistsError:
            print(f"error: {args.json} already exists. Choose a new --json path.", file=sys.stderr)
            return EXIT_INPUT_ERROR
        except OSError as err:
            print(f"error: cannot write JSON report: {err}", file=sys.stderr)
            return EXIT_INPUT_ERROR
    return 0


def _split_csv(value: str | None) -> tuple[str, ...]:
    if value is None:
        return ()
    seen: list[str] = []
    for raw in value.split(","):
        token: str = raw.strip()
        if token and token not in seen:
            seen.append(token)
    return tuple(seen)


def _parse_args(argv: list[str] | None) -> argparse.Namespace:
    parser: argparse.ArgumentParser = argparse.ArgumentParser(
        description="Grain check and clustered, paired comparison of a per-sample eval result table."
    )
    parser.add_argument("input", type=Path, help="JSONL, CSV, or TSV with one row per (model, item, sample)")
    parser.add_argument("--format", choices=("jsonl", "csv", "tsv"), help="override the format inferred from the suffix")
    parser.add_argument("--model", default="model", help="model column (default: model)")
    parser.add_argument("--item", default="item_id", help="item or prompt id column (default: item_id)")
    parser.add_argument("--sample", help="sample index or seed column; omit when each item has one sample per model")
    parser.add_argument("--score", default="score", help="numeric or boolean score column (default: score)")
    parser.add_argument("--cluster", help="item group column such as template, behavior, or passage")
    parser.add_argument("--category", help="category column for the per-category table")
    parser.add_argument("--status", help="grader or run status column; every value must map to ok, system-fail, or exclude")
    parser.add_argument("--ok-status", default="ok", help="comma-separated validly graded status values (default: ok)")
    parser.add_argument(
        "--system-fail-status",
        help="comma-separated system/model failure statuses kept in denominator (e.g. timeout,no_answer,budget_exhausted)",
    )
    parser.add_argument(
        "--system-fail-score",
        type=float,
        help="score assigned to --system-fail-status rows (e.g. 0.0 or 1.0; required whenever --system-fail-status is set)",
    )
    parser.add_argument(
        "--exclude-status",
        help="comma-separated instrument-error statuses excluded listwise across paired models (e.g. grader_error,infra_error)",
    )
    parser.add_argument("--samples", type=int, help="expected samples per (model, item); default: the largest observed")
    parser.add_argument("--pair", nargs=2, action="append", metavar=("BASELINE", "CANDIDATE"), help="report CANDIDATE minus BASELINE; repeatable")
    parser.add_argument("--family", help="comma-separated categories that form the multiplicity family; others are exploratory")
    parser.add_argument("--on-duplicate", choices=("error", "keep-first"), default="error", help="duplicate key handling (default: error)")
    parser.add_argument(
        "--allow-conflicting-duplicates",
        action="store_true",
        help="allow --on-duplicate keep-first when duplicate keys have conflicting score/status (otherwise exit 2)",
    )
    parser.add_argument("--pass-k", type=int, help="compute unbiased pass@k and pass^k over items with n >= k samples")
    parser.add_argument(
        "--pass-threshold",
        type=float,
        help="success threshold (score >= threshold) for --pass-k; required when scores are non-binary",
    )
    parser.add_argument("--cost", help="optional non-negative cost column for per-model and paired summaries")
    parser.add_argument("--latency", help="optional non-negative latency column for per-model and paired summaries")
    parser.add_argument("--level", type=float, default=0.95, help="interval level (default: 0.95)")
    parser.add_argument("--bootstrap", type=int, default=5000, help="cluster bootstrap replicates; 0 skips it (default: 5000)")
    parser.add_argument("--seed", type=int, default=0, help="bootstrap seed (default: 0)")
    parser.add_argument("--json", type=Path, help="write JSON to a new file (refuses existing paths)")
    args: argparse.Namespace = parser.parse_args(argv)
    if not 0.0 < args.level < 1.0:
        parser.error("--level must be between 0 and 1")
    if args.samples is not None and args.samples < 1:
        parser.error("--samples must be at least 1")
    if args.bootstrap < 0:
        parser.error("--bootstrap must be at least 0")
    if args.pass_k is not None and args.pass_k < 1:
        parser.error("--pass-k must be at least 1")
    if args.pass_threshold is not None and args.pass_k is None:
        parser.error("--pass-threshold requires --pass-k")
    if args.allow_conflicting_duplicates and args.on_duplicate != "keep-first":
        parser.error("--allow-conflicting-duplicates requires --on-duplicate keep-first")
    return args


def _raise_on_grain_errors(grain: GrainReport, on_duplicate: str, allow_conflicting: bool) -> None:
    if grain.inconsistent_items:
        raise InputError(f"{len(grain.inconsistent_items)} item(s) have more than one cluster or category; fix the join that produced them")
    if not grain.duplicate_keys:
        return
    conflicting: int = sum(1 for d in grain.duplicate_keys if d.conflicting)
    if on_duplicate == "error":
        raise InputError(
            f"the key is not unique: {len(grain.duplicate_keys)} key(s) repeat across {grain.duplicate_rows} rows, "
            f"{conflicting} with conflicting scores or status; find their origin, or pass --on-duplicate keep-first "
            "after confirming the copies are exact reruns appended twice"
        )
    if conflicting > 0 and not allow_conflicting:
        raise InputError(
            f"--on-duplicate keep-first allows exact copies only, but {conflicting} duplicate key(s) have conflicting "
            "score, status, cost, or latency; resolve which attempt is authoritative or pass --allow-conflicting-duplicates"
        )


def _pairs(requested: list[list[str]] | None, models: list[str]) -> list[tuple[str, str]]:
    if requested:
        return [(baseline, candidate) for baseline, candidate in requested]
    return list(itertools.combinations(models, 2))


def _header(args: argparse.Namespace, columns: Columns, rows: int) -> str:
    key: str = ", ".join(name for name in (columns.model, columns.item, columns.sample) if name)
    status_desc: str = columns.status or "(none)"
    if columns.status:
        parts: list[str] = [f"ok={','.join(columns.ok_statuses)}"]
        if columns.system_fail_statuses:
            parts.append(f"system_fail={','.join(columns.system_fail_statuses)} (score={columns.system_fail_score:g})")
        if columns.exclude_statuses:
            parts.append(f"exclude={','.join(columns.exclude_statuses)}")
        status_desc = f"{columns.status} ({'; '.join(parts)})"
    extras: list[str] = []
    if args.pass_k is not None:
        extras.append(f"pass@k/pass^k k={args.pass_k}" + (f" threshold>={args.pass_threshold:g}" if args.pass_threshold is not None else ""))
    if columns.cost:
        extras.append(f"cost {columns.cost}")
    if columns.latency:
        extras.append(f"latency {columns.latency}")
    lines: list[str] = [
        f"Eval comparison report: {args.input} ({rows} rows)",
        f"key ({key}); score {columns.score}; cluster {columns.cluster or '(none: each item is its own cluster)'}; "
        f"category {columns.category or '(none)'}; status {status_desc}" + (f"; {'; '.join(extras)}" if extras else ""),
    ]
    return "\n".join(lines)


def _render_grain(grain: GrainReport, on_duplicate: str, allow_conflicting: bool) -> str:
    lines: list[str] = ["", "== Grain"]
    lines.append(f"rows {grain.rows}; distinct keys {grain.distinct_keys}; duplicate-key rows {grain.duplicate_rows}")
    if grain.duplicate_keys:
        exact: int = sum(1 for d in grain.duplicate_keys if not d.conflicting)
        conflicting: int = len(grain.duplicate_keys) - exact
        lines.append(f"  repeated keys: {len(grain.duplicate_keys)} (exact copies {exact}, conflicting {conflicting})")
        by_model: dict[str, int] = {}
        for duplicate in grain.duplicate_keys:
            by_model[duplicate.model] = by_model.get(duplicate.model, 0) + len(duplicate.lines)
        lines.append("  duplicate-key rows by model: " + ", ".join(f"{m} {n}" for m, n in sorted(by_model.items())))
        for duplicate in grain.duplicate_keys[:MAX_LISTED]:
            tag: str = "conflicting" if duplicate.conflicting else "exact"
            lines.append(f"  {duplicate.model} / {duplicate.item} / {duplicate.sample or '-'}: lines {duplicate.lines} ({tag})")
        if on_duplicate == "error":
            action: str = "stop"
        elif conflicting > 0 and not allow_conflicting:
            action = "stop on conflicting duplicates (exact copies only)"
        else:
            action = f"keep the first row of each key, drop {grain.duplicate_rows - len(grain.duplicate_keys)} later copies"
        lines.append(f"  duplicate policy: {on_duplicate} ({action})")
    source: str = "declared" if grain.samples_declared else "largest observed"
    lines.append(
        f"expected rows: {len(grain.models)} models x {grain.items} items x {grain.expected_samples} samples ({source}) = "
        f"{grain.expected_rows}; distinct keys {grain.distinct_keys} ({grain.distinct_keys - grain.expected_rows:+d})"
    )
    lines.append(f"missing (model, item) pairs: {len(grain.missing_pairs)}")
    lines.extend(f"  {model} / {item}" for model, item in grain.missing_pairs[:MAX_LISTED])
    lines.append(f"(model, item) pairs with fewer than {grain.expected_samples} samples: {len(grain.short_pairs)}")
    lines.extend(f"  {model} / {item}: {n}" for model, item, n in grain.short_pairs[:MAX_LISTED])
    lines.append(f"(model, item) pairs with more than {grain.expected_samples} samples: {len(grain.extra_pairs)}")
    lines.extend(f"  {model} / {item}: {n}" for model, item, n in grain.extra_pairs[:MAX_LISTED])
    lines.append(f"items with more than one cluster or category: {len(grain.inconsistent_items)}")
    lines.extend(f"  {item} {label}: {', '.join(values)}" for item, label, values in grain.inconsistent_items[:MAX_LISTED])
    return "\n".join(lines)


def _render_outcomes(outcomes: list[OutcomeCounts], columns: Columns) -> str:
    statuses: list[str] = sorted({status for o in outcomes for status in o.status_counts})
    headers: list[str] = (
        ["model", "rows"]
        + [f"{columns.status}={s}" for s in statuses]
        + ["sys fail", "excluded", "missing score", "graded", "excl. rate"]
    )
    binary: bool = all(o.score_one is not None for o in outcomes)
    if binary:
        headers += ["score 1", "score 0"]
    body: list[list[str]] = []
    for o in outcomes:
        cells: list[str] = (
            [o.model, str(o.rows)]
            + [str(o.status_counts.get(s, 0)) for s in statuses]
            + [
                str(o.system_fail_rows),
                str(o.excluded_status),
                str(o.missing_score),
                str(o.graded),
                f"{o.exclusion_rate:.1%}",
            ]
        )
        if binary:
            cells += [str(o.score_one), str(o.score_zero)]
        body.append(cells)
    if columns.status:
        denom_parts: list[str] = [f"ok ({','.join(columns.ok_statuses)}) with a score"]
        if columns.system_fail_statuses:
            denom_parts.append(f"system-fail ({','.join(columns.system_fail_statuses)}) scored as {columns.system_fail_score:g}")
        note: str = "denominators include: " + " + ".join(denom_parts)
        if columns.exclude_statuses:
            note += f"; excluded instrument errors: {','.join(columns.exclude_statuses)}"
    else:
        note = "denominators are graded rows: rows with a score"
    return "\n".join(["", "== Outcome classes per model", *_table(headers, body), note])


def _render_rates(rates: list[ModelRate], table: ItemTable, level: float, columns: Columns) -> str:
    unit: str = _unit(table)
    pct: str = f"{level * 100:g}%"
    show_manski: bool = table.unit_scale == 100.0 and (
        bool(columns.exclude_statuses) or any(r.excluded_items > 0 or r.excluded_rows > 0 for r in rates)
    )
    headers: list[str] = ["model", "items", "clusters", f"rate ({unit})", "SE clustered", f"{pct} CI", "CI method"]
    if show_manski:
        headers.append("Manski bounds")
    headers += ["SE items indep.", "SE rows pooled"]
    body: list[list[str]] = []
    for r in rates:
        method_label: str = "Wilson" if r.rate.method == "wilson" else (f"t({r.rate.df})" if r.rate.method == "t" else "n/a")
        row: list[str] = [
            r.model,
            str(r.items),
            str(r.clusters),
            _num(r.rate.estimate, table),
            _num(r.rate.se, table),
            _ci(r.rate.low, r.rate.high, table, signed=False),
            method_label,
        ]
        if show_manski:
            row.append(_ci(r.manski_low, r.manski_high, table, signed=False))
        row += [
            _num(r.se_items_independent, table),
            _num(r.se_rows_pooled, table),
        ]
        body.append(row)
    note: str = "rate = mean of item means (no p-value against zero); last two SEs ignore clustering or sampling and are shown for contrast"
    lines: list[str] = ["", "== Per-model rate", *_table(headers, body), note]
    if any(r.pass_k is not None for r in rates):
        lines.extend(_render_model_pass_k(rates, level))
    if any(r.cost is not None or r.latency is not None for r in rates):
        lines.extend(_render_model_telemetry(rates, columns))
    return "\n".join(lines)


def _render_model_pass_k(rates: list[ModelRate], level: float) -> list[str]:
    pct: str = f"{level * 100:g}%"
    first: PassKSummary | None = next((r.pass_k for r in rates if r.pass_k is not None), None)
    assert first is not None
    headers: list[str] = [
        "model",
        "eligible items",
        f"n < {first.k} (excluded)",
        f"pass@{first.k} (pt)",
        f"{pct} CI pass@{first.k}",
        f"pass^{first.k} (pt)",
        f"{pct} CI pass^{first.k}",
    ]
    body: list[list[str]] = []
    for r in rates:
        pk: PassKSummary | None = r.pass_k
        assert pk is not None
        body.append(
            [
                r.model,
                str(pk.items_eligible),
                str(pk.items_insufficient_n),
                _pct_num(pk.pass_at_k.estimate if pk.pass_at_k else None),
                _pct_ci(pk.pass_at_k.low if pk.pass_at_k else None, pk.pass_at_k.high if pk.pass_at_k else None, signed=False),
                _pct_num(pk.pass_hat_k.estimate if pk.pass_hat_k else None),
                _pct_ci(pk.pass_hat_k.low if pk.pass_hat_k else None, pk.pass_hat_k.high if pk.pass_hat_k else None, signed=False),
            ]
        )
    return ["", f"per-model pass@{first.k} and pass^{first.k} (item-level averages; items with n < {first.k} are null/excluded, never 0):", *_table(headers, body)]


def _render_model_telemetry(rates: list[ModelRate], columns: Columns) -> list[str]:
    headers: list[str] = ["model"]
    if columns.cost:
        headers += [f"{columns.cost} mean", f"{columns.cost} p50", f"{columns.cost} p95", f"{columns.cost} total"]
    if columns.latency:
        headers += [f"{columns.latency} mean", f"{columns.latency} p50", f"{columns.latency} p95"]
    body: list[list[str]] = []
    for r in rates:
        cells: list[str] = [r.model]
        if columns.cost:
            c: MetricSummary | None = r.cost
            cells += [f"{c.mean:.4g}", f"{c.p50:.4g}", f"{c.p95:.4g}", f"{c.total:.4g}"] if c else ["n/a", "n/a", "n/a", "n/a"]
        if columns.latency:
            lat: MetricSummary | None = r.latency
            cells += [f"{lat.mean:.4g}", f"{lat.p50:.4g}", f"{lat.p95:.4g}"] if lat else ["n/a", "n/a", "n/a"]
        body.append(cells)
    return ["", "per-model telemetry (valid graded rows):", *_table(headers, body)]


def _render_pair(pair: PairComparison, table: ItemTable, args: argparse.Namespace, columns: Columns, total_pairs: int) -> str:
    unit: str = _unit(table)
    pct: str = f"{args.level * 100:g}%"
    d: Interval = pair.difference
    lines: list[str] = ["", f"== Paired comparison: {pair.candidate} - {pair.baseline}"]
    lines.append(
        f"paired items {pair.items} (excluded listwise: {pair.excluded_listwise_items}; unpaired: "
        f"{pair.only_baseline} only in {pair.baseline}, {pair.only_candidate} only in {pair.candidate}); clusters {pair.clusters}"
    )
    lines.append(
        f"shared-item rates: {pair.baseline} {_num(pair.baseline_rate_shared, table)} {unit}; "
        f"{pair.candidate} {_num(pair.candidate_rate_shared, table)} {unit}"
    )
    lines.append("item mean changes: " + ", ".join(f"{key} {count}" for key, count in pair.changes.items()))
    lines.append(f"difference {_num(d.estimate, table, signed=True)} {unit}")
    if d.degenerate_se:
        sign_part: str = f"; exact two-sided cluster sign-flip p = {_p(d.sign_test_p)}" if d.sign_test_p is not None else ""
        lines.append(f"  paired, clustered: SE 0.00 (degenerate); {pct} CI t({d.df}) n/a; p = {_p(d.p_value)}{sign_part}")
    else:
        lines.append(f"  paired, clustered: SE {_num(d.se, table)}; {pct} CI t({d.df}) {_ci(d.low, d.high, table, signed=True)}; p = {_p(d.p_value)}")
    if pair.p_holm_across_pairs is not None:
        lines.append(f"  multi-pair multiplicity ({total_pairs} pairs): p Holm = {_p(pair.p_holm_across_pairs)}")
    if pair.manski_low is not None and pair.manski_high is not None and (
        pair.excluded_listwise_items > 0 or pair.only_baseline > 0 or pair.only_candidate > 0 or bool(columns.exclude_statuses)
    ):
        union_n: int = pair.items + pair.excluded_listwise_items + pair.only_baseline + pair.only_candidate
        lines.append(
            f"  Manski sensitivity bounds ({union_n} union items): {_ci(pair.manski_low, pair.manski_high, table, signed=True)} {unit}"
        )
    if pair.bootstrap_low is not None and pair.bootstrap_high is not None:
        lines.append(
            f"  cluster bootstrap ({args.bootstrap} replicates, seed {args.seed}): percentile {pct} CI "
            f"{_ci(pair.bootstrap_low, pair.bootstrap_high, table, signed=True)}"
        )
    lines.append(
        f"  for contrast: SE paired with items independent {_num(pair.se_paired_items_independent, table)}; "
        f"SE unpaired, unclustered {_num(pair.se_unpaired_unclustered, table)}; correlation of item means {pair.correlation:.3f}"
    )
    lines.extend(_render_noise(pair))
    if pair.pass_k is not None:
        lines.extend(_render_pair_pass_k(pair.pass_k, args.level))
    if pair.cost is not None:
        lines.append(_render_paired_metric(columns.cost or "cost", pair.cost, pair.baseline, pair.candidate))
    if pair.latency is not None:
        lines.append(_render_paired_metric(columns.latency or "latency", pair.latency, pair.baseline, pair.candidate))
    lines.extend(_render_categories(pair, table, args.level))
    return "\n".join(lines)


def _render_pair_pass_k(pk: PassKSummary, level: float) -> list[str]:
    pct: str = f"{level * 100:g}%"
    lines: list[str] = [
        f"paired pass@{pk.k} / pass^{pk.k} ({pk.items_eligible} eligible shared items, {pk.items_insufficient_n} excluded with n < {pk.k}):"
    ]
    if pk.pass_at_k is not None:
        lines.append(
            f"  pass@{pk.k} diff {_pct_num(pk.pass_at_k.estimate, signed=True)} pt; SE {_pct_num(pk.pass_at_k.se)}; "
            f"{pct} CI {_pct_ci(pk.pass_at_k.low, pk.pass_at_k.high, signed=True)}; p = {_p(pk.pass_at_k.p_value)}"
        )
    else:
        lines.append(f"  pass@{pk.k} diff n/a (no shared items with n >= {pk.k} in both models)")
    if pk.pass_hat_k is not None:
        lines.append(
            f"  pass^{pk.k} diff {_pct_num(pk.pass_hat_k.estimate, signed=True)} pt; SE {_pct_num(pk.pass_hat_k.se)}; "
            f"{pct} CI {_pct_ci(pk.pass_hat_k.low, pk.pass_hat_k.high, signed=True)}; p = {_p(pk.pass_hat_k.p_value)}"
        )
    else:
        lines.append(f"  pass^{pk.k} diff n/a (no shared items with n >= {pk.k} in both models)")
    return lines


def _render_paired_metric(name: str, summary: PairedMetricSummary, baseline: str, candidate: str) -> str:
    return (
        f"paired {name} (shared items, valid rows): {baseline} mean {summary.baseline_mean:.4g} "
        f"(p50 {summary.baseline_p50:.4g}, p95 {summary.baseline_p95:.4g}); "
        f"{candidate} mean {summary.candidate_mean:.4g} "
        f"(p50 {summary.candidate_p50:.4g}, p95 {summary.candidate_p95:.4g}); "
        f"diff {summary.mean_diff:+.4g}"
    )


def _render_noise(pair: PairComparison) -> list[str]:
    if pair.noise is None:
        return ["noise split: not estimable (needs at least 2 shared items with >= 2 graded samples from both models)"]
    n: NoiseSplit = pair.noise
    share_text: str = "n/a" if math.isnan(n.prediction_share) else f"{n.prediction_share:.0%}"
    lines: list[str] = [
        f"noise split of the per-item difference ({n.items_used} of {n.shared_items} shared items with >= 2 samples per model):",
        f"  total variance {n.total_variance:.4f} = prediction {n.prediction_variance:.4f} + data {n.data_variance:.4f}; "
        f"prediction share {share_text}",
    ]
    if n.data_variance <= 0:
        lines.append("  data variance estimate is at or below zero: between-item data variance is unresolved at this sample size")
    return lines


def _render_categories(pair: PairComparison, table: ItemTable, level: float) -> list[str]:
    if not pair.categories:
        return []
    pct: str = f"{level * 100:g}%"
    headers: list[str] = [
        "category",
        "items",
        "clusters",
        "diff",
        "SE indep.",
        "SE clust.",
        f"{pct} CI t(C-1)",
        "p indep. (z)",
        "p clust.",
        "p Holm",
        "p BH",
        "note",
    ]
    body: list[list[str]] = [_category_cells(row, table) for row in pair.categories]
    family_note: str = (
        f"family: {len(pair.family)} categories ({', '.join(pair.family)}); "
        "Holm and BH retain full family size m without coercing null/unestimable tests to 1.0"
    )
    return ["", f"per category, {pair.candidate} - {pair.baseline} ({_unit(table)}):", *_table(headers, body), family_note]


def _category_cells(row: CategoryRow, table: ItemTable) -> list[str]:
    return [
        row.category,
        str(row.items),
        str(row.clusters),
        _num(row.difference, table, signed=True),
        _num(row.se_items_independent, table),
        _num(row.se_clustered, table),
        _ci(row.low, row.high, table, signed=True),
        _p(row.p_items_independent),
        _p(row.p_clustered),
        _p(row.p_holm),
        _p(row.p_bh),
        row.note,
    ]


def _render_warnings(warnings: list[str]) -> str:
    return "\n".join(["", "== Warnings", *(f"- {warning}" for warning in warnings)])


def _unit(table: ItemTable) -> str:
    return "pt" if table.unit_scale == 100.0 else "score units"


def _num(value: float | None, table: ItemTable, *, signed: bool = False) -> str:
    if value is None or math.isnan(value):
        return "n/a"
    scaled: float = value * table.unit_scale
    return f"{scaled:+.2f}" if signed else f"{scaled:.2f}"


def _ci(low: float | None, high: float | None, table: ItemTable, *, signed: bool = True) -> str:
    if low is None or high is None or math.isnan(low) or math.isnan(high):
        return "n/a"
    return f"[{_num(low, table, signed=signed)}, {_num(high, table, signed=signed)}]"


def _pct_num(value: float | None, *, signed: bool = False) -> str:
    if value is None or math.isnan(value):
        return "n/a"
    scaled: float = value * 100.0
    return f"{scaled:+.2f}" if signed else f"{scaled:.2f}"


def _pct_ci(low: float | None, high: float | None, *, signed: bool = False) -> str:
    if low is None or high is None or math.isnan(low) or math.isnan(high):
        return "n/a"
    return f"[{_pct_num(low, signed=signed)}, {_pct_num(high, signed=signed)}]"


def _p(value: float | None) -> str:
    if value is None or math.isnan(value):
        return "n/a"
    return f"{value:.4f}" if value >= 0.0001 else f"{value:.1e}"


def _table(headers: list[str], body: list[list[str]]) -> list[str]:
    widths: list[int] = [max(len(cells[i]) for cells in [headers, *body]) for i in range(len(headers))]
    return ["  ".join(cell.ljust(width) for cell, width in zip(cells, widths, strict=True)).rstrip() for cells in [headers, *body]]


def _finite(value: object) -> object:
    """Replace NaN/Inf with None so the JSON report is strictly valid JSON."""
    if isinstance(value, float) and (math.isnan(value) or math.isinf(value)):
        return None
    if isinstance(value, dict):
        return {key: _finite(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_finite(item) for item in value]
    return value


if __name__ == "__main__":
    sys.exit(main())
