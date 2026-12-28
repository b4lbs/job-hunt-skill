# Platforms, search strategy and filters

The sources below are the ones used in the reference workflow. Enable or disable each one in
`candidate-profile.yaml` > `sources`. Public APIs and feeds are preferred over logged-in
browsing because they are faster and safer for the account.

Every enabled source is part of every run. If one fails, record it with `scan_runs.py add` and
tell the user; do not drop it quietly.

## 1. Sources

### Remote job aggregators (public APIs / feeds)

| Source | How to read | Notes |
|---|---|---|
| Remotive | `https://remotive.com/api/remote-jobs?category=software-dev` (also `devops`) | Check `candidate_required_location` |
| RemoteOK | `https://remoteok.com/api` | First array element is metadata; use `epoch`, `location` |
| Himalayas | `https://himalayas.app/jobs/api?limit=20&offset=N` | Page until older than the window; `locationRestrictions` |
| Jobicy | `https://jobicy.com/api/v2/remote-jobs?count=100&industry=dev` | `jobGeo` |
| We Work Remotely | RSS per category, e.g. `https://weworkremotely.com/categories/remote-full-stack-programming-jobs.rss` | `region` |
| Working Nomads | `https://www.workingnomads.com/api/exposed_jobs/` | `location`, `pub_date` |
| Get on Board (LATAM) | `https://www.getonbrd.com/api/v0/categories/programming/jobs?per_page=50&page=N` | Fields under `attributes`. `remote_modality: remote_local` means remote inside one country, and `countries` may only say "Remote", so read the description |
| Workable search | `https://jobs.workable.com/api/v1/jobs?query=<stack>&location=<country>` | Covers many companies at once; `workplace`, `employmentType` |
| Regional remote boards (e.g. Remotar for Brazil) | Public JSON API or search pages | Good for local remote and CLT/contractor roles |

Typical window: postings from the last 72 h; prioritize the last 24 h.

### LinkedIn Jobs (public guest search)

- Endpoint: `https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search?`
  with `keywords`, `location`, `f_TPR` (e.g. `r86400` = last 24 h, `r10800` = last 3 h),
  `f_WT` (1 on-site, 2 remote, 3 hybrid), `start`.
- Run one query per target keyword (role titles + main stack), with pauses between requests
  (10-20 s).
- Use `sortBy=DD` for newest first. Pages hold 10 cards: continue with `start=10`, `start=20`,
  and stop when a page has fewer than 10. A status other than 200 or a challenge page ends the
  LinkedIn scan for that run: do not retry it, mark the source `partial`.
- Open the job detail page only for survivors, to read location, requirements and applicant
  count. Detail pages hit HTTP 429 sooner than the list.
- Do not search for jobs in the user's signed-in LinkedIn session. It uses up the account's
  search limit and adds risk.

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

Boards move. A 404 on a known company often means a new address (for example
`<company>.teamtailor.com` to `<company>.na.teamtailor.com`), so look for the new one before
removing it from the watchlist.

### Target-company watchlist ("fixed targets")

Keep a list of companies that fit well and re-check their careers pages each run; compare
against the previous snapshot and only triage changes.

### Hacker News

- Monthly "Ask HN: Who is hiring?" (and "Who wants to be hired?"). Firebase API for items,
  Algolia API to find the thread. See routine 6 in the playbook.

### Other boards

- Wellfound, Leapfrog, Indeed, regional boards (SeuTrampo, InfoJobs, Catho, BNE...), and
  vetting/marketplace platforms (which often start with an assessment or AI screening call).
  Use web search if no API is available. A board that needs a login is read in the user's
  signed-in browser; an API answering 401 is not a reason to skip it.
- Job boards of venture capital portfolios, for startups in a region. Many run on Getro or
  Consider and list hundreds of roles from funded companies.
- LinkedIn **Posts** search (`latam + <role>`, `hiring <role> remote`) finds recruiter posts
  with openings that never reach job boards.

## 2. Search strategy

1. Build keyword list from the profile: target role titles + main languages/frameworks
   (e.g. `backend engineer`, `full stack`, `python`, `react typescript`).
2. Scan aggregators for the window, then LinkedIn guest search, then ATS web search, then
   the watchlist, then HN if in the monthly window.
3. Pre-filter by keyword match in title + first part of the description.
4. Normalize every source to the same fields and save them as `runs/<date>_<time>/jobs.jsonl`,
   one job per line with at least `source`, `company`, `title` and `url`. Jobs read in a browser
   go in the same file, so they get the same dedup and triage.
5. Run `seen_jobs.py filter --in runs/<date>_<time>/jobs.jsonl`. It returns new jobs and earlier
   good ones still without a decision.
6. Apply location and seniority pre-filters, then read the full postings and apply all hard
   filters. Store each verdict with its reason codes.
