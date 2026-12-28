# Routines playbook

Operational guide for the recurring routines. Times are **suggestions in the user's local
time**; shift them so the LinkedIn routines land near the morning in the target regions
(for example, a morning in UTC-3 is early morning on the US East Coast and midday in Europe).
Each routine can be turned on or off in `candidate-profile.yaml` > `routines`. The numbers here
are defaults; the values in the profile win.

| # | Routine | Suggested schedule | Cron (local time) |
|---|---|---|---|
| 1 | 20 LinkedIn connections to recruiters, no note | Mon-Fri 11:00 | `0 11 * * 1-5` |
| 2 | 3 comments on recruiter / hiring manager posts | Mon-Fri 10:30 | `30 10 * * 1-5` |
| 3 | Job search and applications | Mon-Fri 09:00 | `0 9 * * 1-5` |
| 4 | Daily interview brief | Mon-Fri 07:30 | `30 7 * * 1-5` |
| 5 | Weekly application funnel report | Sunday 18:00 | `0 18 * * 0` |
| 6 | Monthly Hacker News hiring threads | 3rd of each month, 10:00 | `0 10 3 * *` |

General rules for every run:

1. Read `candidate-profile.yaml` and the logs first.
2. Deduplicate against the logs **and** the live source.
3. Respect the approval gates in `SKILL.md`.
4. Append results to the logs, including skips with the reason.
5. Report only the result and what needs the user's decision.

---

## 1. Daily LinkedIn connections without a note (default 20)

Goal: grow toward 1,500+ relevant connections and be reachable by recruiters without InMail.

LinkedIn does not publish a safe number. It restricts accounts that send many invites in a
short time or whose invites are often ignored, so a small, relevant batch beats a large one.
Some batches hit HTTP 429 before reaching 20. Treat `count` as a ceiling, not a goal, and lower
it if that happens.

**Who to invite**
- Tech recruiters, talent acquisition, sourcers, technical recruiters.
- Search terms: `recruiter`, `technical recruiter`, `talent acquisition`, `talent partner`,
  `sourcer`, plus the local-language equivalents.
- People search > 2nd and 3rd degree > Location = target regions (e.g. United States,
  Canada, Europe, or recruiters who hire in your region, e.g. "LATAM recruiter").
- Tip from the webinar: in **Posts** (not Jobs), search `latam + <role>` or
  `<region> hiring <role>` to find recruiters who hire in your region, then invite them.
- After the network grows, specialize: filter by **Current company** = companies that hire
  remotely in your region or sponsor visas.
- Confirm the person's current job is recruiting or talent acquisition. Skip support, sales
  and engineering profiles that only mention hiring.
- Optional weekly variant: one day per week, invite founders, CTOs and hiring managers of
  startups, preferring those marked "actively hiring".

**Steps**
1. Load `logs/connections-log.csv` and any skip list.
2. Collect more candidates than the daily count so there is room to skip. Write them down as
   a list before starting, so a stray click does not add someone unplanned.
3. For **each** candidate, verify directly on LinkedIn before inviting:
   - Sent invitations page (`linkedin.com/mynetwork/invitation-manager/sent/`): skip if pending.
   - Profile shows "Pending", "1st" (already connected), "Follow" only, or a message button
     without Connect: skip.
   - Profile is in the skip list or already in the log: skip.
4. Send **Connect > Send without a note**. Never add a note in this routine.
5. Stop at `routines.connections_daily.count`, or earlier if the invites sent this week reach
   `weekly_cap`. Then compare the sent invitations page with the number you counted.
6. Log each invite: `date,name,headline,company,profile_url,region,status=pending`.
7. On later runs, update `status` to `accepted` when the person appears in connections.

**Failure handling**
- LinkedIn shows HTTP 429, a weekly invitation limit, captcha, or restriction warning: stop at
  the first one, log how many invites went out, tell the user. Do not retry the same day.
- Search returns too few recruiters: widen to neighboring regions or related titles, and
  report the shortfall instead of inviting unrelated people.
- Logs lost or incomplete: rely on the live sent-invitations page and connections list.

