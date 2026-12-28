<p align="center">
  <img src="assets/banner.svg" alt="Job Hunt Autopilot. Search. Check. Apply once. Four job postings stamped GO, CAVEATS, NO_GO and APPLIED." width="100%">
</p>

<p align="center">
  <img src="assets/badge-agents.svg" alt="Works with Claude, ChatGPT, Cursor, Codex and Grok">
  <img src="assets/badge-defaults.svg" alt="Sends without your OK: nothing by default">
  <img src="assets/badge-python.svg" alt="Scripts: Python 3.9 or newer, no dependencies">
  <a href="LICENSE"><img src="assets/badge-license.svg" alt="License: MIT"></a>
</p>

<p align="center">
  <a href="#start-in-two-steps"><b>Start</b></a> ·
  <a href="#how-a-job-search-run-works">How it works</a> ·
  <a href="#routines">Routines</a> ·
  <a href="#install">Install</a> ·
  <a href="#configure">Configure</a> ·
  <a href="#scripts">Scripts</a>
</p>

An **AI agent skill** for running a remote job hunt with any assistant that can read Markdown.
It searches many job boards, rejects what does not fit you, tailors your resume without
inventing anything, and keeps track of every job so you do not apply twice.

> [!NOTE]
> **Em português:** esta skill reúne rotinas de busca e candidatura a vagas remotas, rotinas
> diárias no LinkedIn e o guia do perfil ideal. Instale, rode `/job-hunt` e responda à
> entrevista em português. A IA preenche seu perfil para você.

## Start in two steps

**1. Install.** Paste this into Claude Code, or another coding assistant that supports skills:

```
Install this skill: https://github.com/b4lbs/job-hunt-skill
Clone it into my personal skills folder as "job-hunt".
```

**2. Run it.**

```
/job-hunt
```

It asks for your resume, then about ten short questions, one at a time. Then comes the grill: it
points out what does not add up, such as dates that do not match or numbers without a source,
before a recruiter does. At the end your profile is filled in and you can run your first search.
You can stop at any point and continue later.

