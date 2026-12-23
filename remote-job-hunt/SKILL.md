---
name: remote-job-hunt
description: Run a remote job search end to end for someone who lives outside the US and Europe (for example in Latin America) - agree the criteria, find offers that can hire from their country, keep a tracker, tailor the CV per offer, fill and send applications in the browser, then triage the inbox and prepare next steps (screening videos, AI interviews, follow-ups). Use when someone asks to find remote jobs, apply to jobs for them, build a job tracker, or check how their applications are going.
---

# Remote job hunt

Goal: real applications to offers that can hire the person from where they live, each with a tailored
CV, tracked in one place, with nothing invented and the person in control of what goes out in their name.

Read each reference when you reach its step.

## Ground rules

- **Never invent or inflate experience.** If a form asks for something you do not know, ask.
- Stop and ask whenever something is ambiguous; do not guess.
- **Passwords, CAPTCHAs, verification codes, one-time links, screening videos and AI interviews are the
  person's.** Fill everything around them and say exactly what is left.
- **No application, email or message goes out without the person's confirmation** of that send, unless
  they explicitly authorised a batch. Record what they authorised.
- Never reply, accept or schedule on the person's behalf without their confirmation, and never accept
  terms they did not authorise.
- Do not try to evade anti-bot checks. If a site blocks automation, hand it to the person.
- If a company asks about AI help, tell the truth. If it forbids AI-written answers, the person writes
  them; do not submit yours.
- Read-only on LinkedIn unless the person says otherwise.
- Keep CVs and letters in a private place; never publish personal data.

## 1. Agree the plan

Ask before searching, a few questions at a time, in the person's language:

- Target roles and seniority. Be honest: "mid + strong junior" is common for 1-4 years of experience.
- Country of residence and how they can be paid (contractor invoice, employer of record, payroll
  platform). This decides eligibility.
- Salary floor and preferred number, monthly or hourly, full-time and part-time.
- Contract types, hours and time zones they accept.
- Applications per week, and the mix of effort levels:
  - **A**, best fit: tailored CV, short personal note, look for a referral (alumni, competition or
    community networks).
  - **B**, good fit: tailored CV variant, form answers adapted to the posting.
  - **C**, volume: closest existing variant, standard answers.
- Dealbreakers, and whether to include offers with unclear eligibility (marked "unverified").
- Who clicks Submit, and which sends need confirmation one by one.

Save the agreed criteria in the tracker's project page or a local file so later sessions use them.

## 2. CV variants

Build 3-4 one-page variants with the same facts and different emphasis (for example backend, AI tooling,
full-stack, C++/simulation), with the `cv-writer` skill if available.

- Reuse the posting's hard keywords (tools, titles, methods) only when true; never copy its informal
  phrases as the person's own words.
- Check the PDF text (`pdftotext`) for ligatures such as "ﬀ": ATS parsers miss words that contain them.
  In XeLaTeX, `\setmainfont[Ligatures={TeX,NoCommon}]{...}` avoids it.
- Upload copies with a neutral name such as `Firstname_Lastname_CV.pdf`.

## 3. Find offers

1. Run `scripts/fetch_boards.py` and `scripts/fetch_ats.py`, then `scripts/filter_jobs.py` to drop wrong
   seniority, wrong roles and offers restricted to other countries (Python 3, standard library only;
   usage is at the top of each file). `--country` is an ISO code in `fetch_boards.py` and the country name
   as postings write it in `filter_jobs.py`. Edit `ROLE` and `BAD` in the filter to match the targets.
   Other sources: `references/sources.md`.
2. Read the survivors yourself and open the **employer's own page**, not only the board: boards keep
   closed offers for weeks and summarise eligibility wrongly. Confirm it is open, the eligibility
   (`references/eligibility.md`), the salary and what the application requires (account, video,
   take-home, assessment, AI interview). If you hand batches of URLs to subagents, ask for quoted
   evidence and check the quotes against the saved text.
3. Score fit 1-5 against the criteria; below 3, recommend skipping. Note missing requirements honestly.
4. Load them into the tracker (`references/tracker.md`) as "To review" and show a short ranked list.

## 4. Apply

Follow `references/applying.md`, only for what was authorised.

## 5. After applying

Follow `references/after-applying.md`.

## 6. Close each session

Report in this order: what needs the person now (with deadlines), what was sent, what changed, what is
blocked on them. The tracker is the single source of truth.
