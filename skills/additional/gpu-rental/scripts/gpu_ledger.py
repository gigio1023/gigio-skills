#!/usr/bin/env python3
"""Ledger helper for rented GPUs, owned GPU hosts, and inference API spend.

Subcommands:
  profile   print the local profile and check that the tools and SSH aliases it names resolve
  log       append one start, stop, create, delete, preempt, or hold event to the event log
  events    print the event log in local time
  runtime   bill events: hours and cost per resource, spend to date, current burn, daily and monthly
  hosts     run nvidia-smi on every host in the profile over SSH and print GPU use
  tokens    price token usage records with a model catalog's per-token prices

Only `log` writes, and only to the event log file. Nothing here calls a cloud API.
Standard library only; needs Python 3.11 or newer (tomllib, zoneinfo).
"""

from __future__ import annotations

import argparse
import concurrent.futures as cf
import datetime as dt
import json
import os
import shutil
import subprocess
import sys
import tomllib
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable
from zoneinfo import ZoneInfo

CONFIG_HOME = Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config"))
DEFAULT_PROFILE = CONFIG_HOME / "gpu-rental" / "profile.toml"
DEFAULT_EVENTS = Path.home() / ".local" / "state" / "gpu-rental" / "events.jsonl"
ACTIONS = ("create", "start", "stop", "preempt", "delete", "hold", "release")
STOPS = {"stop", "preempt"}
HOURS_PER_MONTH = 730.0  # 8,760 hours / 12, the convention most providers quote monthly prices in
GPU_QUERY = "index,name,memory.used,memory.total,utilization.gpu"


def die(message: str) -> None:
    print(f"gpu_ledger: {message}", file=sys.stderr)
    raise SystemExit(2)


def load_profile(path: Path | None) -> dict[str, Any]:
    target = path or Path(os.environ.get("GPU_RENTAL_PROFILE", DEFAULT_PROFILE))
    if not target.exists():
        return {"_path": str(target), "_missing": True}
    with target.open("rb") as handle:
        data = tomllib.load(handle)
    data["_path"] = str(target)
    return data


def events_path(profile: dict[str, Any]) -> Path:
    return Path(os.path.expanduser(profile.get("events_file", str(DEFAULT_EVENTS))))


def zone(profile: dict[str, Any]) -> ZoneInfo:
    return ZoneInfo(profile.get("timezone", "Asia/Seoul"))


def parse_time(value: str) -> dt.datetime:
    text = value.strip().replace("Z", "+00:00")
    moment = dt.datetime.fromisoformat(text)
    if moment.tzinfo is None:
        die(f"time without offset: {value!r}; give an offset such as +09:00 or Z")
    return moment.astimezone(dt.timezone.utc)


def local(moment: dt.datetime, tz: ZoneInfo) -> str:
    return moment.astimezone(tz).strftime("%Y-%m-%d %H:%M")


def read_events(paths: Iterable[Path], default_missing_ok: Path | None = None) -> list[dict[str, Any]]:
    """Read JSONL files or JSON arrays of events; skip blank lines, fail loudly on malformed ones."""
    events: list[dict[str, Any]] = []
    for path in paths:
        if not path.exists():
            if path == default_missing_ok:
                print(f"no events logged yet at {path}; the ledger rests on provider reads alone", file=sys.stderr)
                continue
            die(f"no event file at {path}")
        text = path.read_text()
        if text.lstrip().startswith("["):
            events.extend(json.loads(text))
            continue
        for number, line in enumerate(text.splitlines(), 1):
            if line.strip():
                try:
                    events.append(json.loads(line))
                except json.JSONDecodeError as error:
                    die(f"{path}:{number}: {error}")
    for event in events:
        for key in ("time", "resource", "action"):
            if key not in event:
                die(f"event without {key!r}: {event}")
        if event["action"] not in ACTIONS:
            die(f"unknown action {event['action']!r}; use one of {', '.join(ACTIONS)}")
        event["_t"] = parse_time(event["time"])
    events.sort(key=lambda e: e["_t"])
    return events


# ---------------------------------------------------------------- profile


