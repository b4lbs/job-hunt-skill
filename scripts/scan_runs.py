#!/usr/bin/env python3
"""Record what happened to each source in a job search run, so no source is skipped silently.

  scan_runs.py add --run 2026-01-05_0900 --source himalayas --status ok|partial|error
                   [--read 100] [--new 12] [--error "HTTP 429"]
  scan_runs.py report --run 2026-01-05_0900 --expected himalayas,remotive,linkedin_jobs_guest
      Prints one line per source. Exit 1 when an expected source is missing, partial or failed.
  scan_runs.py last-ok --source himalayas
      Start of the last complete scan. The next one should cover everything since then.

File: logs/scan-runs.jsonl (--runs).
"""
import argparse
import datetime as dt
import json
import os
import sys


def load(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="command", required=True)
    add, report, last = (sub.add_parser(name) for name in ("add", "report", "last-ok"))
    for s in (add, report, last):
        s.add_argument("--runs", default=os.path.join("logs", "scan-runs.jsonl"))
    for s in (add, report):
        s.add_argument("--run", required=True)
    for s in (add, last):
        s.add_argument("--source", required=True)
    add.add_argument("--status", required=True, choices=("ok", "partial", "error"))
    add.add_argument("--read", type=int, default=0)
    add.add_argument("--new", type=int, default=0)
    add.add_argument("--error", default="")
    add.add_argument("--started-at", type=dt.datetime.fromisoformat, default=None, help="ISO time, default now")
    report.add_argument("--expected", required=True, help="enabled sources, separated by commas")
    a = p.parse_args(argv)

    if a.command == "add":
        if a.status != "ok" and not a.error:
            p.error("--error is required when the status is partial or error")
        started = (a.started_at or dt.datetime.now()).astimezone(dt.timezone.utc)
        os.makedirs(os.path.dirname(os.path.abspath(a.runs)), exist_ok=True)
        with open(a.runs, "a", encoding="utf-8") as f:
            f.write(json.dumps({"run": a.run, "source": a.source, "started_at": started.isoformat(timespec="seconds"),
                                "status": a.status, "read": a.read, "new": a.new, "error": a.error}, ensure_ascii=False) + "\n")
        return 0

    rows = load(a.runs)
    if a.command == "last-ok":
        done = [r["started_at"] for r in rows if r["source"] == a.source and r["status"] == "ok"]
        print(max(done, default="never"))
        return 0

    latest = {r["source"]: r for r in rows if r["run"] == a.run}  # a retry replaces the earlier attempt
    problems = 0
    for source in dict.fromkeys([s.strip() for s in a.expected.split(",") if s.strip()] + list(latest)):
        r = latest.get(source, {"status": "NOT CHECKED", "read": 0, "new": 0, "error": ""})
        problems += r["status"] != "ok"
        print(f"{source}: {r['status']}, read {r['read']}, new {r['new']}" + (f" ({r['error']})" if r["error"] else ""))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
