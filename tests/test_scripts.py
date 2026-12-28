"""Run from the skill folder: python3 -m unittest discover tests"""
import contextlib
import csv
import datetime as dt
import io
import json
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import experience  # noqa: E402
import job_log  # noqa: E402
import scan_runs  # noqa: E402
import seen_jobs  # noqa: E402

ID = "00000000-0000-0000-0000-00000000000"


def run(module, *args):
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
        code = module.main(list(args))
    return code, out.getvalue()


class JobKey(unittest.TestCase):
    def test_job_id_in_the_query_is_kept(self):
        for a, b in (("acme.com/careers?ashby_jid=" + ID + "1", "acme.com/careers?ashby_jid=" + ID + "2"),
                     ("indeed.com/viewjob?jk=aaa", "indeed.com/viewjob?jk=bbb"),
                     ("acme.bamboohr.com/jobs/view.php?id=10", "acme.bamboohr.com/jobs/view.php?id=11"),
                     ("news.ycombinator.com/item?id=1", "news.ycombinator.com/item?id=2"),
                     ("acme.com/jobs?gh_jid=1", "acme.com/jobs?gh_jid=2")):
            self.assertNotEqual(job_log.job_key(a), job_log.job_key(b))

    def test_same_job_written_in_different_ways(self):
        for a, b in (("https://boards.greenhouse.io/acme/jobs/123?utm_source=x", "https://job-boards.greenhouse.io/acme/jobs/123"),
                     ("https://acme.com/careers?gh_jid=123&gh_src=abc", "https://boards.greenhouse.io/acme/jobs/123/"),
                     ("https://jobs.ashbyhq.com/acme/" + ID + "1/application", "https://acme.com/careers?ashby_jid=" + ID + "1"),
                     ("https://www.linkedin.com/jobs/view/backend-engineer-at-acme-4012345678?trackingId=z",
                      "https://br.linkedin.com/jobs/view/4012345678/"),
                     ("https://jobs.lever.co/acme/" + ID + "1/apply?lever-source=LinkedIn", "jobs.lever.co/acme/" + ID + "1")):
            self.assertEqual(job_log.job_key(a), job_log.job_key(b))