def cmd_profile(args: argparse.Namespace, profile: dict[str, Any]) -> None:
    print(f"profile: {profile['_path']}" + (" (missing)" if profile.get("_missing") else ""))
    if profile.get("_missing"):
        print("copy profile.example.toml from the skill to that path and fill it in")
        return
    print(f"events:  {events_path(profile)}")
    print(f"zone:    {zone(profile).key}")
    for provider in ("nebius", "runpod", "skypilot", "token_factory"):
        section = profile.get(provider)
        if not section:
            continue
        shown = {k: v for k, v in section.items() if k not in ("key_file",)}
        print(f"{provider}: {json.dumps(shown, ensure_ascii=False)}")
    hosts = profile.get("hosts", [])
    print(f"hosts:   {len(hosts)}")
    if not args.check:
        return
    problems = 0
    for provider, key in (("nebius", "cli"), ("skypilot", "cli")):
        tool = (profile.get(provider) or {}).get(key)
        if tool and not shutil.which(os.path.expanduser(tool)):
            print(f"  missing tool: {provider}.{key} = {tool}")
            problems += 1
    key_file = (profile.get("token_factory") or {}).get("key_file")
    if key_file and not Path(os.path.expanduser(key_file)).exists():
        print(f"  missing file: token_factory.key_file = {key_file}")
        problems += 1
    for host in hosts:
        alias = host.get("ssh")
        if not alias:
            continue
        resolved = subprocess.run(["ssh", "-G", alias], capture_output=True, text=True)
        names = [l.split(" ", 1)[1] for l in resolved.stdout.splitlines() if l.startswith("hostname ")]
        if resolved.returncode != 0 or names == [alias] and "." not in alias:
            print(f"  ssh alias {alias!r} does not resolve to a configured host")
            problems += 1
    print("check: ok" if problems == 0 else f"check: {problems} problem(s)")


# ---------------------------------------------------------------- log and events


def cmd_log(args: argparse.Namespace, profile: dict[str, Any]) -> None:
    moment = parse_time(args.time) if args.time else dt.datetime.now(dt.timezone.utc)
    event: dict[str, Any] = {
        "time": moment.isoformat(timespec="seconds").replace("+00:00", "Z"),
        "provider": args.provider,
        "resource": args.resource,
        "action": args.action,
    }
    for key in ("name", "kind", "reason", "usd_per_hour", "by"):
        value = getattr(args, key)
        if value is not None:
            event[key] = value
    target = events_path(profile)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("a") as handle:
        handle.write(json.dumps(event, ensure_ascii=False) + "\n")
    print(f"logged to {target}: {json.dumps(event, ensure_ascii=False)}")


def cmd_events(args: argparse.Namespace, profile: dict[str, Any]) -> None:
    tz = zone(profile)
    files = [Path(p) for p in args.files] or [events_path(profile)]
    default = None if args.files else events_path(profile)
    since = parse_time(args.since) if args.since else None
    for event in read_events(files, default):
        if since and event["_t"] < since:
            continue
        if args.provider and event.get("provider") != args.provider:
            continue
        rate = event.get("usd_per_hour")
        print("\t".join([
            local(event["_t"], tz), event.get("provider", "?"), event["action"],
            event.get("name") or event["resource"], f"${rate}/h" if rate is not None else "",
            event.get("reason", ""),
        ]))


# ---------------------------------------------------------------- runtime


@dataclass
class Ledger:
    resource: str
    name: str = ""
    provider: str = ""
    kind: str = "compute"
    running_since: dt.datetime | None = None
    rate: float | None = None
    deleted: bool = False
    hours: float = 0.0
    cost: float = 0.0
    unpriced_hours: float = 0.0
    starts: int = 0
    notes: list[str] = field(default_factory=list)

    def close(self, until: dt.datetime) -> None:
        if self.running_since is None:
            return
        span = max(0.0, (until - self.running_since).total_seconds() / 3600)
        self.hours += span
        if self.rate is None:
            self.unpriced_hours += span
        else:
            self.cost += span * self.rate
        self.running_since = None


LedgerKey = str | tuple[str, str]


