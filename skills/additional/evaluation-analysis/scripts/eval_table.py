"""Read a per-sample eval result table and check its grain for eval_compare.py.

The table has one row per (model, item, sample). This module parses JSONL, CSV,
or TSV into typed rows, rejects missing columns, extra CSV columns, blank key
values, and unclassified or contradictory statuses, reports duplicate keys,
missing (model, item) pairs, short or extra sample counts, and items whose
cluster or category disagrees across rows, and reduces the K samples of each
(model, item) to one item score. Records are dataclasses rather than Pydantic
models because the skill's scripts must run on a bare Python install.
"""

from __future__ import annotations

import csv
import json
import math
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path

import eval_stats as stats

MISSING_SCORE_TOKENS: frozenset[str] = frozenset({"", "na", "nan", "null", "none"})
TRUE_TOKENS: frozenset[str] = frozenset({"true", "yes"})
FALSE_TOKENS: frozenset[str] = frozenset({"false", "no"})
MAX_LISTED: int = 10  # examples printed per finding


class InputError(Exception):
    """The input cannot be analyzed as given; the message says what to fix."""


@dataclass(frozen=True)
class Columns:
    """Column names and status partition rules for the eval result table."""

    model: str
    item: str
    score: str
    sample: str | None
    cluster: str | None
    category: str | None
    status: str | None
    ok_statuses: tuple[str, ...] = ("ok",)
    system_fail_statuses: tuple[str, ...] = ()
    system_fail_score: float | None = None
    exclude_statuses: tuple[str, ...] = ()
    cost: str | None = None
    latency: str | None = None


@dataclass(frozen=True)
class Row:
    """One sample record; ``line`` is its 1-based line number in the input file."""

    line: int
    model: str
    item: str
    sample: str
    score: float | None  # effective score entering denominator (None if excluded/missing)
    raw_score: float | None  # parsed score as recorded in the input
    cluster: str
    category: str
    status: str | None
    status_class: str = "ok"  # "ok", "system_fail", or "exclude"
    cost: float | None = None
    latency: float | None = None


@dataclass
class DuplicateKey:
    model: str
    item: str
    sample: str
    lines: list[int]
    conflicting: bool  # rows disagree on score, status, cost, or latency


@dataclass
class GrainReport:
    """What the table holds against what a complete models x items x K table would hold."""

    rows: int
    distinct_keys: int
    duplicate_keys: list[DuplicateKey]
    duplicate_rows: int  # every row that shares its key with another row
    models: list[str]
    items: int
    expected_samples: int
    samples_declared: bool
    expected_rows: int
    missing_pairs: list[tuple[str, str]]
    short_pairs: list[tuple[str, str, int]]
    extra_pairs: list[tuple[str, str, int]]
    inconsistent_items: list[tuple[str, str, list[str]]]  # item, column, distinct values


@dataclass
class OutcomeCounts:
    """Row counts per outcome class for one model, after duplicate handling."""

    model: str
    rows: int
    status_counts: dict[str, int]
    ok_rows: int
    system_fail_rows: int
    excluded_status: int
    missing_score: int
    graded: int
    exclusion_rate: float
    score_one: int | None  # None when scores are not binary
    score_zero: int | None


@dataclass
class ItemScore:
    """A (model, item) reduced over its valid graded samples."""

    mean: float
    variance: float  # over samples, ddof=1; NaN with one sample
    samples: int
    raw_scores: tuple[float, ...] = ()
    excluded_rows: int = 0
    missing_score_rows: int = 0
    system_fail_rows: int = 0


@dataclass
class ItemTable:
    """Item-level scores, unresolved exclusions, and optional telemetry per item."""

    all_items: tuple[str, ...]
    models: tuple[str, ...]
    scores: dict[str, dict[str, ItemScore]]  # model -> item -> score
    excluded_items: dict[str, set[str]]  # model -> items with any exclude_status or missing_score row
    item_unresolved_counts: dict[str, dict[str, int]]  # model -> item -> unresolved row count
    graded_rows: dict[str, list[float]]  # model -> every valid graded sample score
    cluster_of: dict[str, str]
    category_of: dict[str, str]
    binary: bool
    unit_scale: float  # 100 when every score lies in [0, 1], else 1
    clusters_are_items: bool = field(default=False)
    cost_rows: dict[str, list[float]] = field(default_factory=dict)
    latency_rows: dict[str, list[float]] = field(default_factory=dict)
    item_costs: dict[str, dict[str, list[float]]] = field(default_factory=dict)
    item_latencies: dict[str, dict[str, list[float]]] = field(default_factory=dict)