class Files(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.log, self.seen, self.runs, self.jobs = (os.path.join(folder.name, "logs", n) for n in
                                                     ("log.csv", "seen.jsonl", "runs.jsonl", "jobs.jsonl"))

    def check(self, company, title, url=""):
        return run(job_log, "check", "--log", self.log, "--company", company, "--title", title, "--url", url)[0]

    def add(self, company, title, url="", *more):
        return run(job_log, "add", "--log", self.log, "--company", company, "--title", title, "--url", url, *more)[0]


class Log(Files):
    def test_verdicts(self):
        self.assertEqual(self.check("Acme", "Backend Engineer"), 0)
        self.assertEqual(self.add("Acme Inc.", "Senior Back-End Engineer (Remote)", "https://acme.com/careers?ashby_jid=" + ID + "1"), 0)
        self.assertEqual(self.check("ACME", "Sr. Backend Engineer"), 1)                      # same company and title
        self.assertEqual(self.check("Acme", "Backend Engineer"), 3)                          # similar title
        self.assertEqual(self.check("Acme Health", "Senior Backend Engineer"), 3)            # similar company
        self.assertEqual(self.check("Acme", "Data Analyst", "https://acme.com/careers?ashby_jid=" + ID + "2"), 0)
        self.assertEqual(self.check("Other", "Any", "https://jobs.ashbyhq.com/acme/" + ID + "1"), 1)

    def test_a_shared_careers_page_does_not_block_another_job(self):
        self.add("Acme", "Backend Engineer", "https://acme.com/careers")
        self.assertEqual(self.check("Acme", "Data Analyst", "https://acme.com/careers"), 3)

    def test_requisition_codes_decide(self):
        self.add("Acme", "Python Developer 1049")
        self.assertEqual(self.check("Acme", "Python Developer 1053"), 0)

    def test_add_refuses_a_duplicate_and_fills_the_follow_up(self):
        self.add("Acme", "Backend Engineer", "", "--date", "2026-01-08", "--notes", 'said "yes", twice')
        self.assertEqual(self.add("Acme", "Backend Engineer"), 1)
        self.assertEqual(self.add("Beta", "Backend Engineer", "", "--status", "skipped", "--date", "2026-01-08"), 0)
        rows = job_log.load(self.log)
        self.assertEqual([r["followup_date"] for r in rows], ["2026-01-13", ""])  # Thursday + 3 business days
        self.assertEqual(rows[0]["notes"], 'said "yes", twice')

    def test_template_has_the_same_columns(self):
        with open(os.path.join(ROOT, "templates", "applications-log.example.csv"), encoding="utf-8", newline="") as f:
            self.assertEqual(next(csv.reader(f)), job_log.COLUMNS)

    def test_appends_after_a_file_without_a_final_newline(self):
        self.add("Acme", "Backend Engineer")
        with open(self.log, "rb+") as f:
            f.seek(-1, os.SEEK_END)
            f.truncate()
        self.add("Beta", "Backend Engineer")
        self.assertEqual([r["company"] for r in job_log.load(self.log)], ["Acme", "Beta"])


class Seen(Files):
    def filter(self, *jobs):
        os.makedirs(os.path.dirname(self.jobs), exist_ok=True)
        with open(self.jobs, "w", encoding="utf-8") as f:
            f.writelines(json.dumps(j) + "\n" for j in jobs)
        out = run(seen_jobs, "filter", "--in", self.jobs, "--seen", self.seen, "--log", self.log)[1]
        return [(j["company"], j["seen"]) for j in map(json.loads, out.splitlines())]

    def verdict(self, job, verdict):
        run(seen_jobs, "verdict", "--seen", self.seen, "--url", job["url"], "--company", job["company"],
            "--title", job["title"], "--verdict", verdict, "--reason", "test")

    def pending(self):
        out = run(seen_jobs, "pending", "--seen", self.seen, "--log", self.log)[1]
        return [json.loads(line)["company"] for line in out.splitlines()]

    def test_a_good_job_stays_until_it_is_decided(self):
        a, b, c = ({"source": "x", "company": n, "title": "Backend Engineer", "url": f"https://x.com/jobs/100{i}"}
                   for i, n in enumerate(("Alpha", "Beta", "Gamma")))
        self.assertEqual(self.filter(a, b, c, a), [("Alpha", "new"), ("Beta", "new"), ("Gamma", "new")])
        self.verdict(a, "GO_WITH_CAVEATS")
        self.verdict(b, "NO_GO")
        self.verdict(c, "GO")
        self.assertEqual(self.pending(), ["Gamma", "Alpha"])
        self.assertEqual(self.filter(a, b, c), [("Alpha", "still_open"), ("Gamma", "still_open")])
        self.add("Gamma", "Backend Engineer", c["url"])
        self.add("Alpha", "Backend Engineer", a["url"], "--status", "skipped")
        self.assertEqual(self.pending(), [])
        self.assertEqual(self.filter(a, b, c), [])

    def test_damaged_file_is_never_rewritten(self):
        os.makedirs(os.path.dirname(self.seen))
        with open(self.seen, "w", encoding="utf-8") as f:
            f.write("{broken\n")
        with self.assertRaises(SystemExit):
            self.pending()
        with open(self.seen, encoding="utf-8") as f:
            self.assertEqual(f.read(), "{broken\n")


class Runs(Files):
    def add_run(self, source, status, *more):
        return run(scan_runs, "add", "--runs", self.runs, "--run", "r1", "--source", source, "--status", status, *more)[0]

    def test_missing_source_is_reported(self):
        self.add_run("a", "ok", "--read", "5", "--started-at", "2026-01-05T09:00:00+00:00")
        self.add_run("b", "error", "--error", "HTTP 429")
        code, out = run(scan_runs, "report", "--runs", self.runs, "--run", "r1", "--expected", "a,b,c")
        self.assertEqual(code, 1)
        self.assertIn("c: NOT CHECKED", out)
        self.add_run("b", "ok")
        self.assertEqual(run(scan_runs, "report", "--runs", self.runs, "--run", "r1", "--expected", "a,b")[0], 0)
        self.assertIn("2026-01-05T09:00:00", run(scan_runs, "last-ok", "--runs", self.runs, "--source", "a")[1])


class Experience(unittest.TestCase):
    def total(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = experience.main(list(args), today=dt.date(2026, 1, 15))
        return code, out.getvalue()

    def test_overlaps_count_once_and_gaps_are_shown(self):
        code, out = self.total("A=2021-01:2021-12", "B=2021-12:2022-06", "C=2022-09:2022-09")
        self.assertEqual(code, 0)
        self.assertIn("gap: 2 months (2022-07 to 2022-08)", out)
        self.assertIn("total: 1 year 7 months", out)

    def test_claim_above_the_dates(self):
        self.assertEqual(self.total("A=2022-01:present", "--claimed", "5")[0], 1)  # 4 years 1 month
        self.assertEqual(self.total("A=2022-01:present", "--claimed", "4")[0], 0)

    def test_bad_dates_are_refused(self):
        for text in ("A=2022-13:2023-01", "A=2023-01:2022-01", "A=2022"):
            with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
                self.total(text)


class Dates(unittest.TestCase):
    def test_follow_up_never_lands_on_a_weekend(self):
        for n in range(14):
            day = job_log.business_days_after(dt.date(2026, 1, 1) + dt.timedelta(days=n), 3)
            self.assertLess(day.weekday(), 5)


if __name__ == "__main__":
    unittest.main()
