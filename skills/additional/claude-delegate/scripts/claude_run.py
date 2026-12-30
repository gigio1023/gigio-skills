#!/usr/bin/env python3
"""Start, follow, resume and stop a detached Claude Code run.

  claude_run.py start  --workspace DIR --packet FILE --run-dir NEW_DIR [--account NAME] [options]
  claude_run.py start  --resume-from RUN --packet FILE --run-dir NEW_DIR [options]
  claude_run.py status RUN [--tail N]
  claude_run.py stop   RUN

A run directory holds packet.md, run.json (what was requested), events.jsonl, stderr.log, report.md (the final
response) and exit.json (written once, when Claude Code exits). Python 3.9+, macOS or Linux, no dependencies.
"""

import argparse
import json
import os
import shutil
import signal
import subprocess
import sys
import time
import uuid
from pathlib import Path

# State of the host's own Claude Code session. A child that inherits it can attach to the host or run on its settings.
HOST_VARS = ("CLAUDECODE", "CLAUDE_PID", "CLAUDE_EFFORT", "AI_AGENT")
HOST_PREFIXES = ("CLAUDE_CODE_", "CLAUDE_AGENT_SDK_")
KEEP_PREFIXES = ("CLAUDE_CODE_USE_", "CLAUDE_CODE_SKIP_", "CLAUDE_CODE_OAUTH_TOKEN")
INHERITED = ("workspace", "account", "model", "effort", "permission_mode")


def fail(message):
    sys.exit(f"claude_run: {message}")


def write_json(path, data):
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    temporary.replace(path)


def read_json(path):
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError):
        return None


def events(run):
    """Yield parsed events. The last line of a live run can be incomplete."""
    try:
        with open(run / "events.jsonl", errors="replace") as lines:
            for line in lines:
                try:
                    event = json.loads(line)
                except ValueError:
                    continue
                if isinstance(event, dict):
                    yield event
    except OSError:
        return


def command_of(pid):
    return subprocess.run(["ps", "-ww", "-p", str(pid), "-o", "command="], capture_output=True, text=True).stdout


def state_of(run):
    """DONE, FAILED, RUNNING, DIED or UNKNOWN."""
    pid = (read_json(run / "pid.json") or {}).get("pid")
    # A recycled PID does not carry this run's path. Look at the process before the exit record: a run that
    # finishes between the two checks has already written its record.
    alive = bool(pid) and str(run) in command_of(pid)
    ended = read_json(run / "exit.json")
    if ended:
        return "DONE" if ended["handoff"] == "ready" else "FAILED"
    if alive:
        return "RUNNING"
    return "DIED" if pid else "UNKNOWN"


def open_run(path):
    run = Path(path).expanduser().resolve()
    if not (run / "run.json").is_file():
        fail(f"not a run directory: {run}")
    return run


def start(args):
    packet = Path(args.packet).expanduser()
    if not packet.is_file() or not packet.read_text().strip():
        fail(f"packet is missing or empty: {packet}")
    record = {key: getattr(args, key) for key in INHERITED}
    if args.resume_from:
        source = open_run(args.resume_from)
        state = state_of(source)
        if state in ("RUNNING", "UNKNOWN"):
            fail(f"resume source is {state}: {source}")
        previous = read_json(source / "run.json")
        if args.account and args.account != previous["account"]:
            fail("a conversation belongs to the account that started it; start a new run with a handoff packet instead")
        if args.workspace and str(Path(args.workspace).expanduser().resolve()) != previous["workspace"]:
            fail("a conversation is resumed from the workspace that started it")
        record = {key: record[key] or previous[key] for key in INHERITED}
        record.update(session_id=previous["session_id"], resumed_from=str(source))
    else:
        if not args.workspace:
            fail("--workspace is required")
        record.update(session_id=str(uuid.uuid4()), resumed_from=None)
        record["permission_mode"] = record["permission_mode"] or "bypassPermissions"
    workspace = Path(record["workspace"]).expanduser().resolve()
    if not workspace.is_dir():
        fail(f"workspace does not exist: {workspace}")
    record["workspace"] = str(workspace)

    launcher = ["claude-as", record["account"]] if record["account"] else ["claude"]
    if not shutil.which(launcher[0]):
        fail(f"{launcher[0]} is not on PATH")
    command = [*launcher, "-p", "--output-format", "stream-json", "--verbose"]
    command += ["--resume" if args.resume_from else "--session-id", record["session_id"]]
    command += ["--permission-mode", record["permission_mode"]]
    for key in ("model", "effort"):
        if record[key]:
            command += [f"--{key}", record[key]]
    record.update(command=command, started=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))

    os.umask(0o077)
    run = Path(args.run_dir).expanduser().resolve()
    run.parent.mkdir(parents=True, exist_ok=True)
    try:
        run.mkdir()
    except FileExistsError:
        fail(f"run directory already exists; inspect it with status: {run}")
    shutil.copyfile(packet, run / "packet.md")
    write_json(run / "run.json", record)
    env = {
        name: value
        for name, value in os.environ.items()
        if name.startswith(KEEP_PREFIXES) or not (name in HOST_VARS or name.startswith(HOST_PREFIXES))
    }
    with open(run / "stderr.log", "ab") as log:
        wrapper = subprocess.Popen(
            [sys.executable, os.path.abspath(__file__), "_run", str(run)],
            stdin=subprocess.DEVNULL, stdout=log, stderr=log, env=env, start_new_session=True,
        )
    write_json(run / "pid.json", {"pid": wrapper.pid})
    print(f"run={run}\nsession={record['session_id']}\nstate=launched")