def validate_status_config(columns: Columns) -> None:
    """Validate status partition flags before reading or classifying rows."""
    if columns.status is None:
        if columns.system_fail_statuses or columns.exclude_statuses or columns.system_fail_score is not None:
            raise InputError("--system-fail-status, --system-fail-score, and --exclude-status require --status")
        return
    if not columns.ok_statuses:
        raise InputError("--ok-status must list at least one status when --status is set")
    if columns.system_fail_statuses and columns.system_fail_score is None:
        raise InputError("--system-fail-score (e.g. 0.0 or 1.0) is required whenever --system-fail-status is set")
    if columns.system_fail_score is not None and not columns.system_fail_statuses:
        raise InputError("--system-fail-score requires --system-fail-status")
    if columns.system_fail_score is not None and (math.isnan(columns.system_fail_score) or math.isinf(columns.system_fail_score)):
        raise InputError("--system-fail-score must be finite")
    ok_set: set[str] = set(columns.ok_statuses)
    fail_set: set[str] = set(columns.system_fail_statuses)
    excl_set: set[str] = set(columns.exclude_statuses)
    overlap: set[str] = (ok_set & fail_set) | (ok_set & excl_set) | (fail_set & excl_set)
    if overlap:
        raise InputError(f"overlapping status values across status partitions: {', '.join(sorted(overlap))}")


def read_records(path: Path, file_format: str | None) -> list[tuple[int, dict[str, object]]]:
    """Return (data line number, record) pairs from a JSONL, CSV, or TSV file."""
    chosen: str = file_format or _format_from_suffix(path)
    if not path.is_file():
        raise InputError(f"input file not found: {path}")
    if chosen == "jsonl":
        return _read_jsonl(path)
    delimiter: str = "\t" if chosen == "tsv" else ","
    with path.open(newline="", encoding="utf-8") as handle:
        reader: csv.DictReader[str] = csv.DictReader(handle, delimiter=delimiter)
        if reader.fieldnames is None:
            raise InputError(f"{path} has no header row")
        if any(name is None or not name.strip() for name in reader.fieldnames):
            raise InputError(f"{path.name} has an empty column name in its header row")
        records: list[tuple[int, dict[str, object]]] = []
        for index, record in enumerate(reader, start=2):
            if None in record:
                extra = record[None]
                raise InputError(
                    f"{path.name} line {index} has extra column(s) beyond the header ({len(reader.fieldnames)} columns expected): {extra!r}"
                )
            records.append((index, dict(record)))
        return records


def _format_from_suffix(path: Path) -> str:
    suffix: str = path.suffix.lower()
    formats: dict[str, str] = {".jsonl": "jsonl", ".ndjson": "jsonl", ".csv": "csv", ".tsv": "tsv"}
    if suffix not in formats:
        raise InputError(f"cannot tell the format of {path.name}; pass --format jsonl, csv, or tsv")
    return formats[suffix]


def _read_jsonl(path: Path) -> list[tuple[int, dict[str, object]]]:
    records: list[tuple[int, dict[str, object]]] = []
    with path.open(encoding="utf-8") as handle:
        for line_number, text in enumerate(handle, start=1):
            if not text.strip():
                continue
            try:
                value: object = json.loads(text)
            except json.JSONDecodeError as err:
                raise InputError(f"{path.name} line {line_number} is not valid JSON: {err.msg}") from err
            if not isinstance(value, dict):
                raise InputError(f"{path.name} line {line_number} is not a JSON object")
            records.append((line_number, value))
    return records


