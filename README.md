# Job Hunt Skill (job-hunt-autopilot)

A reusable **AI Agent Skill** for running a structured remote job hunt with any AI assistant:
Claude Code, Cursor, or any tool that can read Markdown instructions.

It packages a complete workflow:

- **LinkedIn profile optimization**: a 13-point guide for an ideal profile that recruiters find.
- **Daily LinkedIn routines**: 25 recruiter connection invites per weekday without a note,
  and 3 relevant comments per weekday on recruiter / hiring manager posts.
- **Job search and applications**: multi-platform scan (remote aggregators, LinkedIn Jobs,
  direct ATS boards, target-company watchlist, Hacker News), hard filters, deduplication,
  tailored resumes and answers without invented facts.
- **Tailored resume per job**: JD decomposition and requirement mapping, truth-only
  rewriting, ATS-safe single-column layout, PDF export and a pre-submit checklist.
- **Interview briefs**, a **weekly funnel report**, and the **monthly Hacker News** hiring threads.
- **Post-application outreach and referral drafts**, with approval gates and anti-slop writing rules.

> Nota em português: esta skill reúne rotinas de busca e candidatura a vagas remotas,
> rotinas diárias no LinkedIn e o guia do perfil ideal. Copie a pasta para o seu assistente,
> preencha `templates/candidate-profile.example.yaml` com seus dados e peça para começar.

## Contents

```
job-hunt-skill/
  SKILL.md                                  # entry point: onboarding, core rules, routing
  README.md
  LICENSE
  references/
    linkedin-profile-guide.md               # 13-point ideal LinkedIn profile guide + audit checklist
    routines-playbook.md                    # 6 routines: schedules, steps, dedup, failure handling
    platforms-and-filters.md                # sources, search strategy, hard filters, dedup rules
    tailored-resume-guide.md                # ideal tailored resume per job: JD mapping, ATS rules, export, checklist
    outreach-and-comments.md                # outreach/referral templates, comment rules, anti-slop, gates
  templates/
    candidate-profile.example.yaml          # profile config to fill in
    applications-log.example.csv            # tracking log header + example rows
```

## Install

### Claude Code

Personal (all projects):

```bash
git clone <this-repo-url> ~/.claude/skills/job-hunt-autopilot
```

Or per project:

```bash
mkdir -p .claude/skills
git clone <this-repo-url> .claude/skills/job-hunt-autopilot
```

Then start Claude Code and ask, for example: "Use the job-hunt-autopilot skill to audit my LinkedIn profile".

### Cursor

Copy the folder into your project as `.cursor/skills/job-hunt-autopilot/` (or add it to your
user skills folder), or add a project rule that points to `SKILL.md`:

```
For job search, applications, LinkedIn profile or LinkedIn routine tasks, read and follow
.cursor/skills/job-hunt-autopilot/SKILL.md and its references.
```

### Any other AI assistant

Put the folder where the assistant can read files, or paste/attach `SKILL.md` plus the
reference file for the task, and say: "Follow this skill." The assistant needs file access
for logs and, for LinkedIn routines, a browser session you control.

## Configure

1. Copy `templates/candidate-profile.example.yaml` to `candidate-profile.yaml` in your
   working folder.
2. Fill in your real data: target roles, stack, years of experience, location/timezone,
   eligible regions, contract types, salary expectation and floor, dealbreakers, resume path.
3. Choose sources and routines, and decide the automation flags. Defaults are safe:
   everything that sends or posts is a draft until you approve.
4. Copy `templates/applications-log.example.csv` to `logs/applications-log.csv` and delete
   the example rows.

Never store passwords or ID numbers in the profile file.

## Scheduling

The playbook suggests schedules (weekday mornings for LinkedIn, 3 job-search runs per
weekday, weekly funnel report, monthly HN threads). Use your assistant's scheduler, cron,
or run them manually by asking, e.g. "Run today's recruiter connections routine".

## Principles

- Truth only: no invented experience or metrics.
- Deduplicate against logs and the live platform before acting.
- Human approval before DMs, referral requests, follow-ups and posts.
- Human-sounding writing: no em dashes, no buzzwords, specific and natural.

## License

MIT. See `LICENSE`.
