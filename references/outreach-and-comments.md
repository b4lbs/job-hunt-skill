# Outreach, comments and writing rules

All texts here are **drafts**. Nothing is sent or posted without the user's explicit OK,
except routines the user explicitly automated (see approval gates at the end).

## 1. Post-application outreach

Use after applying, to get the application noticed by a recruiter or hiring manager.

Rules:

1. **Only contact people at companies where the user actually applied.** Check
   `applications-log.csv` first. No cold outreach to companies without an application.
2. Target, in order: the recruiter/talent acquisition person for the role, the hiring
   manager or engineering manager, then founders at small startups.
3. **Never ask for a call** in the first message.
4. Tone: direct, polite, not pushy. No flattery, no "I hope this finds you well", no
   follow-up pressure. At most one small request per message.
5. **Open by saying you applied for the role**, then add 1-2 short lines on fit (real
   experience + stack, or one real story that matches the posting).
6. Length: LinkedIn connection notes max **200 characters** on a free account, 300 with
   Premium (`browser.linkedin_premium`). Free accounts get only a few notes per month, so save
   them for the best jobs. Otherwise invite without a note and write after the person accepts.
   DMs to existing connections can be a bit longer but keep them short.
7. Language: the contact's local language when they are from the same country as the user;
   English for international contacts.
8. One person gets one conversation, in this order. Draft only the next step, and stop as soon
   as they answer or show no interest:

   | Message | When | Content |
   |---|---|---|
   | Invite note (optional) | first contact | concrete reference and who the user is; no request |
   | First message | about a day after they accept | link to the role, one real proof, one small request |
   | Follow-up 1 | about 4 days later | something new; with nothing new, do not write it |
   | Follow-up 2 | about 10 days later | closes politely; it is the last one |

9. Respect `facts.confidential`. For example, tell a security incident story without naming
   the employer.
10. Check every draft against section 4.

To find the people, use public sources only: the posting, the company's team page and public
profiles. Up to three per job: hiring or engineering manager, recruiter, one engineer on the
team. Record name, role, profile link, job and draft in `logs/outreach-drafts/<date>.md`.

### Templates (English)

Connection note (<= 200 chars after filling it in):
```
Hi [Name], I applied for the [Role] role at [Company]. I've worked [X] years with [stack], most recently [one real result]. Glad to connect.
```

DM to an existing connection:
```
Hi [Name], thanks for connecting. I applied for the [Role] role at [Company] and I'm very interested in it. My background is [X]+ years of [backend/full stack] work with [stack], most recently [one real, relevant result]. Happy to share anything else that helps.
```

### Templates (Portuguese, for same-country contacts)

Connection note (<= 200 chars after filling it in):
```
Oi [Nome], me candidatei à vaga de [Cargo] na [Empresa]. Trabalho há [X] anos com [stack], e mais recentemente [um resultado real]. Bom me conectar com você.
```

DM to an existing connection:
```
Oi [Nome], obrigado por conectar. Me candidatei à vaga de [Cargo] na [Empresa] e tenho muito interesse. Trabalho há [X]+ anos com [stack], e mais recentemente [um resultado real e relevante]. Se ajudar, posso mandar mais detalhes.
```

## 2. Referral requests

Ask for referrals only from people who know the user's work (former colleagues, managers,
classmates), and only for companies where the user applied or wants to apply.

English:
```
Hi [Name], hope you're doing well. I applied for the [Role] position at [Company] and I'm very interested. If you feel comfortable, would you be open to referring me or pointing me to the right person? I can send my resume and the job link.
```

Portuguese:
```
Oi [Nome], tudo bem? Me candidatei à vaga de [Cargo] na [Empresa] e tenho muito interesse. Se você se sentir à vontade, poderia me indicar ou me dizer quem é a pessoa certa? Posso mandar meu currículo e o link da vaga.
```