def parse_rows(records: list[tuple[int, dict[str, object]]], columns: Columns) -> list[Row]:
    """Validate column presence, status partitions, and values, then convert to typed rows."""
    validate_status_config(columns)
    if not records:
        raise InputError("the input has no data rows")
    present: set[str] = set().union(*(record.keys() for _, record in records))
    wanted: list[str] = [
        name
        for name in (
            columns.model,
            columns.item,
            columns.score,
            columns.sample,
            columns.cluster,
            columns.category,
            columns.status,
            columns.cost,
            columns.latency,
        )
        if name is not None
    ]
    absent: list[str] = [name for name in wanted if name not in present]
    if absent:
        raise InputError(f"missing column(s) {', '.join(absent)}; the input has {', '.join(sorted(str(k) for k in present))}")

    ok_set: set[str] = set(columns.ok_statuses)
    fail_set: set[str] = set(columns.system_fail_statuses)
    excl_set: set[str] = set(columns.exclude_statuses)

    blank: dict[str, list[int]] = defaultdict(list)
    unknown_statuses: dict[str, list[int]] = defaultdict(list)
    rows: list[Row] = []
    for line, record in records:
        values: dict[str, str] = {}
        for name in (columns.model, columns.item, columns.sample, columns.cluster, columns.category):
            if name is None:
                continue
            text: str = _text(record.get(name))
            if not text:
                blank[name].append(line)
            values[name] = text
        raw_score: float | None = _score(record.get(columns.score), columns.score, line)
        cost: float | None = _metric(record.get(columns.cost), columns.cost, line) if columns.cost else None
        latency: float | None = _metric(record.get(columns.latency), columns.latency, line) if columns.latency else None

        status: str | None = None
        status_class: str = "ok"
        effective_score: float | None = raw_score
        if columns.status is not None:
            status = _text(record.get(columns.status)) or "(blank)"
            if status in ok_set:
                status_class = "ok"
                effective_score = raw_score
            elif status in fail_set:
                assert columns.system_fail_score is not None
                if raw_score is not None and not math.isclose(raw_score, columns.system_fail_score, rel_tol=0.0, abs_tol=1e-12):
                    raise InputError(
                        f"line {line}: status {status!r} is in --system-fail-status with --system-fail-score={columns.system_fail_score:g}, "
                        f"but the row carries contradictory score {raw_score:g}"
                    )
                status_class = "system_fail"
                effective_score = columns.system_fail_score
            elif status in excl_set:
                status_class = "exclude"
                effective_score = None
            else:
                unknown_statuses[status].append(line)
                continue

        rows.append(
            Row(
                line=line,
                model=values[columns.model],
                item=values[columns.item],
                sample=values[columns.sample] if columns.sample else "",
                score=effective_score,
                raw_score=raw_score,
                cluster=values[columns.cluster] if columns.cluster else values[columns.item],
                category=values[columns.category] if columns.category else "",
                status=status,
                status_class=status_class,
                cost=cost,
                latency=latency,
            )
        )
    if blank:
        details: str = "; ".join(f"{name} on lines {_first(lines)}" for name, lines in blank.items())
        raise InputError(f"empty values in key or grouping columns: {details}")
    if unknown_statuses:
        details = "; ".join(f"{name!r} on lines {_first(lines)}" for name, lines in sorted(unknown_statuses.items()))
        raise InputError(
            f"unclassified status value(s) in {columns.status}: {details}; "
            "assign every status to --ok-status, --system-fail-status (with --system-fail-score), or --exclude-status"
        )
    return rows


def _text(value: object) -> str:
    if value is None:
        return ""
    if isinstance(value, float) and math.isnan(value):
        return ""
    return str(value).strip()


def _score(value: object, column: str, line: int) -> float | None:
    if value is None:
        return None
    if isinstance(value, bool):
        return 1.0 if value else 0.0
    text: str = str(value).strip().lower()
    if text in MISSING_SCORE_TOKENS:
        return None
    if text in TRUE_TOKENS:
        return 1.0
    if text in FALSE_TOKENS:
        return 0.0
    try:
        number: float = float(value) if isinstance(value, (int, float)) else float(text)
    except (ValueError, OverflowError) as err:
        raise InputError(f"score column {column} must be numeric or boolean; line {line} has {value!r}") from err
    if math.isinf(number):
        raise InputError(f"score column {column} must be finite; line {line} has {value!r}")
    return None if math.isnan(number) else number


def _metric(value: object, column: str, line: int) -> float | None:
    """Parse an optional non-negative finite telemetry column (cost or latency)."""
    if value is None or isinstance(value, bool):
        if isinstance(value, bool):
            raise InputError(f"metric column {column} must be numeric; line {line} has {value!r}")
        return None
    text: str = str(value).strip().lower()
    if text in MISSING_SCORE_TOKENS:
        return None
    try:
        number: float = float(value) if isinstance(value, (int, float)) else float(text)
    except (ValueError, OverflowError) as err:
        raise InputError(f"metric column {column} must be numeric; line {line} has {value!r}") from err
    if math.isinf(number):
        raise InputError(f"metric column {column} must be finite; line {line} has {value!r}")
    if math.isnan(number):
        return None
    if number < 0.0:
        raise InputError(f"metric column {column} must be non-negative; line {line} has {value!r}")
    return number