def bill(events: list[dict[str, Any]], rates: dict[str, Any], now: dt.datetime) -> dict[LedgerKey, Ledger]:
    """Turn events into billed hours. Compute bills while running; storage bills from create to delete.

    Each interval uses the rate recorded on the event that opened it (the price read at that start),
    then the resource's last known rate, then the rates file. Events with "ok": false are ignored,
    because a start that never reached RUNNING or a failed stop did not change billing.
    Keep bare keys for unique resource IDs. Shared IDs need (provider, resource) keys.
    """
    active = [e for e in events if e.get("ok") is not False and e["_t"] <= now]
    providers: dict[str, set[str]] = defaultdict(set)
    for event in active:
        if event.get("provider"):
            providers[event["resource"]].add(event["provider"])

    accounts: dict[LedgerKey, str] = {}
    books: dict[LedgerKey, Ledger] = {}
    for event in active:
        rid = event["resource"]
        key: LedgerKey = rid
        if len(providers[rid]) > 1:
            if not event.get("provider"):
                die(f"multiple providers use {rid!r}; specify a provider on each event")
            if rid in rates:
                die(f"ambiguous rate for {rid!r}; log rates per provider or split the input by provider")
            key = (event["provider"], rid)
        # Imported events may identify accounts even when --provider was not scoped.
        account = event.get("account_id", event.get("account"))
        if account is not None and accounts.setdefault(key, str(account)) != str(account):
            die("multiple accounts share a resource ID; use distinct provider aliases or split the input by account")
        book = books.get(key)
        if book is None:
            override = rates.get(rid, {})
            book = books[key] = Ledger(rid, kind=event.get("kind") or override.get("kind", "compute"))
            book.rate = override.get("usd_per_hour")
        book.name = event.get("name") or book.name
        book.provider = event.get("provider") or book.provider
        if event.get("kind"):
            book.kind = event["kind"]
        action, moment = event["action"], event["_t"]
        if book.deleted and action not in ("hold", "release"):
            book.notes.append(f"{action} after delete at {moment.isoformat()}")
            continue
        rate = event.get("usd_per_hour")
        if action in ("create", "start"):
            if book.running_since is not None:
                continue
            if rate is not None:
                book.rate = float(rate)
            if action == "start" or book.kind == "storage" or event.get("running", True):
                book.running_since = moment
                book.starts += 1
        elif action in STOPS:
            if book.kind == "storage" or book.running_since is None:
                continue
            book.close(moment)
            if rate is not None:
                book.rate = float(rate)  # fallback for a later start, never the interval just closed
        elif action == "delete":
            book.close(moment)
            book.deleted = True
    for book in books.values():
        if book.running_since is not None:
            live_rate = book.rate
            book.close(now)
            book.running_since = now  # still running: keep the flag for the burn
            book.rate = live_rate
    return books


def state_of(book: Ledger) -> str:
    if book.running_since is not None:
        return "kept" if book.kind == "storage" else "running"
    return "deleted" if book.deleted else "stopped"


def cmd_runtime(args: argparse.Namespace, profile: dict[str, Any]) -> None:
    tz = zone(profile)
    files = [Path(p) for p in args.files] or [events_path(profile)]
    rates = json.loads(Path(args.rates).read_text()) if args.rates else {}
    now = parse_time(args.now) if args.now else dt.datetime.now(dt.timezone.utc)
    books = bill(read_events(files, None if args.files else events_path(profile)), rates, now)
    if args.provider:
        books = {k: v for k, v in books.items() if v.provider == args.provider}
    rows = sorted(books.values(), key=lambda b: (-b.cost, b.name or b.resource))
    burn = sum(b.rate or 0.0 for b in rows if b.running_since is not None)
    unpriced_live = [b for b in rows if b.running_since is not None and b.rate is None]
    total = sum(b.cost for b in rows)
    if args.json:
        print(json.dumps({
            "as_of": now.astimezone(tz).isoformat(timespec="minutes"),
            "resources": [{
                "resource": b.resource, "name": b.name, "provider": b.provider, "kind": b.kind,
                "state": state_of(b),
                "hours": round(b.hours, 2), "usd": round(b.cost, 2), "usd_per_hour_now": b.rate if b.running_since else 0,
                "unpriced_hours": round(b.unpriced_hours, 2), "notes": b.notes,
            } for b in rows],
            "spend_to_date_usd": round(total, 2),
            "burn_usd_per_hour": round(burn, 4),
            "burn_usd_per_day": round(burn * 24, 2),
            "burn_usd_per_30_days": round(burn * 24 * 30, 2),
            "burn_usd_per_730_hours": round(burn * HOURS_PER_MONTH, 2),
            "unpriced_running": [b.name or b.resource for b in unpriced_live],
        }, ensure_ascii=False, indent=1))
        return
    print(f"as of {local(now, tz)} {tz.key}")
    print("name\tprovider\tkind\tstate\thours\tusd\tusd/h now")
    for b in rows:
        state = state_of(b)
        now_rate = (f"{b.rate:.4g}" if b.rate is not None else "?") if b.running_since else "0"
        cost = f"{b.cost:.2f}" + (f" +{b.unpriced_hours:.1f}h unpriced" if b.unpriced_hours else "")
        print(f"{b.name or b.resource}\t{b.provider}\t{b.kind}\t{state}\t{b.hours:.1f}\t{cost}\t{now_rate}")
    print(f"spend to date: ${total:,.2f}")
    print(f"burn now: ${burn:,.2f}/h, ${burn * 24:,.2f}/day, ${burn * 24 * 30:,.0f}/30 days, ${burn * HOURS_PER_MONTH:,.0f}/730 h")
    if unpriced_live:
        print("running without a rate (excluded from burn): " + ", ".join(b.name or b.resource for b in unpriced_live))
    for b in rows:
        for note in b.notes:
            print(f"note {b.name or b.resource}: {note}")


