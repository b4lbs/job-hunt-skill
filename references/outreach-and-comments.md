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
   follow-up pressure.
5. **Open by saying you applied for the role and are very interested**, then add 1-2 short
   lines on fit (real experience + stack).
6. Length: LinkedIn connection notes max **300 characters**; DMs to existing connections
   can be a bit longer but keep them short.
7. Language: the contact's local language when they are from the same country as the user;
   English for international contacts.
8. One message per person. No second message unless the user asks for a follow-up draft.
9. Run every draft through the anti-slop check (section 3).

### Templates (English)

Connection note (<= 300 chars):
```
Hi [Name], I applied for the [Role] position at [Company] and I'm very interested in it. I have [X]+ years with [stack], including [one real, relevant result]. I'd be glad to connect.
```

DM to an existing connection:
```
Hi [Name], thanks for connecting. I applied for the [Role] role at [Company] and I'm very interested in it. My background is [X]+ years of [backend/full stack] work with [stack], most recently [one real, relevant result]. Happy to share anything else that helps.
```

### Templates (Portuguese, for same-country contacts)

Connection note (<= 300 chars):
```
Oi [Nome], me candidatei à vaga de [Cargo] na [Empresa] e tenho muito interesse. Tenho [X]+ anos com [stack], incluindo [um resultado real e relevante]. Seria ótimo me conectar com você.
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
- 2-4 sentences. No links, no "DM me", no self-promotion.
- English for international posts.

Good:
```
The point about take-home tests taking a whole weekend is real. In my last process, a 3-hour pairing session told both sides more than a week-long project would, and I could ask questions about their codebase directly.
```

Bad (generic / AI-sounding):
```
Great insights! 🚀 This is not just about hiring, it's about building connections. Thoughts?
```

## 4. Anti-slop / humanizer rules

Apply to every LinkedIn comment, reply, DM, connection note, and profile text.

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
`https://github.com/Jakeschincariol/linkedin-agent-skill` (`skills/li-human/`):
1. `python3 humanize.py draft.txt -o clean.txt --report` cleans characters and typography and
   lists structural tells; rewrite flagged tells by hand.
2. `python3 detect.py draft.txt clean.txt` scores before/after. A common pass bar is an
   overall score of 70+ with no check below 55.
3. Show the user the text together with its score.
These are local heuristics, not proof that a text is "undetectable".

## 5. Safety and approval gates

| Action | Default |
|---|---|
| Search, triage, prepare resumes and answers | Automatic |
| Submit application | Only if `automation.auto_apply: true` and all hard filters pass |
| Connection invite without note | Only if `automation.auto_connect: true` |
| Comment on a post | Only if `automation.auto_comment: true` and humanizer passed |
| DM, InMail, connection note, referral request, follow-up | Always draft, needs explicit OK |
| Public post or HN "Who wants to be hired?" entry | Always needs explicit OK; off unless enabled |
| Profile edits | Propose drafts; user applies or approves |

Never invent metrics, experience, titles or salary history in any text.