def _first(lines: list[int]) -> str:
    shown: str = ", ".join(str(line) for line in lines[:MAX_LISTED])
    return shown + (f" and {len(lines) - MAX_LISTED} more" if len(lines) > MAX_LISTED else "")


def inspect_grain(rows: list[Row], expected_samples: int | None) -> GrainReport:
    """Compare the table with a complete models x items x K grid and find key collisions."""
    by_key: dict[tuple[str, str, str], list[Row]] = defaultdict(list)
    for row in rows:
        by_key[(row.model, row.item, row.sample)].append(row)
    duplicates: list[DuplicateKey] = [
        DuplicateKey(
            model=key[0],
            item=key[1],
            sample=key[2],
            lines=[row.line for row in group],
            conflicting=len({(row.raw_score, row.status, row.cost, row.latency) for row in group}) > 1,
        )
        for key, group in by_key.items()
        if len(group) > 1
    ]
    models: list[str] = sorted({row.model for row in rows})
    items: list[str] = sorted({row.item for row in rows})
    samples_per_pair: Counter[tuple[str, str]] = Counter((model, item) for model, item, _ in by_key)
    k: int = expected_samples if expected_samples is not None else max(samples_per_pair.values())
    missing: list[tuple[str, str]] = [(m, i) for m in models for i in items if (m, i) not in samples_per_pair]
    short: list[tuple[str, str, int]] = [(m, i, n) for (m, i), n in sorted(samples_per_pair.items()) if n < k]
    extra: list[tuple[str, str, int]] = [(m, i, n) for (m, i), n in sorted(samples_per_pair.items()) if n > k]
    return GrainReport(
        rows=len(rows),
        distinct_keys=len(by_key),
        duplicate_keys=duplicates,
        duplicate_rows=sum(len(d.lines) for d in duplicates),
        models=models,
        items=len(items),
        expected_samples=k,
        samples_declared=expected_samples is not None,
        expected_rows=len(models) * len(items) * k,
        missing_pairs=missing,
        short_pairs=short,
        extra_pairs=extra,
        inconsistent_items=_inconsistent_items(rows),
    )


def _inconsistent_items(rows: list[Row]) -> list[tuple[str, str, list[str]]]:
    """Items whose cluster or category differs across rows, the usual mark of a bad join."""
    clusters: dict[str, set[str]] = defaultdict(set)
    categories: dict[str, set[str]] = defaultdict(set)
    for row in rows:
        clusters[row.item].add(row.cluster)
        categories[row.item].add(row.category)
    found: list[tuple[str, str, list[str]]] = []
    for label, mapping in (("cluster", clusters), ("category", categories)):
        found.extend((item, label, sorted(values)) for item, values in sorted(mapping.items()) if len(values) > 1)
    return found


def keep_first_of_each_key(rows: list[Row]) -> list[Row]:
    """Drop every row whose key already appeared earlier in the file."""
    seen: set[tuple[str, str, str]] = set()
    kept: list[Row] = []
    for row in rows:
        key: tuple[str, str, str] = (row.model, row.item, row.sample)
        if key not in seen:
            seen.add(key)
            kept.append(row)
    return kept


def _is_graded(row: Row) -> bool:
    return (row.status_class == "ok" and row.score is not None) or row.status_class == "system_fail"


