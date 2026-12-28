# LinkedIn browser execution

This playbook tells the assistant **how** to carry out LinkedIn actions in a real browser:
connection invites, comments and approved messages. The rules about **what** to do (who to
invite, how to write comments, approval gates) stay in `references/routines-playbook.md` and
`references/outreach-and-comments.md`. This file adds the browser steps on top of them.

**Account risk.** LinkedIn does not allow third-party software or extensions that automate
activity on its site (https://www.linkedin.com/help/linkedin/answer/90586) and can restrict or
close accounts for it. Slow pacing lowers the risk but does not make it allowed. Explain this
once before the first automated run and let the user choose. Chat-only mode, where the user
clicks, avoids it.

**Not for job search.** Never search for jobs in the signed-in browser. Use the public search in
`references/platforms-and-filters.md`, which does not use up the account's search limit.

If no browser tool is available (`browser.driver: "none"`, or a chat-only assistant such as
the regular ChatGPT or Claude web/phone app), run in **chat-only mode**: do the research you
can, prepare the drafts, and give the user a numbered checklist of what to click and paste.
See section 7.

## 1. Persistent logged-in browser profile

- The browser must use a **persistent profile** that stays signed in to LinkedIn between runs.
  A fresh, empty browser looks like a new device to LinkedIn and often triggers 2FA, email
  codes or captchas.
- The **user signs in manually once**, in that browser profile, and completes any verification
  themselves. From then on the assistant reuses the saved session.
- The assistant **never types, stores, prints or asks for the LinkedIn password**, and never
  reads, copies or exports cookies, session tokens or local storage.
- Keep this profile separate from other automation if possible (for example a dedicated
  `--user-data-dir`), and do not share it with other people.

## 2. Pre-flight check (every run)

1. Read `candidate-profile.yaml`: `browser.driver`, `browser.pacing_seconds`,
   `browser.stop_on_warning`, and the `automation` flags.
2. If `browser.driver` is `none` or no browser tool is connected, switch to chat-only mode
   (section 7) and say so.
3. Open `https://www.linkedin.com/feed/`.
4. Confirm you are signed in as the user: the feed loads and the profile menu shows the
   user's name. Note the user's profile URL if needed for the comments dedup page.
5. **Stop immediately** and ask the user to sign in manually if any of these happens:
   - redirect to `/login`, `/uas/login`, `/authwall` or `/checkpoint`;
   - a captcha, "verify you're human", phone/email code or ID verification screen;
   - a signed-out page or a different account than the user's.
6. Do not try to get past a sign-in, verification or captcha screen yourself.

## 3. Connections (UI flow)

Only send invites automatically if `automation.auto_connect: true`. Otherwise prepare the
list of people and ask the user.

1. **Live dedup.** Open `https://www.linkedin.com/mynetwork/invitation-manager/sent/`, write down
   the total shown there, and note who already has a pending invite. Also load `logs/connections-log.csv` and any skip list.
2. **Search.** Use People search with the keywords from
   `references/routines-playbook.md` (recruiters, talent acquisition), filter by
   **2nd** and **3rd** degree connections and by the target regions in
   `location_preferences.target_recruiter_regions`.
3. **Open the profile** of each candidate. Skip if the profile shows "Pending", "1st"
   (already connected), only "Follow", or if the person is in the log or skip list.
4. **Click Connect.** On some profiles the button is under **More > Connect**.
5. **Click "Send without a note".** This routine never adds a note. If LinkedIn asks for the
   person's email address to connect, close the dialog and skip that person.
6. **Confirm visually** that the button changed to **Pending** (or an "Invitation sent"
   message appeared). Only count it as sent after this confirmation.
7. **Pause** a random number of seconds between invites, using `browser.pacing_seconds`
   (default `[8, 20]`). Do not send invites in a fast burst.
8. **Log** each invite to `logs/connections-log.csv`:
   `date,name,headline,company,profile_url,region,status=pending`.
9. Stop at the daily count in `routines.connections_daily.count` (default 20), or when
   `weekly_cap` is reached.
10. **Check the total.** Reload the sent invitations page. The increase should match the number
    you logged. If it does not, find out why before reporting.

## 4. Comments (UI flow)

1. **Live dedup.** Open `https://www.linkedin.com/in/<you>/recent-activity/comments/` and
   check `logs/comments-log.md` so you never comment twice on the same post.
2. Find candidate posts as described in `references/routines-playbook.md`, section 2.
3. **Open the post** and read it fully before drafting.
4. Draft the comment (2 to 4 sentences, specific to the post) and **check it against the
   writing rules** in `references/outreach-and-comments.md`, sections 3 and 4.
5. **Publish only if** `automation.auto_comment: true` and the comment follows the rules, or
   if the user approved that exact comment. Otherwise show the drafts.
6. Click the comment box, type the approved text, and click **Comment** / **Post**.
7. **Confirm** the comment appears under the post with the user's name.
8. Pause a random number of seconds from `browser.pacing_seconds` between comments.
9. **Log** to `logs/comments-log.md`: date, post author, post URL, comment text.

## 5. Messages / DMs (strictly approval-gated)

DMs, InMails and connection notes are **always drafts**. Send only after the user gave an
explicit OK on the **exact final text**. If the user edits the draft, the edited version is
the approved one; if anything changes after approval, ask again.

1. Confirm the approved text and recipient are clear. Follow the outreach rules in
   `references/outreach-and-comments.md` (only companies where the user applied, one message
   per person, no call request in the first message).
2. **Open the recipient's profile.**
3. Check the connection degree:
   - **1st-degree** (connected): click **Message**, which opens the message box or thread.
   - **2nd/3rd-degree** (not connected): a message would need InMail (paid) or a connection
     request with a note. Use **Connect > Add a note** only if the user explicitly approved a
     connection note. The limit is **200 characters** on a free account and 300 with Premium.
     Free accounts can add a note to only a few invites per month (LinkedIn's own pages say 3
     or 5), so keep notes for the best jobs. If the approved text is too long, do not cut it
     yourself, ask the user.
   - If there is no way to message without paying or using InMail credits, stop and tell the user.
4. **Read the existing thread first.** If the approved message (or a very similar one) is
   already there, or the person replied, do not send. Report it to the user instead.
5. Paste the approved text exactly, without rewriting it, and click **Send**.
6. **Verify** the sent message bubble appears in the thread with the approved text.
7. **Log** the timestamp, recipient, profile URL, channel (DM or connection note) and the
   exact text sent, for example in `logs/outreach-drafts/` or the outreach log the user uses.
8. Pause a random number of seconds from `browser.pacing_seconds` between messages.

## 6. Hard safety stops

Stop the **entire run** immediately, log what happened, and tell the user if you see:

- HTTP 429 or a "too many requests" page;
- a weekly invitation limit banner or "You've reached the weekly invitation limit";
- a captcha or any verification screen;
- an "unusual activity" warning, restriction notice or account review message;
- a redirect to `/login` or `/checkpoint`;
- any unexpected modal, error or page you do not recognize.

When `browser.stop_on_warning` is `true` (the default), never dismiss these and continue.
Do not retry in a loop. Wait for the user to decide.

Never:

- scrape, copy or export cookies, tokens or browser storage;
- call undocumented or private LinkedIn APIs, or use scripts that bypass the normal UI;
- use tools that hide automation or fake human behavior beyond normal pacing;
- exceed the daily volumes in `references/routines-playbook.md`.

## 7. Chat-only mode (no browser tool)

When the assistant cannot control a browser, it still runs the full playbook as an assistant:

1. **Audit:** review the user's LinkedIn profile text (pasted or exported) with
   `references/linkedin-profile-guide.md` and list the changes to make.
2. **Tailor:** write a tailored resume for a job link or description with
   `references/tailored-resume-guide.md`.
3. **Draft:** write connection lists, comments, DMs and outreach drafts.
4. **Checklist:** give step-by-step instructions the user follows by hand, for example:
   "1. Open this search link. 2. For each person below, click Connect, then Send without a
   note. 3. Tell me who you invited so I can update the log."
5. Ask the user to report what they sent, so the logs stay up to date.

In chat-only mode the user clicks every button and presses Send themselves.
