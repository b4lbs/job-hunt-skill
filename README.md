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
- **AI-generated resume and LinkedIn profile review** covers fact-checking, placeholder
  checks and corrections across copies.
- **Interview briefs**, a **weekly funnel report**, and the **monthly Hacker News** hiring threads.
- **Post-application outreach and referral drafts**, with approval gates and anti-slop writing rules.

> Nota em português: esta skill reúne rotinas de busca e candidatura a vagas remotas,
> rotinas diárias no LinkedIn e o guia do perfil ideal. Copie a pasta para o seu assistente,
> preencha `templates/candidate-profile.example.yaml` com seus dados e peça para começar.

## New to AI agents? Start here (ChatGPT or Claude only, zero tech skills needed)

You do not need to know anything about programming, AI agents or terminals to use this
skill. If you only have the regular ChatGPT or Claude app (website or phone), start with
Option 1.

### Option 1: Chat-only mode (about 5 minutes, works in the regular ChatGPT or Claude app)

In this mode the AI does all the thinking and writing: it reviews your LinkedIn profile,
tailors your resume for each job, and writes comments and messages. You copy the text,
paste it into LinkedIn and click Send yourself. Nothing to install, and the AI never
touches your LinkedIn account.

1. **Download the files.** On this GitHub page, click the green **Code** button, then
   **Download ZIP**. Open the downloaded file to unzip it. You get a folder with
   `SKILL.md`, the `references` folder and the `templates` folder.
2. **Prepare your profile.** Open `templates/candidate-profile.example.yaml` with any text
   editor (Notepad or TextEdit works). It is just a list of questions with example answers.
   Replace the examples with your real information: your name, target roles, skills, years
   of experience, country and salary expectation. Save it as `candidate-profile.yaml`.
   If editing it feels hard, skip this step and answer the AI's questions in the chat instead.
   Never write passwords or ID numbers in this file.
3. **Create a Project for your job hunt.**
   - **Claude:** open Claude, go to **Projects**, create a new project (for example
     "Job hunt"), and upload the skill files to the project files.
   - **ChatGPT:** open ChatGPT, create a **Project** (or a **Custom GPT** if your plan has
     it), and upload the skill files there.
   - Upload `SKILL.md`, all files in `references/`, and your `candidate-profile.yaml`.
4. **Upload your resume** (PDF or Word) to the same project.
5. **Start with one of these prompts.** Copy one and paste it into the chat:

   ```
   Follow the job-hunt-autopilot skill in the uploaded files. Audit my LinkedIn profile:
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

6. **Review and use the result.** Read what the AI wrote, change anything you like, then
   copy it and paste it into LinkedIn yourself.

### Option 2: Want the AI to click buttons in LinkedIn for you?

Regular ChatGPT and Claude chat windows cannot control your browser on their own. They can
write everything for you, but they cannot click **Connect** or send a message on LinkedIn.

To have an AI do the clicking in your browser, you need one of these:

- an AI assistant that already has built-in browser control, such as **Grok Bot**,
  **Claude Desktop with computer/browser tools**, or **ChatGPT's browser agent**; or
- a coding assistant such as **Claude Code**, **Cursor** or **Codex**, connected once to a
  free browser helper (see the next section).

In every case you sign in to LinkedIn yourself, once, and the AI reuses that signed-in
browser. Messages and connection notes are still only sent after you approve the exact text.

## Browser automation setup (Claude Code, Cursor, Codex)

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
    linkedin-browser-execution.md           # browser steps for LinkedIn invites, comments and approved messages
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
