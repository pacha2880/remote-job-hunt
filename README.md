# remote-job-hunt

An agent skill for Claude Code that runs a remote job search end to end for people who live outside the
US and Europe, for example in Latin America, where "remote" often still means "US only".

It works like a careful assistant, not a mass-apply bot:

1. **Agrees the criteria first**: roles, seniority, salary floor, contract types, how many applications
   per week, and how much effort each one deserves (levels A, B, C).
2. **Finds offers that can actually hire you**: public job-board and ATS APIs, then a filter for
   seniority, role and country restrictions, then a check of each employer's own page.
3. **Keeps one tracker** (Notion, a spreadsheet or a CSV) with states, follow-up dates and notes anyone
   can act on.
4. **Fills and sends applications in the browser** with a tailored CV, re-reading every field, and only
   what you authorised.
5. **Triages your inbox afterwards**: rejections, acknowledgements, and next steps with deadlines
   (screening videos, AI interviews, technical tasks).

Ground rules it never breaks: no invented experience; passwords, CAPTCHAs, videos and AI interviews are
yours; nothing goes out in your name without your confirmation; no anti-bot evasion.

## What's inside

```
remote-job-hunt/
  SKILL.md                        the workflow the agent follows
  references/sources.md           job boards and ATS endpoints (public JSON APIs and RSS)
  references/eligibility.md       how to tell if an offer can hire from your country
  references/tracker.md           tracker columns, states and notes
  references/applying.md          filling forms and sending emails without the usual mistakes
  references/after-applying.md    inbox triage, screening videos, AI interviews, follow-ups
  scripts/fetch_boards.py         Himalayas, Get on Board, RemoteOK, WWR, Remotive, HN "Who is hiring"
  scripts/fetch_ats.py            Greenhouse, Ashby and Lever career pages
  scripts/filter_jobs.py          first-pass filter by role, seniority and country
  scripts/companies.example.txt   sample company list for fetch_ats.py
```

## Install

```bash
git clone https://github.com/pacha2880/remote-job-hunt.git
cp -r remote-job-hunt/remote-job-hunt ~/.claude/skills/
```

Then ask Claude Code something like "find remote backend jobs I can apply to from Peru and help me
apply".

For CVs, pair it with [cv-skills](https://github.com/pacha2880/cv-skills), which writes one-page
Harvard-style CVs in LaTeX.

## Use the scripts on their own

Python 3, standard library only.

```bash
cd remote-job-hunt/remote-job-hunt/scripts
python fetch_boards.py boards.json --country BO --queries "python,backend,software engineer"
python fetch_ats.py ats.json --companies companies.example.txt
python filter_jobs.py boards.json ats.json --country Bolivia --out keep.json
```

`--country` in `fetch_boards.py` is an ISO code (used by Himalayas); in `filter_jobs.py` it is the
country name as postings write it. Edit `ROLE` and `BAD` in `filter_jobs.py` for other targets.

## Works best with

- A browser automation tool (for example Claude in Chrome) to fill forms.
- An email connector to read the inbox. Check which account it is signed in to before sending.
- A tracker connector (for example Notion).

## Credits

Some ideas come from reading open-source job-search agents, especially
[career-ops](https://github.com/career-ops-hq/career-ops) and
[ai-job-search](https://github.com/ai-job-search-dev/ai-job-search). No code was copied.

## License

MIT
