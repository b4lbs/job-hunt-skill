#!/usr/bin/env python3
"""Remember every job already seen, without losing good ones that were not acted on.

  seen_jobs.py filter --in runs/<run>/jobs.jsonl
      Reads one JSON object per line (source, company, title, url, and any other field) and prints
      the lines that still need work: new jobs, and earlier ones without a final decision.
  seen_jobs.py verdict --url U --company C --title T --verdict GO|GO_WITH_CAVEATS|NO_GO [--reason R ...]
  seen_jobs.py pending [--max-age-days 14]
      Lists jobs with no final decision. A job leaves the list when it is NO_GO or when it is in
      the applications log as applied or skipped.

Files: logs/seen-jobs.jsonl (--seen) and logs/applications-log.csv (--log).
"""
import argparse
import datetime as dt
import json
import os
import sys

import job_log

VERDICTS = ("GO", "GO_WITH_CAVEATS", "NO_GO")


def key_of(job):
    """The job link when it points at one job, else company + title."""
    key = job_log.job_key(job.get("url"))
    if key and job_log.names_one_job(key):
        return key
    return " ".join(job_log.company_words(job.get("company"))) + "|" + " ".join(sorted(job_log.title_words(job.get("title"))))


def load(path):
    seen = {}
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            for n, line in enumerate(f, 1):
                if line.strip():
                    try:
                        job = json.loads(line)
                        seen[job["key"]] = job
                    except (ValueError, KeyError, TypeError) as e:
                        # Skipping a damaged line would delete it on the next save.
                        raise SystemExit(f"{path}:{n}: damaged line, fix it first ({type(e).__name__}: {e})")
    return seen


def save(path, seen):
    """Readers see the old file or the new one, never half of it."""
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    tmp = f"{path}.{os.getpid()}.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.writelines(json.dumps(job, ensure_ascii=False) + "\n" for job in seen.values())
    os.replace(tmp, path)


def read_jobs(path):
    jobs = []
    with open(path, encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            if not line.strip():
                continue
            try:
                job = json.loads(line)
            except ValueError as e:
                raise SystemExit(f"{path}:{n}: invalid JSON: {e}")
            if not (isinstance(job, dict) and job.get("company") and job.get("title") and job.get("url")):
                raise SystemExit(f"{path}:{n}: company, title and url are required")
            jobs.append(job)
    return jobs


def is_open(job, log):
    if job.get("verdict") == "NO_GO":
        return False
    return job_log.find(log, job["company"], job["title"], job["url"])[0] != job_log.DUPLICATE


def record(seen, job, now):
    """The stored entry for a job, created on first sight."""
    entry = seen.setdefault(key_of(job), {"key": key_of(job), "first_seen": now, "verdict": "", "reasons": []})
    entry.update({k: job[k] for k in ("source", "company", "title", "url") if job.get(k)}, last_seen=now)
    return entry


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="command", required=True)
    f, v, w = (sub.add_parser(name) for name in ("filter", "verdict", "pending"))
    for s in (f, v, w):
        s.add_argument("--seen", default=os.path.join("logs", "seen-jobs.jsonl"))
        s.add_argument("--log", default=job_log.DEFAULT_LOG)
    f.add_argument("--in", dest="infile", required=True)
    for name in ("url", "company", "title"):
        v.add_argument("--" + name, required=True)
    v.add_argument("--verdict", required=True, choices=VERDICTS)
    v.add_argument("--reason", action="append", default=[])
    w.add_argument("--max-age-days", type=int, default=14)
    a = p.parse_args(argv)

    seen, now = load(a.seen), dt.datetime.now(dt.timezone.utc)
    stamp = now.isoformat(timespec="seconds")
    if a.command == "verdict":
        record(seen, vars(a), stamp).update(verdict=a.verdict, reasons=a.reason)
        save(a.seen, seen)
        return 0

    log = job_log.load(a.log)
    if a.command == "filter":
        counts = dict.fromkeys(("read", "new", "still_open", "done", "repeated_in_run"), 0)
        in_run = set()
        for job in read_jobs(a.infile):
            counts["read"] += 1
            key = key_of(job)
            if key in in_run:
                counts["repeated_in_run"] += 1
                continue
            in_run.add(key)
            first_time = key not in seen
            entry = record(seen, job, stamp)
            if not is_open(entry, log):
                counts["done"] += 1
                continue
            counts["new" if first_time else "still_open"] += 1
            print(json.dumps({**job, "seen": "new" if first_time else "still_open", "verdict": entry["verdict"]}, ensure_ascii=False))
        save(a.seen, seen)
        print(" ".join(f"{k}={n}" for k, n in counts.items()), file=sys.stderr)
        return 0

    waiting = [job for job in seen.values() if is_open(job, log)]
    recent = [job for job in waiting if (now - dt.datetime.fromisoformat(job["first_seen"])).days <= a.max_age_days]
    for job in sorted(recent, key=lambda j: (VERDICTS + ("",)).index(j["verdict"])):
        print(json.dumps(job, ensure_ascii=False))
    print(f"pending={len(recent)} older_than_{a.max_age_days}_days={len(waiting) - len(recent)}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
