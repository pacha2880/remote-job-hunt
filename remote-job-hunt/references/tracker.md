# The tracker

One row per offer, in a database the person already uses (Notion, Airtable, a spreadsheet or a CSV).
Create it once and reuse it every session.

## Columns

| Column | Type | Notes |
|---|---|---|
| Company | title | |
| Role | text | |
| Link | url | The employer's page when possible |
| Source | text | Board or contact it came from |
| State | select | See below |
| Level | select | A / B / C |
| Score | number | Fit 1-5; below 3 means skip |
| Eligibility | select | LATAM / Americas / Worldwide / Other |
| Hires in the country | select | Confirmed / Unclear / Excluded |
| Salary | text | As written in the posting, plus what was asked in the form |
| CV variant | select | Which version was sent |
| Missing requirements | text | Honest gaps |
| Published | date | |
| Sent | date | |
| Follow-up | date | Sent + 7-10 days, or the deadline of the next step |
| Contact | text | Recruiter name and email when known |
| Notes | text | What was answered in the form, what is pending and for whom |
| Discard reason | text | |

## States

`To review` → `Approved` → `Sent` → `Interview` → `Offer`, plus `Rejected` (by the company) and
`Discarded` (by us, with a reason: closed, ineligible, requires a video we will not make, etc.).

## Notes column: write it so anyone can act on it

Good: "Sent 25/11 via Ashby, confirmation email. They asked for a 2-minute video (email 'Next step...').
The person records it. Answered: 9-17 EST yes, SMS yes."

Bad: "done, video pending".
