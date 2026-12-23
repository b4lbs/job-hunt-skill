---
name: job-hunt-autopilot
description: >-
  Run a structured remote job hunt with an AI assistant: optimized LinkedIn profile,
  daily recruiter connections without a note, daily relevant comments on recruiter posts,
  multi-platform job search and applications with hard filters and deduplication,
  tailored ATS-friendly resumes for each job, interview briefs, a weekly funnel report,
  monthly Hacker News hiring threads, and post-application outreach drafts. Use when the user
  asks to search or apply for jobs,
  improve their LinkedIn profile for recruiters, connect with recruiters, comment on
  recruiter posts, tailor a resume for a job, prepare for an interview, draft outreach, or set up these routines.
---

# Job Hunt Autopilot

A reusable playbook for job hunting with any AI assistant (Claude Code, Cursor, or others).
It turns a candidate profile plus a set of logs into repeatable, auditable routines.
Everything that leaves the user's accounts (DMs, comments, posts, applications outside the
approved rules) goes through the user's approval first.

## 1. Onboarding (do this first, every new user)

1. Look for the user's profile at `candidate-profile.yaml` in the working folder.
2. If it is missing, ask the user to copy `templates/candidate-profile.example.yaml`,
   fill it in, and share the path to their resume (PDF/DOCX) and, if they have one,
   their LinkedIn profile URL or export. Ask only what is missing; do not guess.
3. Read the profile and confirm back, in a few lines: target roles, stack, seniority,
   location/timezone, target regions, contract types, salary floor, dealbreakers,
   and which routines the user wants (each routine has an `enabled` flag).
4. Create the working folder layout if it does not exist:
   ```
   job-hunt/
     candidate-profile.yaml
     resume/                 # master resume + tailored copies
     logs/
       applications-log.csv  # from templates/applications-log.example.csv
       applied-log.md        # human-readable history, including skipped jobs + reasons
       connections-log.csv   # date,name,headline,company,profile_url,region,status
       comments-log.md       # date,post_author,post_url,comment_text,humanizer_score
       outreach-drafts/      # one file per day with drafts awaiting approval
     runs/                   # one folder per search run: raw results + triage
   ```
5. If a log already exists, never overwrite it. Append only.

## 2. Core rules (always apply)

- **Truth only.** Never invent experience, metrics, titles, dates, degrees, languages,
  certifications or salary history. If a number is unknown, leave a placeholder like
  `[number]` and ask the user.
- **Generated drafts are not facts.** Check AI-generated resumes and profiles against
  the master resume and the user's confirmed facts before use. Verify employer attribution,
  metrics, titles and current employment. Apply corrections across summaries, bullets,
  letters, answers, LinkedIn, tailored files and copies stored in tools. Never deliver
  or send files with placeholders. See `references/tailored-resume-guide.md` and
  section 14 of `references/linkedin-profile-guide.md`.
- **Hard filters before effort.** Check location/eligibility, seniority, stack and
  dealbreakers before writing a tailored resume or answers. See
  `references/platforms-and-filters.md`.
- **Deduplicate before acting.** Check the logs AND the live source (LinkedIn sent
  invitations, own connections, own comments, application confirmations) before
  applying, inviting or commenting. See the dedup rules in each reference.
- **Approval gates.**
  - Applications: submit automatically only if the user set
    `automation.auto_apply: true` and the job passes every hard filter. Otherwise prepare
    the application and ask.
  - Connection invites without a note: allowed automatically only if the user enabled
    `automation.auto_connect: true`.
  - Comments on posts: allowed automatically only if the user enabled
    `automation.auto_comment: true` and the comment passed the humanizer check.
  - DMs, InMails, referral requests, follow-ups and any public post: **always drafts**,
    sent only after the user's explicit OK.
  - Never publish posts on the user's behalf unless the user explicitly turned posts on.
- **Human-sounding text.** Every LinkedIn comment, DM, reply and profile text follows the
  anti-slop rules in `references/outreach-and-comments.md`.
- **Rate limits and account safety.** Stay within the daily volumes in the playbook.
  Stop the routine on any LinkedIn warning, captcha, or restriction notice and tell the user.
- **Security.** Never print, store or ask for passwords in chat. Never run code or clone
  repositories sent by a "recruiter" before verifying the company (job scams are common).
- **Log everything.** Every invite, comment, application, skip (with reason) and draft is
  logged with date, time and source.

## 3. What to do for each request

| User asks for | Follow |
|---|---|
| Improve / audit LinkedIn profile | `references/linkedin-profile-guide.md` |
| Review a resume or LinkedIn profile generated by an AI tool | `references/tailored-resume-guide.md` and `references/linkedin-profile-guide.md` (section 14) |
| Set up or run daily/weekly/monthly routines | `references/routines-playbook.md` |
| Find jobs, decide if a job qualifies | `references/platforms-and-filters.md` |
| Tailor a resume / CV for a specific job, make a resume ATS-friendly | `references/tailored-resume-guide.md` |
| Comment on posts, write DMs, referral requests, follow-ups | `references/outreach-and-comments.md` |
| Run LinkedIn connections, comments or approved messages in the browser | `references/linkedin-browser-execution.md` (plus the reference for that routine) |

Browser actions use the `browser` settings in `candidate-profile.yaml`. If the user has no
browser tool (for example the regular ChatGPT or Claude web app, or `browser.driver: "none"`),
still run the full playbook in **chat-only mode**: audits, tailored resumes, drafts with
scores, and numbered checklists so the user can copy-paste and click Send themselves.

## 4. Output style

- Report results, not progress: what was found, applied, invited, commented or drafted,
  with links, and what needs the user's decision.
- Keep decisions for the user in a short list at the end (e.g. "approve these 3 drafts").
- Use the user's timezone for every time you report.