# ---------------------------------------------------------------- hosts


def probe_host(host: dict[str, Any], timeout: int) -> dict[str, Any]:
    alias = host["ssh"]
    remote = (
        f"nvidia-smi --query-gpu={GPU_QUERY} --format=csv,noheader,nounits && echo '--apps' && "
        "nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits; "
        "echo '--who'; who | awk '{print $1}' | sort -u | tr '\\n' ' '"
    )
    command = ["ssh", "-o", "BatchMode=yes", "-o", f"ConnectTimeout={timeout}", alias, remote]
    try:
        done = subprocess.run(command, capture_output=True, text=True, timeout=timeout * 3)
    except subprocess.TimeoutExpired:
        return {"host": host, "error": "timed out"}
    if done.returncode != 0 and "--apps" not in done.stdout:
        last = (done.stderr.strip().splitlines() or ["no output"])[-1]
        return {"host": host, "error": last[:160]}
    gpus, apps, who, part = [], 0, "", "gpu"
    for line in done.stdout.splitlines():
        if line == "--apps":
            part = "apps"
        elif line == "--who":
            part = "who"
        elif part == "gpu" and line.strip():
            index, name, used, total, util = [c.strip() for c in line.split(",")]
            gpus.append({"index": index, "name": name, "used_mib": used, "total_mib": total, "util": util})
        elif part == "apps" and line.strip():
            apps += 1
        elif part == "who":
            who = line.strip()
    return {"host": host, "gpus": gpus, "processes": apps, "logged_in": who}


def number(text: str) -> float | None:
    try:
        return float(text)
    except (TypeError, ValueError):
        return None


def cmd_hosts(args: argparse.Namespace, profile: dict[str, Any]) -> None:
    hosts = [h for h in profile.get("hosts", []) if h.get("ssh") and (not args.only or h.get("name") in args.only)]
    if not hosts:
        die("no hosts with an ssh alias in the profile")
    tz = zone(profile)
    with cf.ThreadPoolExecutor(max_workers=min(16, len(hosts))) as pool:
        results = list(pool.map(lambda h: probe_host(h, args.timeout), hosts))
    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=1, default=str))
        return
    print(f"as of {local(dt.datetime.now(dt.timezone.utc), tz)} {tz.key}")
    print("host\tgpus\tbusy\tused/total GiB\tprocs\tlogged in\tnote")
    for result in results:
        host = result["host"]
        label = host.get("name", host["ssh"])
        if "error" in result:
            print(f"{label}\t-\t-\t-\t-\t-\tunreachable: {result['error']}")
            continue
        gpus = result["gpus"]
        kinds = sorted({g["name"] for g in gpus})
        # Unified-memory parts such as GB10 report memory as [N/A]; fall back to the process count.
        known = [g for g in gpus if number(g["used_mib"]) is not None]
        busy = sum(1 for g in gpus if (number(g["used_mib"]) or 0) > 1024 or (number(g["util"]) or 0) > 5)
        if not known and result["processes"]:
            busy = len(gpus)
        used = sum(number(g["used_mib"]) or 0 for g in known) / 1024
        total = sum(number(g["total_mib"]) or 0 for g in known) / 1024
        memory = f"{used:.0f}/{total:.0f}" if known else "n/a"
        expected = host.get("count")
        note = host.get("note", "")
        if expected is not None and expected != len(gpus):
            note = (note + "; " if note else "") + f"profile says {expected} GPUs, saw {len(gpus)}"
        print(f"{label}\t{len(gpus)}x {' + '.join(kinds)}\t{busy}/{len(gpus)}\t{memory}\t"
              f"{result['processes']}\t{result['logged_in']}\t{note}")


# ---------------------------------------------------------------- tokens


