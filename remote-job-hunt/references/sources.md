# Where to search

Prefer public JSON APIs and RSS feeds over scraping pages. All of these worked without a key in
November 2026; check them again if one returns nothing.

## Job boards

| Board | Endpoint | Notes |
|---|---|---|
| Himalayas | `https://himalayas.app/jobs/api/search?country=XX&q=python&page=1` | `country` is an ISO code and filters to offers open to that country. Best single source for LATAM. Rate-limits fast: sleep between calls and retry after ~10 s. |
| Get on Board | `https://www.getonbrd.com/api/v0/categories/programming/jobs?per_page=50&page=1&expand=["company"]` | Latin American board. Keep `remote_modality` `fully_remote` (or `remote_local` if the country matches). Seniority ids 4-5 are senior. Categories: `programming`, `machine-learning-ai`, `sysadmin-devops-qa`. |
| RemoteOK | `https://remoteok.com/api` | First element is a legal notice; skip it. |
| We Work Remotely | `https://weworkremotely.com/remote-jobs.rss` | Title is "Company: Role"; `region` tells eligibility. |
| Remotive | `https://remotive.com/api/remote-jobs?category=software-dev` | `candidate_required_location` is the eligibility field. |
| Hacker News "Who is hiring" | `https://hn.algolia.com/api/v1/search_by_date?tags=story,author_whoishiring` then `search?tags=comment,story_<id>` | Top-level comments only. Many say "REMOTE (US)": read them. Applying is usually by email. |

## Company career pages (ATS)

Many companies publish their openings through an ATS with a public API. Build a list of company slugs
that hire remotely and query them directly:

| ATS | Endpoint |
|---|---|
| Greenhouse | `https://boards-api.greenhouse.io/v1/boards/<slug>/jobs?content=true` |
| Ashby | `https://api.ashbyhq.com/posting-api/job-board/<slug>?includeCompensation=true` |
| Lever | `https://api.lever.co/v0/postings/<slug>?mode=json` |
| Workable | `https://apply.workable.com/api/v3/accounts/<slug>/jobs` (POST) |

The slug is the last part of the company's careers URL (`jobs.ashbyhq.com/<slug>`). A 404 means a wrong
slug or a different ATS.

## Other channels worth a manual look

- Staffing and talent platforms that hire contractors across LATAM (they often run the whole process
  with a screening video or an AI interview).
- AI training and evaluation platforms (paid per task or per hour; they value competition records,
  domain expertise and English).
- The person's own networks: university, competitive programming, open source, former colleagues.
  A referral beats ten cold applications.

## Keep a copy

Save each posting's text when you shortlist it (`ofertas/<company>-<role>.txt`). Postings disappear,
and you will need the text for the cover note, the interview and to check what you claimed.