## 2. 3 daily comments on recruiter / hiring manager posts

Goal: be visible to recruiters through thoughtful comments, in English for international roles.

**Finding posts**
- Search Posts for recruiter content: `hiring <role>`, `<stack> jobs`, `latam <role>`,
  `remote <role>`, `we're hiring`, recruiter advice posts.
- Prefer recent posts (last 48-72 h) by recruiters, talent acquisition, hiring managers or
  engineering managers, ideally with hiring intent for your roles/stack.

**Writing the comment**
- 2 to 4 sentences, **directly about what the post says**: add a concrete experience, a
  practical point, or a specific question.
- English for international posts; the author's language if the post targets your country.
- Never generic ("Great post!", "Thanks for sharing!"), never salesy, never "DM me".
- No salary, pay range or money, even when the post shows a range.
- Show interest through the content, not by asking for the job.
- Follow the writing rules in `references/outreach-and-comments.md`, sections 3 and 4.

**Dedup**
- Check `logs/comments-log.md`.
- Check your own activity page (`linkedin.com/in/<you>/recent-activity/comments/`) and make
  sure you have not already commented on that post.

**Steps**
1. Collect candidate posts; filter by author type, recency and relevance.
2. Dedup as above.
3. Draft 3 comments and check each one against the writing rules. Fix what breaks a rule.
4. If `automation.auto_comment: true`, publish; otherwise show the drafts for approval.
5. Log: date, author, author role, post URL, comment text.

**Posts:** do not publish posts on the user's behalf unless
`automation.allow_self_posts: true` was explicitly set by the user.

**Failure handling:** if fewer than 3 good posts exist, comment on fewer and say so; never
pad with generic comments.

## 3. Job search and applications (once per weekday)

Goal: apply early to fresh, qualified openings. Applying within the first 24 hours matters, and
one complete run per weekday covers that window. On Mondays, look back 72 h. Add runs in the
profile only if the user wants to be among the first applicants.

Quality beats volume. Prefer the company's own site or ATS with a tailored resume. Use
one-click applications only when there is no other way and the match is strong.

**Steps**
1. **Scan** every enabled source in `candidate-profile.yaml` (see
   `references/platforms-and-filters.md`). Prefer postings from the last 24-72 h. Record each
   one with `scan_runs.py add`, including the ones that failed.
2. **Normalize** results: company, title, URL, source, posted date, location/eligibility,
   contract type, salary if shown, ATS. Keep two separate facts: `source` is where the job was
   found, `ats` is where the application is sent. Without both, the weekly report cannot say
   which source works.
