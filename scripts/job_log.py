#!/usr/bin/env python3
"""Check and record job applications in one CSV (see templates/applications-log.example.csv).

  job_log.py check --company C --title T [--url U]
      NEW (exit 0), DUPLICATE (exit 1) or POSSIBLE_DUPLICATE (exit 3), with the matching row.
  job_log.py add --company C --title T [--url U] [--status applied|skipped] [...]
      Appends one row. For an application it also fills followup_date.

DUPLICATE is the same job link or ATS job ID, or the same company with the same title.
POSSIBLE_DUPLICATE is a similar title or company name: read both postings, then decide.
Default log: logs/applications-log.csv in the current folder. Change it with --log.
"""
import argparse
import csv
import datetime as dt
import json
import os
import re
import sys
import unicodedata
from urllib.parse import parse_qsl, urlencode, urlsplit

DEFAULT_LOG = os.path.join("logs", "applications-log.csv")
COLUMNS = ["date_applied", "company", "role", "url", "source", "ats", "location_eligibility", "contract_type",
           "salary_shown", "resume_file", "status", "status_date", "contact_name", "contact_url",
           "outreach_status", "followup_date", "notes"]
NEW, DUPLICATE, POSSIBLE = "NEW", "DUPLICATE", "POSSIBLE_DUPLICATE"
EXIT = {NEW: 0, DUPLICATE: 1, POSSIBLE: 3}

UUID = r"[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}"
# Only parameters known to be tracking are dropped. Many career pages carry the job ID in the
# query (?ashby_jid=, ?jk=, ?id=), so dropping unknown ones would merge different jobs.
TRACKING = re.compile(r"utm_\w+|gh_src|refid|trackingid|trk\w*|fbclid|gclid|msclkid|_gl|_ga|mc_[ce]id|"
                      r"ref|referrer|referer|source|src|lever-(?:source|origin)\S*|originalsubdomain|ebp|recommendedflavor", re.I)
FORM_PAGES = ("/applications/new", "/application", "/apply", "/confirmation", "/thanks")
COMPANY_NOISE = {"inc", "llc", "ltd", "ltda", "sa", "co", "corp", "company", "gmbh", "plc"}
TITLE_NOISE = {"the", "a", "an", "and", "or", "of", "for", "with", "in", "e", "de", "job", "remote", "remoto",
               "latam", "fully", "contract", "contractor"}


def plain(text):
    text = unicodedata.normalize("NFKD", text or "")
    return "".join(c for c in text if not unicodedata.combining(c)).lower()


def job_key(url):
    """One key per job: the ATS job ID when the link shows it, else the link without tracking."""
    url = (url or "").strip()
    if not url:
        return ""
    parts = urlsplit(url if "://" in url else "https://" + url)
    host = re.sub(r"^www\.", "", (parts.hostname or "").lower())
    path = parts.path.rstrip("/").lower()
    query = {k.lower(): v.lower() for k, v in parse_qsl(parts.query)}
    for form in FORM_PAGES:
        path = path.removesuffix(form)
    if query.get("gh_jid", "").isdigit():
        return "greenhouse:" + query["gh_jid"]
    if host.endswith("greenhouse.io") and (m := re.search(r"/jobs/(\d+)", path)):
        return "greenhouse:" + m[1]
    if re.fullmatch(UUID, query.get("ashby_jid", "")):
        return "ashby:" + query["ashby_jid"]
    if host == "jobs.ashbyhq.com" and (m := re.search(UUID, path)):
        return "ashby:" + m[0]
    if host.endswith("linkedin.com"):
        if m := re.search(r"/jobs/view/(?:.*-)?(\d{6,})$", path):
            return "linkedin:" + m[1]
        if query.get("currentjobid", "").isdigit():
            return "linkedin:" + query["currentjobid"]
    kept = sorted((k, v) for k, v in query.items() if not TRACKING.fullmatch(k))
    return host + path + ("?" + urlencode(kept) if kept else "")


def names_one_job(key):
    """False for a general page such as acme.com/careers, which many jobs can share."""
    return bool(re.search(r"\d{3,}|" + UUID + r"|[?&]\w+=", key) or re.match(r"(?:greenhouse|ashby|linkedin):", key)
                or key.count("/") >= 3)


def company_words(name):
    name = re.sub(r"\(.*?\)", " ", plain(name))
    return [w for w in re.findall(r"[a-z0-9]+", name) if w not in COMPANY_NOISE]


