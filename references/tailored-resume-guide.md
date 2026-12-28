# Tailored resume guide

End-to-end guide for building the ideal resume for **one specific job**. It covers reading the
job description (JD), deciding whether to tailor at all, section-by-section tailoring,
ATS-safe layout, export, and the checks to run before the file is uploaded.

Read the user's master resume and `candidate-profile.yaml` first. If the job has not passed
the hard filters in `references/platforms-and-filters.md`, do not tailor a resume for it.

---

## 0. Inputs required

| Input | Where | Role |
|---|---|---|
| **Master resume** (truth source) | `resume.master_resume_path` / `resume.master_resume_editable_path` | The complete, confirmed list of employers, titles, dates, stacks, projects, education and results. Everything in a tailored copy must be traceable to it or to facts the user confirmed in writing. |
| **Candidate profile** | `candidate-profile.yaml` | Target roles, seniority, years per technology, core/secondary stack, stacks to avoid, languages, location, answers used on forms. |
| **Full job description** | Original ATS page, not the aggregator card | Requirements, responsibilities, exact wording, seniority, language of the posting. |
| LinkedIn profile (optional) | profile URL or export | Used for the consistency check at the end. |
| Existing tailored resumes (optional) | `resume/tailored/` | Reuse structure and wording that worked, never reuse claims that do not fit this JD. |

If the master resume is missing or unreadable, ask the user for it. Do not rebuild it from
memory or from the profile config alone.

**Build the master resume once, if it does not exist yet.** Collect every confirmed fact in
one editable file: every role with official title, employer, location and dates, a long list of
bullets per role (more than will fit on one page), projects, skills grouped by category with
years of use where known, education, certifications, languages. Mark anything unconfirmed as
`[confirm]` and ask the user. Every tailored resume is a selection and rewrite of this file;
the master itself is never sent to employers and never overwritten by a tailored copy.

**General resume vs master resume.** Some users select one or two pages from the master
to send when a job needs no tailoring. Record that general resume in
`resume.general_resume_path`. Apply the same truth rules and record fixed choices such as
city, cloud provider and English level wording in `resume.preferences`. When the user has
chosen a general resume, start tailored copies from it and keep its layout and sections
unless the user asks otherwise.

---

## Hard rule: truth only

- Never invent or inflate employers, titles, dates, locations, stacks, tools, metrics, team
  sizes, degrees, certifications, languages or work authorization.
- Allowed operations on real experience: **select, reorder, reframe, reword, combine, trim,
  and surface** details that are already true but buried.
- Not allowed: adding a technology the user only read about, moving a tool from "side
  project" to an employer where it was not used, turning "contributed to" into "led",
  rounding a metric up, extending dates, or claiming a seniority the titles do not support.
- A JD keyword the user does not genuinely have is a **gap**, not a keyword to insert.
- If a strong bullet needs a number the user never gave, write the bullet without the number
  or leave `[number]` and ask the user. Never estimate.