7. Rank: `GO` first, then freshness (< 24 h first), stack fit, salary shown, direct ATS vs
   aggregator.
8. Keep raw results and triage notes in the same `runs/` folder.

## 3. Hard filters and verdicts

A job must pass **all** hard filters. Configure values in the profile.

| Verdict | Meaning | Next step |
|---|---|---|
| `GO` | Every filter passes **and** the posting itself confirms eligibility and contract type | Prepare the application |
| `GO_WITH_CAVEATS` | Nothing fails, but something is unclear or the description is missing or cut | Open the original posting and settle it, or ask the user |
| `NO_GO` | At least one filter fails | Store the reason (`seen_jobs.py verdict`), move on |

Silence is not confirmation. A remote job that says "Full-time" and never mentions contractors
is `GO_WITH_CAVEATS` for someone who can only work as a contractor.

| Filter | Rule |
|---|---|
| Eligibility / location | Accept if remote and open to the user's country/region (e.g. "Worldwide", "Anywhere", "LATAM", "Americas", the user's country). Reject "US only", "EU only", or other single-country restrictions that exclude the user. |
| Work mode | Remote by default; on-site/hybrid only if the profile allows it for the user's city. |
| Seniority | Reject levels below or above the user's range (e.g. intern, junior; or staff/principal/lead if not targeted). Reject when required years are well above the user's experience (e.g. "8+ years" for someone with 5). |
| Stack | The core required stack must overlap the user's real stack. Reject when a mandatory main technology is one the user does not work with. |
| Language | Reject if a required language is one the user does not speak at the required level. |
| Salary floor | If salary is shown and is below the configured floor, skip or flag. |
| Contract type | Only contract types in `contracts.accepted_types`. With `contracts.hiring_scope: "foreign_contractor_only"`, also reject local employment contracts and companies from the user's own country. |
| Process dealbreakers | Skip jobs whose process has a step the profile rules out: recorded video (`skip_recorded_video_steps`), take-home or coding tests (`skip_coding_tests`), interviews with an AI (`skip_ai_interviews`). |
| Not a real role | If `skip_ai_training_gigs: true`, skip data labeling and "train our AI model" gigs. |
| Timezone overlap | If the profile sets minimum overlap hours, reject jobs requiring more overlap than the user can offer. |
| Former employer / excluded companies | Skip companies in `excluded_companies` unless the user decides otherwise. |
| Scam or ghost job | Skip postings asking for payment, bank details, crypto, or to run unknown code before an offer; contact only by WhatsApp or Telegram; an email domain that is not the company's; pay far above the market; the same posting repeated for more than 30 days. |

Jobs that fail one soft criterion can go to a "near misses" list with the reason, for the
user to decide.

Use the same reason codes every time, so the weekly report can count them: `geo_restricted`,
`not_remote`, `contract_type`, `seniority`, `missing_stack`, `excluded_stack`, `language`,
`salary_too_low`, `process_step`, `excluded_company`, `scam_signal`, `closed`. For caveats:
`contract_type_unconfirmed`, `location_unclear`, `description_incomplete`, `salary_unclear`.

### Reading requirements correctly

- Only required items reject a job. "Nice to have", "a plus" and "preferred" never do.
- "Python, Go or Java" asks for one of them. "Python and Go" asks for both.
- "8+ years, or 5 with a degree" counts the easier path the user meets.
- A list of countries that leaves out the user's country is a restriction, even under a title
  that says "LATAM" or "Remote".
- "Worldwide" plus "must be authorized to work in the US" is US only.
- A company that sells B2B products is not offering a B2B contract.
- A title can pass while the job does not fit: graduate programs, packaging, certification or
  support roles often mention the right language.

## 4. Deduplication rules

- `scripts/job_log.py` and `scripts/seen_jobs.py` apply these rules. Without them, do the same
  by hand.
- Key: ATS job ID when the link shows it, else the link without tracking, plus normalized
  `company + title`.
- Remove only parameters known to be tracking (`utm_*`, `gh_src`, `trackingId`...). Career pages
  often carry the job ID in the query (`?gh_jid=`, `?ashby_jid=`, `?jk=`, `?id=`). Dropping it
  makes every job of that company look like the same one, and good jobs disappear.
- Check `logs/applications-log.csv` and names of tailored resumes already generated.
- Reposts: the same job posted again later, or listed by a recruiting partner/marketplace,
  counts as the same job.
- Same description under a new title: same job.
- Same company, different role: not a duplicate, but mention the earlier application.
- When in doubt, list it as "possible duplicate" for the user instead of applying.

## 5. Application answers

Prepare answers only from the profile: years of experience (total and per technology),
English level, location and work authorization, notice period/availability, current
employment status, salary expectation per contract type and currency. Never invent values.