def title_words(title):
    title = re.sub(r"\b(full|back|front)[\s-]+(stack|end)\b", r"\1\2", plain(title))
    title = re.sub(r"\bsr\b\.?", "senior", title)
    return {w for w in (x.strip(".") for x in re.findall(r"[a-z0-9#+.]+", title)) if w and w not in TITLE_NOISE}


def compare(company, title, url, row):
    """DUPLICATE, POSSIBLE_DUPLICATE or None for one logged row."""
    here, there = title_words(title), title_words(row.get("role"))
    codes = [{w for w in words if w.isdigit() and len(w) >= 3} for words in (here, there)]
    other_opening = bool(codes[0] and codes[1] and not codes[0] & codes[1])  # requisition numbers differ
    key = job_key(url)
    if key and key == job_key(row.get("url")):
        return DUPLICATE if names_one_job(key) or here == there else POSSIBLE
    a, b = company_words(company), company_words(row.get("company"))
    if not a or not b or not here or not there or other_opening:
        return None
    same_company = a == b
    size = min(len(a), len(b))
    if not same_company and not (a[:size] == b[:size] and len(a[0]) >= 3):
        return None
    if here == there:
        return DUPLICATE if same_company else POSSIBLE
    shared = len(here & there)
    contained = shared == min(len(here), len(there)) and len(here | there) - shared <= 2
    return POSSIBLE if contained or shared / len(here | there) >= 0.75 else None


def load(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if rows and not {"company", "role", "url", "status"} <= rows[0].keys():
        raise SystemExit(f"{path}: expected the columns of templates/applications-log.example.csv")
    return rows


def find(rows, company, title, url=""):
    """(verdict, row). A certain match wins over a possible one."""
    possible = None
    for row in rows:
        verdict = compare(company, title, url, row)
        if verdict == DUPLICATE:
            return verdict, row
        possible = possible or (verdict and row)
    return (POSSIBLE, possible) if possible else (NEW, None)


def business_days_after(day, count):
    while count > 0:
        day += dt.timedelta(days=1)
        count -= day.weekday() < 5
    return day


def append(path, row):
    exists = os.path.exists(path) and os.path.getsize(path) > 0
    columns = COLUMNS
    if exists:
        with open(path, encoding="utf-8-sig", newline="") as f:
            columns = next(csv.reader(f))
        with open(path, "rb") as f:
            f.seek(-1, os.SEEK_END)
            ends_line = f.read(1) == b"\n"
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "a", encoding="utf-8", newline="") as f:
        if exists and not ends_line:
            f.write("\n")
        out = csv.DictWriter(f, columns, extrasaction="ignore", lineterminator="\n")
        if not exists:
            out.writeheader()
        out.writerow(row)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="command", required=True)
    for name in ("check", "add"):
        s = sub.add_parser(name)
        s.add_argument("--log", default=DEFAULT_LOG)
        s.add_argument("--company", required=True)
        s.add_argument("--title", required=True)
        s.add_argument("--url", default="")
    for column in ("source", "ats", "location_eligibility", "contract_type", "salary_shown", "resume_file", "notes"):
        s.add_argument("--" + column.replace("_", "-"), default="")
    s.add_argument("--status", default="applied", choices=("applied", "skipped"))
    s.add_argument("--date", type=dt.date.fromisoformat, default=None, help="YYYY-MM-DD, default today")
    s.add_argument("--followup-business-days", type=int, default=3)
    s.add_argument("--force", action="store_true", help="add even when it looks like a duplicate you already checked")
    a = p.parse_args(argv)

    verdict, row = find(load(a.log), a.company, a.title, a.url)
    match = " " + json.dumps({k: v for k, v in row.items() if k and v}, ensure_ascii=False) if row else ""
    if a.command == "check" or verdict != NEW and not a.force:
        print(verdict + match)
        if a.command == "add":
            print("Not added. Use --force if this is a different job.")
        return EXIT[verdict]
    day = a.date or dt.date.today()
    new = {k: v for k, v in vars(a).items() if k in COLUMNS}
    new.update(date_applied=day.isoformat(), role=a.title, status_date=day.isoformat())
    if a.status == "applied":
        new["followup_date"] = business_days_after(day, a.followup_business_days).isoformat()
    append(a.log, new)
    print("ADDED " + json.dumps({k: v for k, v in new.items() if v}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
