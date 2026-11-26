"""Fetch open roles straight from company career pages (Greenhouse, Ashby, Lever).

Usage:
  python fetch_ats.py out.json --companies companies.txt

companies.txt has one company per line as <ats>:<slug>, for example:
  greenhouse:gitlab
  ashby:supabase
  lever:toptal
The slug is the last part of the careers URL. Lines starting with # are ignored.
"""
import argparse
import html
import json
import re
import urllib.request as u


def get(url):
    try:
        req = u.Request(url, headers={"User-Agent": "Mozilla/5.0 (job-search script)"})
        return json.load(u.urlopen(req, timeout=40))
    except Exception:
        return None


def text(s):
    s = html.unescape(re.sub(r"<[^>]+>", "\n", html.unescape(s or "")))
    return re.sub(r"[ \t]+", " ", re.sub(r"\n\s*\n+", "\n", s)).strip()


def job(src, co, title, url, loc, salary, date, desc):
    return dict(src=src, company=co, title=title, url=url, loc=loc, salary=salary,
                date=date, desc=desc, seniority="")


def greenhouse(s):
    d = get(f"https://boards-api.greenhouse.io/v1/boards/{s}/jobs?content=true")
    if not d or not d.get("jobs"):
        return None
    return [job("greenhouse", s, j["title"], j["absolute_url"], (j.get("location") or {}).get("name", ""),
                "", (j.get("first_published") or j.get("updated_at") or "")[:10], text(j.get("content")))
            for j in d["jobs"]]


def ashby(s):
    d = get(f"https://api.ashbyhq.com/posting-api/job-board/{s}?includeCompensation=true")
    if not d or not d.get("jobs"):
        return None
    out = []
    for j in d["jobs"]:
        loc = j.get("location", "") + "; " + ", ".join(x.get("location", "") for x in j.get("secondaryLocations") or [])
        out.append(job("ashby", s, j["title"], j["jobUrl"], ("Remote; " if j.get("isRemote") else "") + loc,
                       (j.get("compensation") or {}).get("compensationTierSummary") or "",
                       (j.get("publishedAt") or "")[:10], j.get("descriptionPlain") or ""))
    return out


def lever(s):
    d = get(f"https://api.lever.co/v0/postings/{s}?mode=json")
    if not d or not isinstance(d, list):
        return None
    out = []
    for j in d:
        desc = ((j.get("descriptionPlain") or "") + "\n"
                + "\n".join(x["text"] + text(x["content"]) for x in j.get("lists", []))
                + (j.get("additionalPlain") or ""))
        loc = j.get("workplaceType", "") + "; " + ", ".join((j.get("categories") or {}).get("allLocations") or [])
        out.append(job("lever", s, j["text"], j["hostedUrl"], loc, str(j.get("salaryRange") or ""), "", desc))
    return out


ATS = {"greenhouse": greenhouse, "ashby": ashby, "lever": lever}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--companies", required=True)
    a = ap.parse_args()
    jobs, ok, bad = [], [], []
    with open(a.companies, encoding="utf-8") as f:
        lines = [x.strip() for x in f if x.strip() and not x.startswith("#")]
    for line in dict.fromkeys(lines):
        kind, _, slug = line.partition(":")
        fn = ATS.get(kind.strip().lower())
        res = fn(slug.strip()) if fn else None
        if res is None:
            bad.append(line)
            continue
        ok.append(f"{line}:{len(res)}")
        jobs += res
    print(len(jobs), "jobs")
    print("OK ", " ".join(ok))
    print("BAD", " ".join(bad))
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump(jobs, f, ensure_ascii=False)


if __name__ == "__main__":
    main()
