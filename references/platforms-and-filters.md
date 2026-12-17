# Platforms, search strategy and filters

The sources below are the ones used in the reference workflow. Enable or disable each one in
`candidate-profile.yaml` > `sources`. Public APIs and feeds are preferred over logged-in
browsing because they are faster and safer for the account.

## 1. Sources

### Remote job aggregators (public APIs / feeds)

| Source | How to read | Notes |
|---|---|---|
| Remotive | `https://remotive.com/api/remote-jobs?category=software-dev` (also `devops`) | Check `candidate_required_location` |
| RemoteOK | `https://remoteok.com/api` | First array element is metadata; use `epoch`, `location` |
| Himalayas | `https://himalayas.app/jobs/api?limit=20&offset=N` | Page until older than the window; `locationRestrictions` |
| Jobicy | `https://jobicy.com/api/v2/remote-jobs?count=100&industry=dev` | `jobGeo` |
| We Work Remotely | RSS per category, e.g. `https://weworkremotely.com/categories/remote-full-stack-programming-jobs.rss` | `region` |
| Regional remote boards (e.g. Remotar for Brazil) | Public JSON API or search pages | Good for local remote and CLT/contractor roles |

Typical window: postings from the last 72 h; prioritize the last 24 h.

### LinkedIn Jobs (public guest search)

- Endpoint: `https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search?`
  with `keywords`, `location`, `f_TPR` (e.g. `r86400` = last 24 h, `r10800` = last 3 h),
  `f_WT` (1 on-site, 2 remote, 3 hybrid), `start`.
- Run one query per target keyword (role titles + main stack), with pauses between requests
  (10-20 s). On HTTP 429, back off and mark the source partial.
- Open the job detail page for survivors to read location, requirements and applicant count.

### Direct ATS boards

Many companies post only on their ATS. Search the web for fresh postings with queries like:

```
site:jobs.ashbyhq.com "<role>" remote <region>
site:job-boards.greenhouse.io "<stack>" remote
site:jobs.lever.co "<role>" <region>
site:apply.workable.com "<role>" remote
site:*.teamtailor.com "<role>" remote
```

ATS seen in the workflow: Ashby, Greenhouse (incl. EU host), Lever, Workable, Teamtailor,
Breezy HR, Recruitee, BambooHR, Zoho Recruit, iCIMS, and regional ATS such as Gupy, InHire,
Sólides, careers-page.com.

Public ATS APIs (useful for a watchlist of target companies):
- Greenhouse: `https://boards-api.greenhouse.io/v1/boards/<company>/jobs`
- Lever: `https://api.lever.co/v0/postings/<company>?mode=json`
- Ashby: `https://api.ashbyhq.com/posting-api/job-board/<company>`

### Target-company watchlist ("fixed targets")

Keep a list of companies that fit well and re-check their careers pages each run; compare
against the previous snapshot and only triage changes.

### Hacker News

- Monthly "Ask HN: Who is hiring?" (and "Who wants to be hired?"). Firebase API for items,
  Algolia API to find the thread. See routine 6 in the playbook.

### Other boards

- Wellfound, Working Nomads, Indeed, regional boards (InfoJobs, Catho, BNE...), and
  vetting/marketplace platforms (which often start with an assessment or AI screening call).
  Use web search if no API is available.
- LinkedIn **Posts** search (`latam + <role>`, `hiring <role> remote`) finds recruiter posts
  with openings that never reach job boards.

## 2. Search strategy

1. Build keyword list from the profile: target role titles + main languages/frameworks
   (e.g. `backend engineer`, `full stack`, `python`, `react typescript`).
2. Scan aggregators for the window, then LinkedIn guest search, then ATS web search, then
   the watchlist, then HN if in the monthly window.
3. Pre-filter by keyword match in title + first part of the description.
4. Normalize and deduplicate within the run (company + title).
5. Apply location and seniority pre-filters, then dedup against logs.
6. Read full postings for the remaining jobs and apply all hard filters.
7. Rank: freshness (< 24 h first), stack fit, salary shown, direct ATS vs aggregator.
8. Save raw results and triage notes in `runs/<date>_<time>/`.

## 3. Hard filters

A job must pass **all** hard filters. Configure values in the profile.

| Filter | Rule |
|---|---|
| Eligibility / location | Accept if remote and open to the user's country/region (e.g. "Worldwide", "Anywhere", "LATAM", "Americas", the user's country). Reject "US only", "EU only", or other single-country restrictions that exclude the user. |
| Work mode | Remote by default; on-site/hybrid only if the profile allows it for the user's city. |
| Seniority | Reject levels below or above the user's range (e.g. intern, junior; or staff/principal/lead if not targeted). Reject when required years are well above the user's experience (e.g. "8+ years" for someone with 5). |
| Stack | The core required stack must overlap the user's real stack. Reject when a mandatory main technology is one the user does not work with. |
| Language | Reject if a required language is one the user does not speak at the required level. |
| Salary floor | If salary is shown and is below the configured floor, skip or flag. |
| Contract type | Only contract types the user accepts (employee, contractor, local employment contract). |
| Process dealbreakers | If `skip_recorded_video_steps: true`, skip jobs whose process requires recorded video/audio answers (one-way video interviews). |
| Timezone overlap | If the profile sets minimum overlap hours, reject jobs requiring more overlap than the user can offer. |
| Former employer / excluded companies | Skip companies in `excluded_companies` unless the user decides otherwise. |
| Scam signals | Skip postings asking for payment, crypto, or to run unknown code before any interview. |

Jobs that fail one soft criterion can go to a "near misses" list with the reason, for the
user to decide.

## 4. Deduplication rules

- Key: normalized `company + title`. Also compare URL and ATS job ID.
- Check `logs/applications-log.csv`, `logs/applied-log.md`, earlier `runs/`, and names of
  tailored resumes already generated.
- Reposts: the same job posted again later, or listed by a recruiting partner/marketplace,
  counts as the same job.
- Same company, different role: not a duplicate, but mention the earlier application.
- When in doubt, list it as "possible duplicate" for the user instead of applying.

## 5. Application answers

Prepare answers only from the profile: years of experience (total and per technology),
English level, location and work authorization, notice period/availability, current
employment status, salary expectation per contract type and currency. Never invent values.