def supervise(args):
    """Runs detached: one Claude Code process, then one exit record."""
    run = Path(args.run)
    record = read_json(run / "run.json")
    stopped = []

    def stop_child(number, frame):
        stopped.append(number)
        # The whole group, as a terminal's Ctrl-C does: a launcher may leave the interrupt to the CLI under it.
        signal.signal(signal.SIGINT, signal.SIG_IGN)
        os.killpg(os.getpgrp(), signal.SIGINT)

    signal.signal(signal.SIGTERM, stop_child)
    signal.signal(signal.SIGINT, stop_child)
    with open(run / "packet.md", "rb") as packet, open(run / "events.jsonl", "xb") as out:
        child = subprocess.Popen(record["command"], cwd=record["workspace"], stdin=packet, stdout=out)
        code = child.wait()
    result = next((e for e in reversed(list(events(run))) if e.get("type") == "result"), {})
    report = result.get("result") or ""
    (run / "report.md").write_text(report)
    ready = code == 0 and not stopped and not result.get("is_error", True) and bool(report.strip())
    write_json(run / "exit.json", {
        "exit": code,
        "handoff": "ready" if ready else "incomplete",
        "stopped": bool(stopped),
        "subtype": result.get("subtype"),
        "cost_usd": result.get("total_cost_usd"),
        "models": sorted(result.get("modelUsage") or {}),
        "permission_denials": len(result.get("permission_denials") or []),
        "finished": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    })


def describe(event):
    message = event.get("message")
    content = message.get("content") if isinstance(message, dict) else None
    if event.get("type") != "assistant" or not isinstance(content, list):
        return
    for block in content:
        if block.get("type") == "text":
            text = block.get("text", "")
        elif block.get("type") == "tool_use":
            text = f"{block.get('name')} {json.dumps(block.get('input'), ensure_ascii=False)}"
        else:
            continue
        text = " ".join("".join(c if c.isprintable() else " " for c in text).split())
        if text:
            yield ("  > " if event.get("parent_tool_use_id") else "> ") + text[:140]


def status(args):
    run = open_run(args.run)
    record = read_json(run / "run.json")
    seen, model = [], None
    for event in events(run):
        if event.get("type") == "system" and event.get("subtype") == "init":
            model = event.get("model")
        seen.extend(describe(event))
    log = run / "events.jsonl"
    print(f"state={state_of(run)}")
    print(f"account={record['account'] or '(claude login)'} session={record['session_id']}")
    print(f"model requested={record['model'] or '(default)'} started={model or '(no event yet)'} effort={record['effort'] or '(default)'}")
    if log.exists():
        print(f"last event {int(time.time() - log.stat().st_mtime)}s ago")
    ended = read_json(run / "exit.json")
    if ended:
        print("exit " + " ".join(f"{key}={value}" for key, value in ended.items()))
        print(f"report={run / 'report.md'}")
    for line in seen[-args.tail:] if args.tail else []:
        print(line)
    errors = run / "stderr.log"
    if state_of(run) in ("FAILED", "DIED") and errors.exists():
        print("".join(errors.read_text(errors="replace").splitlines(True)[-5:]), end="")


def stop(args):
    run = open_run(args.run)
    if state_of(run) != "RUNNING":
        fail(f"nothing to stop: {state_of(run)}")
    os.kill(read_json(run / "pid.json")["pid"], signal.SIGTERM)
    for _ in range(60):
        if state_of(run) != "RUNNING":
            break
        time.sleep(0.5)
    print(f"state={state_of(run)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="name", required=True)
    p = commands.add_parser("start")
    p.add_argument("--workspace")
    p.add_argument("--packet", required=True)
    p.add_argument("--run-dir", required=True)
    p.add_argument("--account", help="run through `claude-as NAME`; default: plain `claude`")
    p.add_argument("--model")
    p.add_argument("--effort")
    p.add_argument("--permission-mode", choices=["bypassPermissions", "auto", "acceptEdits", "dontAsk", "plan"])
    p.add_argument("--resume-from", metavar="RUN")
    p.set_defaults(action=start)
    p = commands.add_parser("status")
    p.add_argument("run")
    p.add_argument("--tail", type=int, default=5)
    p.set_defaults(action=status)
    p = commands.add_parser("stop")
    p.add_argument("run")
    p.set_defaults(action=stop)
    p = commands.add_parser("_run")
    p.add_argument("run")
    p.set_defaults(action=supervise)
    args = parser.parse_args()
    args.action(args)


if __name__ == "__main__":
    main()
