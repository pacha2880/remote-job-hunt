---
name: remote-job-hunt
description: Run a remote job search end to end for someone who lives outside the US and Europe (for example in Latin America) - agree the criteria, find offers that can actually hire from their country, keep a tracker, tailor the CV per offer, fill and send applications in the browser, then triage the inbox and prepare the next steps (screening videos, AI interviews, follow-ups). Use when someone asks to find remote jobs, apply to jobs for them, build a job tracker, or check how their applications are going.
---

# Remote job hunt

Goal: real applications sent to offers that can hire the person from where they live, each one with a
tailored CV, tracked in one place, without inventing anything and without the person losing control of
what goes out in their name.

Read the reference files when you reach their step:

- `references/sources.md`: where to search and the public APIs behind each board.
- `references/eligibility.md`: how to tell whether an offer can hire from the person's country.
- `references/tracker.md`: the tracker's columns, states and follow-up dates.
- `references/applying.md`: filling forms, emails, and the mistakes that cost the most.
- `references/after-applying.md`: inbox triage, screening videos, AI interviews, rejections.

Scripts in `scripts/` fetch and filter offers (Python 3, standard library only).

## 1. Understand the goal, then agree the plan

Ask before searching, a few questions at a time, in the person's language. Stop and ask whenever
something is ambiguous; do not guess.

1. Target roles and seniority (be honest: "mid + strong junior" is common for 1-4 years of experience).
2. Country of residence and how they can be paid (contractor invoice, employer of record, payroll
   platform). This decides eligibility.
3. Salary: a floor and a preferred number, monthly or hourly, full-time and part-time. If an offer
   shows no range, propose a number and let the person confirm it.
4. Contract types, hours and time zones they accept.
5. How many applications per week, and the mix of effort (see levels below).
6. Dealbreakers, and whether to include offers whose eligibility is unclear (mark them "unverified").
7. Their policy on AI help: if a company asks, tell the truth; if a company forbids AI-written answers,
   the person writes those answers.
8. Who clicks Submit, and which sends need their confirmation one by one.

Levels of effort per offer:

- **A**: best fit. Tailored CV, short personal note, look for a referral (alumni, competition or
  community networks).
- **B**: good fit. Tailored CV variant, form answers adapted to the posting.
- **C**: volume. Closest existing CV variant, standard answers.

Write the agreed criteria down (in the tracker's project page or a local file) so later sessions use them.

## 2. Ground rules (they hold for the whole task)

- **Never invent or inflate experience.** If a form asks for something you do not know, ask.
- **Passwords, CAPTCHAs, verification codes, one-time links, screening videos and AI interviews are the
  person's.** Fill everything around them and tell them exactly what is left.
- **No application, email or message goes out without the person's confirmation** of that send, unless
  they explicitly authorised a batch. Record what they authorised.
- Do not try to evade anti-bot checks. If a site blocks automation, hand it to the person.
- Read-only on LinkedIn unless the person says otherwise.
- Keep CVs and letters in a private place; never publish personal data.

## 3. CV variants

Build 3-4 one-page variants that share the same facts with different emphasis (for example backend,
AI tooling, full-stack, C++/simulation). If the `cv-writer` skill is available, use it. Tailor per offer
only for levels A and B. Rules that matter for applications:

- Reuse the posting's hard keywords (tools, titles, methods) only when they are true; never copy its
  informal phrases as the person's own words.
- Check the PDF text (`pdftotext`) for broken ligatures such as "ﬀ": ATS parsers miss words that
  contain them. In XeLaTeX, `\setmainfont[Ligatures={TeX,NoCommon}]{...}` avoids it.
- Upload copies with a neutral name such as `Firstname_Lastname_CV.pdf`.

## 4. Find offers

1. Run `scripts/fetch_boards.py` and `scripts/fetch_ats.py` (see `references/sources.md`).
2. Run `scripts/filter_jobs.py` to drop wrong seniority, wrong roles and offers restricted to other
   countries.
3. Read the survivors yourself. For each candidate, open the **employer's own page**, not only the
   board: confirm it is still open, the eligibility, the salary and what the application requires
   (video, take-home, account). Boards keep closed offers for weeks.
4. Score fit 1-5 against the criteria; below 3, recommend skipping. Note missing requirements honestly.
5. Load them into the tracker as "To review" and show the person a short ranked list.

Subagents help with verification at scale: give each one a batch of URLs and ask for quoted evidence
(location, salary, requirements) so you can check the quotes against the saved text.

## 5. Apply

Follow `references/applying.md`. Per offer: pick the CV variant, fill the form, re-read every field
before submitting, submit only what was authorised, confirm the site's success message or email, and
update the tracker the same minute.

## 6. After applying

Follow `references/after-applying.md`: read the inbox, update states, surface the next steps with
deadlines (videos and AI interviews often expire in 24-72 hours), and set follow-up dates.

## 7. Close each session

Report in this order: what needs the person now (with deadlines), what was sent, what changed, what is
blocked on them. Keep the tracker as the single source of truth.