- Adjacent skills may be framed honestly ("built REST APIs in FastAPI; quick to ramp on
  Django"), but only if the user can defend the sentence in an interview.

---

## AI resume and profile generators (UnlockCareer and similar)

Use generated text for structure and wording. Treat every resume, summary, bullet, About
and headline as a **draft** until checked against the master resume and facts the user
confirmed in writing.

- **Check attribution.** Verify the employer, project and period for each achievement.
  A generator may credit the current or best-known employer by mistake.
- **Check scope.** Remove unsupported details or ask about them, including access controls,
  team sizes, tools, claims like "led" and seniority labels.
- **Trace every metric.** Fill `[X]`, `[Y]`, `[number]` and `[confirm]` only with confirmed
  facts. Never estimate, even if the tool suggests it. If a later draft supplies a missing
  number, trace it to the user's confirmation before reuse. Record confirmed numbers in
  `facts.confirmed_metrics`.
- **Identify the active copies.** Find out which PDF, generated version or stored resume
  recruiters receive and which source the tool reads. Correct the editable copy and the
  stored source so the error does not recur. Regenerate read-only views when possible.
- **Verify facts before comparing scores.** A higher score cannot confirm a claim.

Never deliver, upload, submit or publish a file with placeholders. Search the exported
text before delivery. For a PDF, check that extraction succeeds and the text is complete
before running `grep`:

```bash
pdftotext out.pdf out.txt
grep -nE '\[[A-Za-z ]+\]' out.txt
```

A `grep` exit code of 0 means a match, 1 means no match and 2 indicates an error.
Review matches and list each unresolved placeholder by file, role and sentence. Mark the
file **draft, not ready to send** while waiting for the user's answers.

---

## Step 1: JD decomposition and keyword extraction

### 1.1 Read the full posting

Open the original posting. Aggregator summaries drop location restrictions, years required
and process steps. Copy the full text into the run folder so the tailoring can be audited.

### 1.2 Extract, in the JD's own words

| Category | What to capture |
|---|---|
| **Must-have skills** | Items under "Requirements", "Must have", "You have", "Qualifications", plus anything repeated across sections. |
| **Nice-to-have skills** | "Nice to have", "Bonus", "Plus", "Preferred", "Differentials". |
| **Exact phrasing and acronyms** | The JD's spelling of each term ("Node.js" vs "NodeJS", "CI/CD", "K8s" vs "Kubernetes", "REST APIs"). Use the JD's form when the user genuinely has the skill. Also keep the common variant once if it differs, so keyword searches for either form match. |
| **Seniority signals** | Required years, level in the title, "mentor", "own architecture", "lead", "report to", scope words ("end to end", "cross-team"). |
| **Responsibilities** | What the person will do day to day, in order of appearance. |
| **Business problems and domain** | Why the role exists: scale, payments, compliance, migrations, a new product, performance, integrations. Domain words (fintech, healthcare, SaaS, marketplace) that the user's real background can speak to. |
| **Soft requirements** | Remote/async collaboration, English level, time zone overlap, documentation, code review, on-call. |
| **Language of the JD** | English, or the local language. Decides the resume language (Step 3.6). |

Rank the top 3 priorities: the requirements that appear first, most often, or in the title.

### 1.3 Requirement map

Map every extracted requirement to the master resume:

| JD requirement | Priority | Status | Evidence in master resume | Where it will appear |
|---|---|---|---|---|
| e.g. Python | Must | Direct | 4 years, backend services at Employer A | Summary, Skills, Experience |
| e.g. Django | Must | Adjacent | Built REST APIs with FastAPI | Skills only if truly used; otherwise mention transferable API work |
| e.g. Kubernetes | Nice | Gap | none | Omit |

- **Direct Match:** the user did it, with that technology, and it is in the truth sources.
- **Adjacent Match:** the user did equivalent work with a comparable technology or in a
  comparable context. Can be surfaced as transferable experience, never renamed into the JD term.
- **Gap:** no real evidence. Leave it out.

Keep the map in the run folder next to the tailored resume. It is the audit trail for the
"zero invented facts" check.

### 1.4 Proceed or skip

- **Proceed** when the hard filters pass and the core must-haves are Direct or honestly Adjacent.
- **Skip (or ask the user)** when a core must-have is a Gap: the main language or framework in
  the title, a required certification or license, a required degree the user does not have,
  required years far above the user's, or a stack listed in `targets.stacks_to_avoid`.
- Nice-to-have gaps are normal and never a reason to skip.
- When skipping, log the job with the reason (`scripts/job_log.py add --status skipped`). Do not write a resume
  that hides the gap with vague wording.

---

## Step 2: Structural and ATS rules

Applicant tracking systems (ATS) extract plain text and split it into fields. Layout that
looks good to a human can scramble that text. Keep the structure boring and predictable.

**Layout**
- **Single column only.** No sidebars.
- No tables for layout, no text boxes, no floating elements, no multi-column skill grids.
- No icons, photos, logos, charts, skill bars, star ratings or progress indicators.
- No contact information in headers or footers (some parsers ignore them). Put contact
  details in the body, at the top.
- No information conveyed only by color. Use bold and plain text.

**Section headings** (standard names parsers recognize)

1. Header: name, target title, contact line
2. `Summary` (or `Professional Summary`)
3. `Skills` (or `Technical Skills`)
4. `Experience` (or `Professional Experience` / `Work Experience`)
5. `Projects` (optional: relevant personal, open-source or freelance work)
6. `Education`
7. `Certifications` (optional)
8. `Languages` (optional, useful for international roles)

Local-language equivalents when the resume is not in English (`Resumo`,
`Habilidades Técnicas`, `Experiência Profissional`, `Formação`).

**Dates**
- One format everywhere: `MMM YYYY – MMM YYYY`, e.g. `Mar 2022 – Aug 2024`.
- **Current employment status:** Use `Present` only if the user confirms the role is
  current. Generators may assume the latest role is still active. For a past role, use
  the confirmed end date (`MMM YYYY`) and past-tense bullets. If the date is unknown,
  keep the file as a draft and ask the user. Never guess the month.
- Put dates on the same line as the role/employer or directly under it, consistently.
- Do not hide gaps with altered dates. If asked, the user explains gaps.

**Typography and spacing**
- ATS-safe fonts: Calibri, Carlito, Arial, Liberation Sans, Helvetica, Cambria, Georgia.
- Body 10 to 11 pt; name 16 to 20 pt; headings 11 to 13 pt. Never below 9.5 pt.
- Margins 0.5 to 1 inch (about 1.3 to 2.5 cm). Line spacing 1.1 to 1.2.
- Page size Letter for US/Canada employers, A4 elsewhere; either is acceptable if the posting
  does not say.
- Simple round bullets. Use plain hyphens or the standard bullet character; avoid unusual symbols.

**Length**
- **1 page** for up to about 6 to 8 years of experience.
- **2 pages maximum** for senior, staff, lead or long careers. If page 2 is used, fill at
  least half of it; never leave a few stray lines.
- Never 3 pages for a standard application.

**File**
- PDF unless the posting asks for DOCX.
- Filename: `FirstName_LastName_Company_Role.pdf`, ASCII only, no spaces, no accents, no
  special characters. Example: `Alex_Rivera_ExampleCorp_Backend_Engineer.pdf`.
- Keep the file small (well under a few MB; a text-only resume is usually under 300 KB).

---

## Step 3: Section-by-section tailoring

### Minimal-change tailoring (when the user approved a general resume layout)

For an approved general resume, limit the changes in Step 3 unless the user asks otherwise:

- Keep the layout, formatting, sections and roles. Do not add, remove or rewrite bullets.
- Rewrite the **summary** for the JD using only facts in the general resume.
- **Reorder** skill groups, skills within groups, technologies in each role's
  "Technologies & Tools" line and bullets within each role to put JD priorities first.
- Compare both texts. Each role must have the same bullets, including the same number
  of occurrences of each bullet. Only the summary and ordering may differ.

For each job, report what you emphasized and list **gaps** the resume cannot support.
Avoid vague wording that hides gaps. Apply the same truth rules and recorded corrections
to cover letters and free-text answers.

### 3.1 Header and target title

- Name, then a **target title line**, then the contact line: city/country (and time zone if
  relevant for remote roles), phone, email, LinkedIn URL, GitHub/portfolio if relevant.
- The target title matches the **role family** of the JD and stays honest about level:
  - If the JD says "Senior Backend Engineer" and the user's titles/experience support senior,
    use "Senior Backend Engineer".
  - If they do not support the level, use the family without inflating: "Backend Engineer".
  - Optionally add the core stack after the title: `Senior Backend Engineer | Python, FastAPI, PostgreSQL`.
- Do not replace the official titles inside Experience with the target title. Official titles
  stay as in the master resume; a clarification in parentheses is fine if accurate.

### 3.2 Summary (2 to 3 lines)

Formula: **who + years of experience + core stack matching the JD + 1 or 2 strongest real
proofs aligned with the JD's top 3 priorities + relevant domain or work style**.

- Lead with the JD's top priority, using its wording where true.
- Include only facts from the master resume.
- No objectives ("seeking a challenging position"), no adjectives without evidence
  ("passionate", "results-driven", "rockstar").
- Rewrite for every job; a summary that fits any JD fits none.

Template:
```
<Role family> with <N>+ years of experience building <JD priority 1> with <stack>.
<Real proof tied to JD priority 2, with metric if confirmed>. <Real proof tied to JD
priority 3 or domain>. <Languages / remote experience if relevant to the JD>.
```

### 3.3 Skills

- Group logically, for example: **Languages**, **Frameworks**, **Backend / APIs**,
  **Frontend**, **Cloud / Infrastructure**, **Data**, **Testing / Quality**, **Tools / Practices**.
  Pick groups that fit the role; 4 to 7 groups is enough.
- Order groups by the JD's priorities (a backend JD sees Backend first; a frontend JD sees Frontend first).
- Inside each group, put the **exact JD terms the user genuinely knows first**, then the rest.
- Remove or push down skills irrelevant to this JD if space is tight; never list a skill the
  user cannot use in a technical interview.
- Plain comma-separated text after a bold group label. No ratings, no years bars.

### 3.4 Experience bullets

**Order of roles:** reverse chronological. Keep every role that matters; older or unrelated
roles can be shortened to one line or grouped under "Earlier Experience".

**Order of bullets inside a role:** most relevant to this JD first. The first bullet of the
most recent relevant role is the most-read line after the summary.

**Bullet formula:** **Action verb + what / scope + technology + measurable impact**
(also known as XYZ: "Accomplished X, measured by Y, by doing Z", or CAR: Challenge, Action, Result).

- Start with a strong verb: Built, Designed, Led, Migrated, Automated, Reduced, Improved,
  Implemented, Integrated, Optimized, Debugged, Shipped, Owned. Vary verbs; avoid "Responsible for".
- One or two lines per bullet. 3 to 6 bullets for recent relevant roles, 1 to 3 for older ones.
- Include a metric only when confirmed (latency, users, revenue, hours saved, error rate,
  coverage). If there is no metric, describe scope and outcome concretely instead.
- **Weave exact JD keywords naturally** into bullets where the work really used them. Aim for
  each top must-have to appear at least once in context, and in Skills.
- **No keyword stuffing:** no hidden white text, no keyword lists in bullets, no repeating the
  same term unnaturally. Recruiters read the resume after the ATS.
- **Trim** bullets that are irrelevant to this JD, very old, or weak, to keep signal dense.
  Trimming is allowed; deleting a role entirely is usually not, because it creates an
  unexplained gap.
- Reframe, don't distort: the same real work can be described from the angle the JD cares
  about (performance, reliability, security, product delivery, collaboration), as long as the
  facts stay the same.
- Tense: past tense for past roles, present tense for the current role.

### 3.5 Projects, education, certifications, languages

- **Projects:** include when they show JD-relevant skills the jobs do not, or when experience
  is short. Name, one-line description, stack, link if public.
- **Education:** degree, field, institution, year (or dates). Keep short.
- **Certifications:** only real ones, relevant first, with issuer and year.
- **Languages:** language and level (e.g. CEFR), especially when the JD requires English.

### 3.6 Language matching

- English JD: English resume.
- JD in the user's local language: local-language resume
  (`resume.local_language_resume_path` as base if it exists).
- Keep proper nouns, technology names and official product names as they are.
- Translate consistently: month abbreviations, section headings, "Present"/"Atual".
- Never mix languages inside one resume except for technical terms.

---

## Step 4: Generation and export

Pick one pipeline and keep it stable so every tailored resume looks the same.

### Option A: HTML/CSS to PDF (headless Chrome)

1. Write the resume as semantic HTML: `<h1>` name, `<p>` headline and contact, `<h2>`
   sections, `<ul><li>` bullets. Keep the DOM order equal to the reading order.
2. Minimal CSS:
   ```css
   @page { size: letter; margin: 0.5in 0.6in; }
   body { font-family: Carlito, Calibri, "Liberation Sans", Arial, sans-serif;
          font-size: 10.5pt; line-height: 1.2; color: #000; }
   h1 { font-size: 18pt; margin: 0; text-align: center; }
   h2 { font-size: 11.5pt; text-transform: uppercase; border-bottom: 1px solid #444;
        margin: 8px 0 2px; }
   ul { margin: 2px 0 4px 18px; padding: 0; }
   ```
3. Render:
   ```bash
   google-chrome --headless=new --no-sandbox --disable-gpu --no-pdf-header-footer \
     --print-to-pdf=Alex_Rivera_ExampleCorp_Backend_Engineer.pdf \
     "file://$PWD/resume.html"
   ```
   Chromium works the same way. Alternatively, WeasyPrint: `weasyprint resume.html out.pdf`.

### Option B: editable DOCX to PDF (LibreOffice)

1. Start from the master DOCX. Use real paragraph styles and list styles, not manual spacing.
2. Save the tailored copy under the new name; never overwrite the master.
3. Convert:
   ```bash
   libreoffice --headless --convert-to pdf Alex_Rivera_ExampleCorp_Backend_Engineer.docx
   ```

Avoid design-tool or image-based exports (slides, canvas tools, scanned PDFs): they often
produce text that parsers cannot extract or extract out of order.

### Verify text extraction

```bash
pdftotext -layout Alex_Rivera_ExampleCorp_Backend_Engineer.pdf -   # visual reading order
pdftotext Alex_Rivera_ExampleCorp_Backend_Engineer.pdf -          # raw extraction order
pdfinfo  Alex_Rivera_ExampleCorp_Backend_Engineer.pdf             # pages, page size
pdffonts Alex_Rivera_ExampleCorp_Backend_Engineer.pdf             # fonts embedded, not Type 3 images
```

Check:
- Every section, role, date and bullet appears, in the right order, with no missing or
  merged words.
- Contact details are present (not lost in a header/footer).
- No stray characters from icons or symbols.
- Accents and special characters survive (local-language resumes).
- Page count matches the target (1 or 2).

Also render pages to images (`pdftoppm -png -r 80 out.pdf preview`) and look at them.

Save the tailored file and its source (HTML or DOCX) in `resume/tailored/`, and record it in
the application log row.

---

### Recommendation letter (optional)

If `resume.recommendation_letter_path` is set, the user wants the letter used:

- Upload it in its own field ("Cover letter", "Additional documents", "Other") when there is one.
- With a single upload field, create a second PDF with the resume first and the letter after
  it, named `..._withLetter.pdf`, and check the text extraction again:
  ```bash
  pdfunite Alex_Rivera_ExampleCorp_Backend_Engineer.pdf letter.pdf \
    Alex_Rivera_ExampleCorp_Backend_Engineer_withLetter.pdf
  ```
- Send the resume alone when the posting asks for only a resume or sets a page limit.
- The letter has the author's name and contact details. Ask the user once whether the author
  agreed to have it sent to employers, and never put it in a public place.

---

## Step 5: Pre-submit verification checklist

Run every item. If one fails, fix and re-run the whole list.

- [ ] **ATS text extraction:** `pdftotext` output is complete, in reading order, contact info included.
- [ ] **Zero invented facts:** every employer, title, date, technology, metric, degree and
      certification is traceable to the master resume or a fact the user confirmed. Compare
      against the requirement map from Step 1.3.
- [ ] **No placeholders:** search the exported PDF or DOCX text for `[X]`, `[Y]`,
      `[number]`, `[confirm]` and other placeholders.
- [ ] **Corrections applied:** summary, bullets, letters and answers reflect all relevant
      entries in `candidate-profile.yaml` under `facts.corrections`.
- [ ] **Attribution:** each achievement appears under the correct employer.
- [ ] **Preferences:** city, cloud provider and English level wording match
      `resume.preferences`, along with any other fixed choices.
- [ ] **Employment status:** the user confirmed every role marked `Present` as current.
- [ ] **Generator output reviewed:** check any AI-generated resume or profile text
      against the master resume and the user's confirmed facts.
- [ ] **Keyword coverage:** each must-have that is a Direct Match appears at least once, in the
      JD's wording; nice-to-haves that are true appear where natural. No keyword stuffing, no
      hidden text, no gap keywords.
- [ ] **Relevance:** summary and first bullets speak to the JD's top 3 priorities; irrelevant
      old bullets trimmed unless preserving an approved bullet set.
- [ ] **Title honesty:** target title matches the role family and does not inflate seniority;
      official titles unchanged.
- [ ] **Visual check:** open the PDF and page images. No orphan heading at the bottom of a
      page, no single bullet or role header split awkwardly across pages, no overflow, no
      cramped or huge empty areas, consistent spacing.
- [ ] **Layout rules:** single column, standard headings, consistent dates, readable font size,
      1 page (or 2 for senior).
- [ ] **Language:** resume language matches the JD language; spelling consistent (US or UK English).
- [ ] **Proofreading:** no typos, no leftover placeholders (`[number]`, `[confirm]`), no text
      from another company's tailored version (wrong company name is a common mistake).
- [ ] **File:** PDF (unless DOCX requested), filename `FirstName_LastName_Company_Role.pdf`,
      ASCII, correct company and role in the name, small file size.
- [ ] **Consistency:** titles, employers, dates and years of experience match the LinkedIn
      profile and the answers filled in the application form.
- [ ] **Approval gate:** submit only under the rules in `SKILL.md` (auto-apply enabled and all
      hard filters passed); otherwise present the resume and the prepared application to the user.

### Correcting a fact everywhere

When the user corrects an employer, achievement, date, metric or title:

1. Search the master and general resumes, headers, summaries, skills, each role's bullets,
   letters, free-text answers, LinkedIn About and Experience, files in `resume/tailored/`
   and copies stored in external tools.
2. Correct every copy you have permission to edit. List any you cannot change and why.
3. When moving an achievement, verify it is **present in the new role** and **absent
   from the old role**. A mention in the summary alone is insufficient.
4. Keep previous versions in `previous/`. Re-export and check every file for delivery,
   using `pdftotext` for PDFs.
5. Record the correction in `candidate-profile.yaml` under `facts.corrections` for future
   runs and tailored copies.

---

## Quick reference: workflow

1. Confirm the job passed hard filters and dedup.
2. Gather master resume, `candidate-profile.yaml`, full JD.
3. Decompose the JD; build the requirement map (Direct / Adjacent / Gap).
4. Decide proceed or skip.
5. Tailor header, summary, skills, experience bullets, optional sections; match language.
6. Export to PDF with a stable pipeline.
7. Verify extraction, facts, keywords, visuals, file and consistency.
8. Submit or present it, wait for the confirmation, then log it with the file name.