Follow-up after 5-7 business days without answer (draft, only if the user wants it):
```
Hi [Name], just checking if you saw my note about the [Role] role at [Company]. No worries if not, thanks anyway.
```

## 3. Comments on recruiter posts

- Comment only on posts by recruiters, talent acquisition, hiring managers or engineering
  managers that relate to hiring or to the user's field.
- React to something specific in the post: a detail, a question the author asked, a real
  experience that fits.
- 2-4 sentences, one idea. No links, no "DM me", no self-promotion.
- No salary, pay range or money, even when the post gives a range. Talk about the stack, the
  work or the point the author made.
- Keep interest in the job implicit. A useful comment brings people to the profile; asking for
  the job in public reads as spam.
- Do not overstate experience, and respect `facts.confidential`.
- English for international posts.
- If the text would fit another post on the same topic, rewrite it.

Pick the type that fits the post:

| Type | When |
|---|---|
| Experience | the user has done what the post describes |
| Number | a confirmed metric supports the point |
| Real question | the post skipped the hard part |
| Missing case | the post is right but incomplete |
| Disagreement | there is a real point of agreement to state first |
| Correction | there is a factual error and the source is certain |
| One line | one short, true sentence is enough |

Good:
```
The point about take-home tests taking a whole weekend is real. In my last process, a 3-hour pairing session told both sides more than a week-long project would, and I could ask questions about their codebase directly.
```

Bad (generic / AI-sounding):
```
Great insights! 🚀 This is not just about hiring, it's about building connections. Thoughts?
```

## 4. Anti-slop writing rules

Apply to every LinkedIn comment, reply, DM, connection note, and profile text. The goal is text
that is true, specific and sounds like the user.

- No em dashes (—) or en dashes used as punctuation; use commas or periods.
- No invisible or zero-width characters; straight quotes, normal ellipsis.
- No corporate slop words: delve, leverage, robust, seamless, cutting-edge, game-changer,
  passionate, thrilled, excited to announce, synergy, elevate, unlock, empower, journey,
  landscape, "in today's fast-paced world".
  - Portuguese: "no mundo atual", "cenário em constante evolução", "alavancar", "robusto",
    "potencializar", "jornada", "divisor de águas", "vale ressaltar", "em suma".
- No structural tells: "not just X, it's Y" / "não é apenas X, é Y", reflexive triads,
  one-word rhetorical questions ("The result?"), engagement bait ("Thoughts?",
  "Agree?", "Concorda?"), rocket/fire/sparkle emoji, hashtag walls.
- Vary sentence length; avoid bullets or sentences that all have the same rhythm.
- Be specific: names of tools, real numbers, real situations.

Optional tooling: the MIT-licensed `li-human` scripts from
`https://github.com/Jakeschincariol/linkedin-agent-skill` (`skills/li-human/`).
`python3 humanize.py draft.txt -o clean.txt --report` lists odd characters, clichés and
structural tells line by line. Its word list is English, so check other languages by hand.

Use it as a diagnosis, not as a gate. Do not require a minimum score or rewrite a good sentence
to raise one: a number cannot tell whether the text is true, specific or in the user's voice.
When the user asks for a diagnosis of their own text, list the findings and leave the text
unchanged until they choose what to edit.

## 5. Safety and approval gates

| Action | Default |
|---|---|
| Search, triage, prepare resumes and answers | Automatic |
| Submit application | Only if `automation.auto_apply: true` and all hard filters pass |
| Connection invite without note | Only if `automation.auto_connect: true` |
| Comment on a post | Only if `automation.auto_comment: true` and it follows sections 3 and 4 |
| DM, InMail, connection note, referral request, follow-up, email reply | Always draft, needs explicit OK |
| Public post or HN "Who wants to be hired?" entry | Always needs explicit OK; off unless enabled |
| Profile edits | Propose drafts; user applies or approves |

Never invent metrics, experience, titles or salary history in any text.