def load_model_prices(path: Path) -> dict[str, tuple[float, float, float]]:
    """Model id -> USD per token (input, cached input, output), from an OpenAI-style /v1/models?verbose=true body."""
    data = json.loads(path.read_text())
    models = data.get("data", data) if isinstance(data, dict) else data
    prices: dict[str, tuple[float, float, float]] = {}
    for model in models:
        pricing = model.get("pricing") or {}
        try:
            prompt = float(pricing["prompt"])
            cache_price = pricing.get("input_cache_read")
            cached = prompt if cache_price is None or cache_price == "" else float(cache_price)
            prices[model["id"]] = (prompt, cached, float(pricing["completion"]))
        except (KeyError, TypeError, ValueError):
            continue
    return prices


def cmd_tokens(args: argparse.Namespace, profile: dict[str, Any]) -> None:
    prices = load_model_prices(Path(args.models))
    aliases = (profile.get("token_factory") or {}).get("aliases", {})
    totals: dict[tuple[str, str], list[float]] = defaultdict(lambda: [0, 0, 0, 0, 0.0])
    unknown: dict[str, int] = defaultdict(int)
    for path in args.usage:
        text = sys.stdin.read() if path == "-" else Path(path).read_text()
        for number, line in enumerate(text.splitlines(), 1):
            if not line.strip():
                continue
            row = json.loads(line)
            model = aliases.get(row["model"], row["model"])
            cached = int(row.get("cached_input_tokens", 0))
            uncached = int(row.get("input_tokens", 0)) - (cached if row.get("input_includes_cached") else 0)
            output = int(row.get("output_tokens", 0))
            key = (model, row.get("source", "stdin" if path == "-" else Path(path).stem) if args.by_source else "")
            bucket = totals[key]
            bucket[0] += 1
            bucket[1] += uncached
            bucket[2] += cached
            bucket[3] += output
            if model in prices:
                p_in, p_cached, p_out = prices[model]
                bucket[4] += uncached * p_in + cached * p_cached + output * p_out
            else:
                unknown[model] += 1
    print("model\tsource\tcalls\tinput\tcached input\toutput\tusd")
    for (model, source), (calls, inp, cached, out, usd) in sorted(totals.items(), key=lambda kv: -kv[1][4]):
        priced = f"{usd:.2f}" if model in prices else "?"
        print(f"{model}\t{source}\t{calls}\t{inp}\t{cached}\t{out}\t{priced}")
    print(f"total priced: ${sum(v[4] for v in totals.values()):,.2f}")
    if unknown:
        print("no catalog price (excluded): " + ", ".join(f"{m} ({n} calls)" for m, n in unknown.items()))


# ---------------------------------------------------------------- main


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--profile", type=Path, help=f"profile TOML (default {DEFAULT_PROFILE})")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("profile", help="print the profile")
    p.add_argument("--check", action="store_true", help="also check tools, files, and SSH aliases")

    p = sub.add_parser("log", help="append one event to the event log")
    p.add_argument("action", choices=ACTIONS)
    p.add_argument("--provider", required=True)
    p.add_argument("--resource", required=True, help="provider resource id")
    p.add_argument("--name")
    p.add_argument("--kind", choices=("compute", "storage"))
    p.add_argument("--reason")
    p.add_argument("--usd-per-hour", type=float, help="price read at this start or create")
    p.add_argument("--by", help="who acted: a person, session, or automation")
    p.add_argument("--time", help="ISO time with offset; default now")

    p = sub.add_parser("events", help="print events in local time")
    p.add_argument("files", nargs="*")
    p.add_argument("--since")
    p.add_argument("--provider")

    p = sub.add_parser("runtime", help="bill events into hours, cost, and burn")
    p.add_argument("files", nargs="*", help="event files (default: the profile's event log)")
    p.add_argument("--rates", help="JSON {resource id: {usd_per_hour, kind}} for resources without a logged rate")
    p.add_argument("--now", help="bill up to this ISO time instead of now")
    p.add_argument("--provider")
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("hosts", help="GPU use on the profile's hosts over SSH")
    p.add_argument("--only", nargs="*", help="host names from the profile")
    p.add_argument("--timeout", type=int, default=8)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("tokens", help="price token usage records")
    p.add_argument("usage", nargs="+", help="JSONL files or - for stdin: model, input_tokens, cached_input_tokens, output_tokens[, source]")
    p.add_argument("--models", required=True, help="saved /v1/models?verbose=true response")
    p.add_argument("--by-source", action="store_true")

    args = parser.parse_args()
    profile = load_profile(args.profile)
    handlers = {"profile": cmd_profile, "log": cmd_log, "events": cmd_events, "runtime": cmd_runtime,
                "hosts": cmd_hosts, "tokens": cmd_tokens}
    handlers[args.command](args, profile)


if __name__ == "__main__":
    main()