3. **Deduplicate** with `seen_jobs.py filter`, which returns new jobs plus earlier ones that
   never got a final decision. Right before applying, run `job_log.py check`. The rules:
   - Same company + same title already in `applications-log.csv`: skip.
   - Same URL or same ATS job ID: skip.
   - Same job reposted by an aggregator or partner (e.g. a recruiting marketplace listing a
     company's role): treat as duplicate of the original.
   - Similar title at the same company: possible duplicate. Compare the two descriptions.
   - "Already seen" is not "already handled". A good job that nobody applied to must come back
     in the next run until it is applied to, skipped or closed.
4. **Hard filters** (see platforms reference): eligibility/location, remote or accepted work
   mode, contract type, seniority vs years of experience, required stack, language, salary
   floor if shown, dealbreakers. Store the verdict with `seen_jobs.py verdict`.
5. **Read the full posting** for survivors. Aggregator cards are not enough: check the
   original ATS page for location restrictions, contract type, years required and process
   steps. Resolve every caveat here, or leave the job for the user to decide.
6. **Prepare**:
   - Tailored resume from the master resume: reorder and rephrase real experience to match
     the posting. Never add skills or results the user does not have. Follow
     `references/tailored-resume-guide.md` end to end (JD decomposition, requirement map,
     section-by-section tailoring, export, pre-submit checklist).
   - Answers to common questions from `candidate-profile.yaml` (salary expectation,
     availability, work authorization, English level, current employment status).
   - ATS-friendly file: simple single-column PDF exported from Word or similar; avoid
     design-tool exports that can break parsing. Verify text extraction with `pdftotext`
     (see `references/tailored-resume-guide.md`, Step 4).
7. **Submit** only if auto-apply is enabled and all filters pass; otherwise present the
   prepared application for approval. Hold it if the form asks for something the profile does
   not answer, or answers in two different ways. Wait for the success screen or confirmation
   email, and save a screenshot when possible.
8. **Log** with `job_log.py add` every application (after the confirmation) and every job that
   passed triage but was skipped, with the reason. `NO_GO` reasons are already in
   `logs/seen-jobs.jsonl`.
9. **Follow-up date**: 3 business days after applying by default (`followup_business_days`).
   When it passes without an answer, draft one polite follow-up. One per application.
10. After applying, optionally prepare outreach drafts to people at that company
    (`references/outreach-and-comments.md`). Drafts only.
11. **Close the run**: `scan_runs.py report` for sources missing or failed, and
    `seen_jobs.py pending` for good jobs still waiting. Report both.

**Failure handling**
- HTTP 429 / rate limits from job boards: back off, retry later with longer pauses, and
  mark that source as "partial" in the run report.
- A source fails: continue with the others and list coverage per source.
- Login, captcha or account creation required: stop for that job and ask the user.
- Form asks something not in the profile: do not guess; ask.

## 4. Daily interview brief (weekday mornings)

1. Check every connected calendar for interviews in the next 7 days, and the last 48 h of email
   for interview invites, scheduling links, assessments and recruiter replies. Ignore personal
   events.
2. Update `applications-log.csv` statuses (reply, interview, rejected).
3. For each interview with a person that has no file in `interview-briefs/` yet, write a
   one-page brief there:
   - Company: product, customers, business model, recent news, tech stack.
   - Role: requirements from the posting, how the user's real experience maps to them.
   - Interviewer(s): public role and background, only from public sources.
   - Format and logistics: time in the user's timezone, link, duration, stages.
   - Likely questions + STAR story outlines built only from real experience.
   - Questions to ask the interviewer.
   - Salary expectation from the profile. Never negotiate for the user.
4. If a scheduling request has no answer, draft the reply. Do not send it.
5. If there is no interview, report replies or pending assessments only if relevant;
   otherwise stay quiet.

## 5. Weekly application funnel report (Sunday evening)

Compute from the logs for the last 7 days and cumulatively:

- Applications submitted (by `source` and by `ats`) and jobs skipped (top reasons).
- Replies, recruiter screens, interviews, offers, rejections.
- Conversion rates per source: reply per application, interview per application.
- Good jobs still waiting for a decision (`seen_jobs.py pending`).
- Connection invites sent, accepted, acceptance rate, total connections vs 1,500 target.
- Comments posted, and any replies, reactions or profile views they generated (if visible).
- Outreach drafts approved/sent and replies.
- Suggested adjustments: sources that convert, filters that are too strict or too loose.

Keep it short: a small table plus 3 observations. Send it even after a weak week. If a number
cannot be computed from the logs, say what is missing instead of estimating.

## 6. Monthly Hacker News hiring threads

On the 3rd of each month (threads are posted on the first weekday of the month):

1. Find the current month's **"Ask HN: Who is hiring?"** thread via the HN Algolia API
   (`https://hn.algolia.com/api/v1/search_by_date?tags=story,author_whoishiring`) or the
   `whoishiring` user page.
2. Fetch top-level comments (Firebase API:
   `https://hacker-news.firebaseio.com/v0/item/<id>.json`).
3. Filter for REMOTE, your region eligibility (e.g. worldwide, your country, your
   continent), stack and seniority.
4. Save the matches to `runs/hn/<YYYY-MM>.md` with the comment link and the application link,
   so routine 3 can use them as targets. Apply the same dedup and hard filters; prepare
   applications (often by email; drafts until approved).
5. Optionally read **"Who wants to be hired?"** to see how others present themselves and
   draft the user's own entry. Posting it requires the user's explicit OK.