No coding assistant? Use the [chat-only option](#option-1-chat-only-nothing-to-install). It is the
same interview.

## What you get

| Area | What it does |
|---|---|
| **Setup interview** | Your profile filled in from your resume and a short conversation, with a check for contradictions |
| **Job search** | Remote job boards, public LinkedIn search, company career pages and Hacker News, with a clear verdict for each job |
| **Tailored resumes** | One per job, built only from facts you confirmed, in a layout that applicant tracking systems can read |
| **LinkedIn profile** | A 13-point guide to a profile recruiters can find, with an audit checklist |
| **LinkedIn routines** | Up to 20 recruiter invites and 3 useful comments per weekday |
| **Outreach** | Drafts for recruiters, referrals and follow-ups that sound like a person |
| **Interviews and results** | A one-page brief before each interview and a weekly report of what is working |
| **Fact checks** | Reviews resumes and profiles that another AI tool generated |

## How a job search run works

```mermaid
flowchart TD
    A(["Scan every source"]) --> B(["Remove duplicates"]) --> C(["Triage"])
    C -->|GO| F["Tailor the resume"]
    C -->|GO_WITH_CAVEATS| E["Check the posting<br>or ask you"]
    C -->|NO_GO| D["Store the reason"]
    E --> F
    F --> G["You approve"]
    G --> H["Confirm, log,<br>set the follow-up"]
    classDef ink fill:#12302A,stroke:#12302A,color:#F6F2E6
    classDef go fill:#D9F0E3,stroke:#1F8A55,color:#12302A
    classDef cav fill:#FBE8C8,stroke:#B4690E,color:#3D2606
    classDef no fill:#F8DAD3,stroke:#C0432B,color:#4A150B
    class A,B,C ink
    class F,G,H go
    class E cav
    class D no
```

| Verdict | Meaning | Example |
|---|---|---|
| `GO` | Everything fits, and the posting confirms location and contract type | "Remote LATAM, independent contractor" |
| `GO_WITH_CAVEATS` | Nothing fails, but something needs checking | "Full-time", no word about contractors |
| `NO_GO` | At least one filter fails | "Remote", but US only |

Good jobs you did not decide on come back in the next run until you apply or skip them.

## Routines

Turn each one on or off in your profile. Times are suggestions in your own time zone.

| Routine | When | With the default settings |
|---|---|---|
| Interview brief | Weekdays, 07:30 | Reads your calendar and email, writes the brief |
| Job search and applications | Weekdays, 09:00 | Prepares applications and waits for your OK |
| 3 comments on recruiter posts | Weekdays, 10:30 | Drafts only |
| Up to 20 recruiter invites | Weekdays, 11:00 | Prepares the list and waits for your OK |
| Weekly results report | Sundays, 18:00 | Read-only |
| Hacker News hiring thread | 3rd of the month, 10:00 | Read-only, with drafts |

Use your assistant's scheduler or cron, or just ask: "Run today's job search routine".

## Other ways to use it

No programming needed. If you only have the ChatGPT or Claude app, use Option 1.

### Option 1: chat only, nothing to install

Works in the regular ChatGPT or Claude app. The AI reviews your LinkedIn profile, tailors your
resume for each job, and writes comments and messages. You copy the text, paste it into LinkedIn
and click Send yourself. The AI never touches your LinkedIn account.

1. **Download the files.** On this GitHub page, click the green **Code** button, then
   **Download ZIP**. Open the downloaded file to unzip it. You get a folder with
   `SKILL.md`, the `references` folder and the `templates` folder.
2. **Create a Project for your job hunt.**
   - **Claude:** open Claude, go to **Projects**, create a new project (for example
     "Job hunt"), and upload the skill files to the project files.
   - **ChatGPT:** open ChatGPT, create a **Project** (or a **Custom GPT** if your plan has
     it), and upload the skill files there.
   - Upload `SKILL.md`, all files in `references/`, and
     `templates/candidate-profile.example.yaml`.
3. **Start the interview.** Paste this into the chat and attach your resume (PDF or Word):

   ```
   Follow the job-hunt-autopilot skill in the uploaded files. Set up my job hunt.
   ```

   At the end the AI gives you a file called `candidate-profile.yaml`. Save it and upload it to
   the project, so you do not have to answer again. Never put passwords or ID numbers in it.
4. **Ask for what you need.** For example:

   ```
   Follow the job-hunt-autopilot skill. Audit my LinkedIn profile:
   here is my profile text: [paste your headline, About and Experience, or your profile link].
   ```

   ```
   Follow the job-hunt-autopilot skill. Tailor my resume for this job: [paste the job link
   or the job description].
   ```

   ```
   Follow the job-hunt-autopilot skill. Draft 3 comments for these recruiter posts:
   [paste the post texts or links].
   ```

5. **Review and use the result.** Read what the AI wrote, change anything you like, then
   copy it and paste it into LinkedIn yourself.

### Option 2: let the AI click in LinkedIn for you

> [!WARNING]
> **This can cost you your account.** LinkedIn does not allow third-party software or extensions
> that [automate activity on its site](https://www.linkedin.com/help/linkedin/answer/90586), and
> it can restrict or close accounts for it. Going slowly lowers the risk but does not remove it.
> Automatic invites and comments are off by default. Option 1 avoids this risk.

Regular chat windows cannot click for you. You need one of these:

- an assistant with built-in browser control, such as **Grok Bot**, **Claude Desktop with
  computer/browser tools**, or **ChatGPT's browser agent**; or
- a coding assistant such as **Claude Code**, **Cursor** or **Codex**, connected once to a free
  browser helper (steps below).

You sign in to LinkedIn yourself, once, and the AI reuses that browser. Messages and connection
notes are only sent after you approve the exact text.

<details>
<summary><b>Browser setup for Claude Code, Cursor and Codex</b></summary>

<br>

This section is for people who use a coding assistant and want it to perform LinkedIn
actions in a real browser. The assistant follows
`references/linkedin-browser-execution.md` for the step-by-step browser flow.

Both options below need [Node.js](https://nodejs.org/) installed (it provides `npx`).
Pick one.

### Option A: Playwright MCP with a persistent profile

Playwright MCP keeps the login between sessions. Point `--user-data-dir` to a folder used
only for this job hunt, so the LinkedIn login stays saved there.

Claude Code:

```bash
claude mcp add playwright -- npx @playwright/mcp@latest --user-data-dir=$HOME/.job-hunt-browser
```

Cursor or Codex (and other MCP clients), in the MCP config file (`mcp.json`, or
`~/.codex/config.toml` for Codex):

```json
{
  "mcpServers": {
    "playwright": {
      "command": "npx",
      "args": ["@playwright/mcp@latest", "--user-data-dir=/Users/you/.job-hunt-browser"]
    }
  }
}
```

For Codex `config.toml`:

```toml
[mcp_servers.playwright]
command = "npx"
args = ["@playwright/mcp@latest", "--user-data-dir=/Users/you/.job-hunt-browser"]
```

Then ask the assistant to open `https://www.linkedin.com/feed/` and sign in to LinkedIn
yourself in the browser window it opens.

### Option B: Chrome DevTools MCP attached to a Chrome you opened

Start Chrome with remote debugging and a dedicated profile:

```bash
# macOS
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --remote-debugging-port=9222 --user-data-dir=$HOME/.job-hunt-browser &
# Linux
google-chrome --remote-debugging-port=9222 --user-data-dir=$HOME/.job-hunt-browser &
# Windows (PowerShell)
& "C:\Program Files\Google\Chrome\Application\chrome.exe" --remote-debugging-port=9222 --user-data-dir="$env:USERPROFILE\.job-hunt-browser"
```

Sign in to LinkedIn yourself in that Chrome window, then connect the assistant to it:

```bash
claude mcp add chrome-devtools -- npx chrome-devtools-mcp@latest --browser-url=http://127.0.0.1:9222
```

Or in an MCP config file:

```json
{
  "mcpServers": {
    "chrome-devtools": {
      "command": "npx",
      "args": ["chrome-devtools-mcp@latest", "--browser-url=http://127.0.0.1:9222"]
    }
  }
}
```

On Chrome 144 or newer you can also use `--autoConnect` instead: enable remote debugging at
`chrome://inspect/#remote-debugging` and allow the connection when Chrome asks.

### After connecting

1. In `candidate-profile.yaml`, set `browser.driver` to `playwright-mcp` or `chrome-cdp`.
2. Keep `automation.auto_connect` and `automation.auto_comment` as `false` until you trust
   the drafts.
3. Ask, for example: "Run today's recruiter connections routine in the browser".

Only connect browser tools you trust: they can see everything in that browser profile.
Never give the assistant your LinkedIn password.

</details>

## Install

### Claude Code

The folder name becomes the command, so `job-hunt` gives you `/job-hunt`. Personal (all projects):

```bash
git clone https://github.com/b4lbs/job-hunt-skill ~/.claude/skills/job-hunt
```

Or per project:

```bash
mkdir -p .claude/skills
git clone https://github.com/b4lbs/job-hunt-skill .claude/skills/job-hunt
```

Then type `/job-hunt`. If the command does not show up, run `/reload-skills` or open a new session.
To update later, run `git pull` in that folder.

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

`/job-hunt` does this for you. To do it by hand:

1. Copy `templates/candidate-profile.example.yaml` to `candidate-profile.yaml` in your working
   folder and fill in your real data. Set `setup.completed` to `true`.
2. Choose your sources and routines.
3. Copy `templates/applications-log.example.csv` to `logs/applications-log.csv` and delete the
   example rows.

Options worth a look:

| Option | What it does |
|---|---|
| `contracts.hiring_scope: "foreign_contractor_only"` | Keeps only companies abroad that hire contractors |
| `dealbreakers.skip_coding_tests` | Skips jobs that announce take-home or coding tests |
| `dealbreakers.skip_ai_interviews` | Skips interviews conducted by an AI |
| `resume.recommendation_letter_path` | Attaches your recommendation letter when the form allows it |
| `facts.confidential` | Things the AI must never mention, such as a former employer's name |
| `automation.approved_until` | Date when automatic actions go back to drafts |

> [!IMPORTANT]
> Never put passwords or ID numbers in the profile file, and never commit your filled-in
> `candidate-profile.yaml` or your logs to a public repository.

## Scripts

Four small programs do the parts where guessing goes wrong. Your assistant runs them for you.
To run them by hand, stay in your `job-hunt/` folder and use the path where the skill is
installed.

```bash
SKILL=~/.claude/skills/job-hunt

# Did I already apply? Answers NEW, DUPLICATE or POSSIBLE_DUPLICATE
python3 $SKILL/scripts/job_log.py check --company "Acme" --title "Backend Engineer" --url "https://..."

# Record an application. Sets the follow-up date 3 business days ahead
python3 $SKILL/scripts/job_log.py add --company "Acme" --title "Backend Engineer" \
  --url "https://..." --source himalayas

# Good jobs still waiting for a decision
python3 $SKILL/scripts/seen_jobs.py pending

# Which sources failed or were not checked in this run?
python3 $SKILL/scripts/scan_runs.py report --run 2026-01-05_0900 --expected himalayas,remotive

# Do my dates support the years I claim?
python3 $SKILL/scripts/experience.py "Acme=2021-03:2023-08" "Beta=2023-08:present" --claimed 5
```

<details>
<summary><b>All files in this repository</b></summary>

<br>

```
job-hunt-skill/
  SKILL.md                                  # entry point: onboarding, core rules, routing
  README.md
  LICENSE
  references/
    setup-interview.md                      # questions, consistency checks and menu behind /job-hunt
    linkedin-profile-guide.md               # 13-point ideal LinkedIn profile guide + audit checklist
    routines-playbook.md                    # 6 routines: schedules, steps, dedup, failure handling
    platforms-and-filters.md                # sources, search strategy, hard filters, dedup rules
    tailored-resume-guide.md                # ideal tailored resume per job: JD mapping, ATS rules, export, checklist
    outreach-and-comments.md                # outreach/referral templates, comment rules, writing rules, gates
    linkedin-browser-execution.md           # browser steps for LinkedIn invites, comments and approved messages
  assets/                                   # README images
  scripts/                                  # Python 3.9+, no dependencies
    job_log.py                              # check duplicates, record applications and skips
    seen_jobs.py                            # new vs. seen jobs, verdicts, good jobs still waiting
    scan_runs.py                            # result of each source in each run
    experience.py                           # years of experience from role dates
  templates/
    candidate-profile.example.yaml          # profile config to fill in
    applications-log.example.csv            # tracking log header + example rows
  tests/
    test_scripts.py                         # python3 -m unittest discover tests
```

</details>

## Principles

- **Truth only.** No invented experience or metrics.
- **Check before acting.** Look at the logs and at the live site.
- **You decide.** Messages, referral requests, follow-ups and posts wait for your approval.
- **Sound like a person.** No buzzwords, specific and natural.

## License

[MIT](LICENSE)