def count_outcomes(rows: list[Row], columns: Columns) -> list[OutcomeCounts]:
    """Count outcome classes per model: ok, system_fail (in denominator), and excluded/missing."""
    del columns  # status_class already reflects status partition config
    by_model: dict[str, list[Row]] = defaultdict(list)
    for row in rows:
        by_model[row.model].append(row)
    graded_scores: list[float] = [row.score for row in rows if _is_graded(row) and row.score is not None]
    binary: bool = bool(graded_scores) and all(score in (0.0, 1.0) for score in graded_scores)
    counts: list[OutcomeCounts] = []
    for model in sorted(by_model):
        group: list[Row] = by_model[model]
        graded: list[float] = [row.score for row in group if _is_graded(row) and row.score is not None]
        statuses: Counter[str] = Counter(row.status for row in group if row.status is not None)
        ok_rows: int = sum(1 for row in group if row.status_class == "ok" and row.score is not None)
        system_fail_rows: int = sum(1 for row in group if row.status_class == "system_fail")
        excluded_status: int = sum(1 for row in group if row.status_class == "exclude")
        missing_score: int = sum(1 for row in group if row.status_class == "ok" and row.score is None)
        unresolved: int = excluded_status + missing_score
        counts.append(
            OutcomeCounts(
                model=model,
                rows=len(group),
                status_counts=dict(sorted(statuses.items())),
                ok_rows=ok_rows,
                system_fail_rows=system_fail_rows,
                excluded_status=excluded_status,
                missing_score=missing_score,
                graded=len(graded),
                exclusion_rate=unresolved / len(group) if group else 0.0,
                score_one=sum(1 for s in graded if s == 1.0) if binary else None,
                score_zero=sum(1 for s in graded if s == 0.0) if binary else None,
            )
        )
    return counts


def reduce_to_items(rows: list[Row], columns: Columns) -> ItemTable:
    """Average each (model, item)'s valid graded samples into one item score."""
    samples: dict[str, dict[str, list[float]]] = defaultdict(lambda: defaultdict(list))
    graded_rows: dict[str, list[float]] = defaultdict(list)
    excluded_items: dict[str, set[str]] = defaultdict(set)
    item_excl_rows: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    item_miss_rows: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    item_sysfail_rows: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    item_unresolved: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    cost_rows: dict[str, list[float]] = defaultdict(list)
    latency_rows: dict[str, list[float]] = defaultdict(list)
    item_costs: dict[str, dict[str, list[float]]] = defaultdict(lambda: defaultdict(list))
    item_latencies: dict[str, dict[str, list[float]]] = defaultdict(lambda: defaultdict(list))

    all_models: tuple[str, ...] = tuple(sorted({row.model for row in rows}))
    all_items: tuple[str, ...] = tuple(sorted({row.item for row in rows}))

    for row in rows:
        if _is_graded(row) and row.score is not None:
            samples[row.model][row.item].append(row.score)
            graded_rows[row.model].append(row.score)
            if row.status_class == "system_fail":
                item_sysfail_rows[row.model][row.item] += 1
            if row.cost is not None:
                cost_rows[row.model].append(row.cost)
                item_costs[row.model][row.item].append(row.cost)
            if row.latency is not None:
                latency_rows[row.model].append(row.latency)
                item_latencies[row.model][row.item].append(row.latency)
        else:
            excluded_items[row.model].add(row.item)
            item_unresolved[row.model][row.item] += 1
            if row.status_class == "exclude":
                item_excl_rows[row.model][row.item] += 1
            else:
                item_miss_rows[row.model][row.item] += 1

    if not graded_rows:
        raise InputError("no graded rows remain after excluding instrument errors and missing scores")
    every_score: list[float] = [s for model_scores in graded_rows.values() for s in model_scores]
    scores: dict[str, dict[str, ItemScore]] = {
        model: {
            item: ItemScore(
                mean=stats.mean(values),
                variance=stats.sample_variance(values),
                samples=len(values),
                raw_scores=tuple(values),
                excluded_rows=item_excl_rows[model][item],
                missing_score_rows=item_miss_rows[model][item],
                system_fail_rows=item_sysfail_rows[model][item],
            )
            for item, values in per_item.items()
        }
        for model, per_item in samples.items()
    }
    return ItemTable(
        all_items=all_items,
        models=all_models,
        scores=scores,
        excluded_items={model: set(excluded_items[model]) for model in all_models},
        item_unresolved_counts={model: dict(item_unresolved[model]) for model in all_models},
        graded_rows=dict(graded_rows),
        cluster_of={row.item: row.cluster for row in rows},
        category_of={row.item: row.category for row in rows},
        binary=all(s in (0.0, 1.0) for s in every_score),
        unit_scale=100.0 if all(0.0 <= s <= 1.0 for s in every_score) else 1.0,
        clusters_are_items=columns.cluster is None,
        cost_rows={model: list(cost_rows[model]) for model in all_models if cost_rows[model]},
        latency_rows={model: list(latency_rows[model]) for model in all_models if latency_rows[model]},
        item_costs={model: dict(item_costs[model]) for model in all_models if item_costs[model]},
        item_latencies={model: dict(item_latencies[model]) for model in all_models if item_latencies[model]},
    )
