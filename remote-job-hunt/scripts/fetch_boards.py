"""Fetch remote job offers from public job-board APIs into one JSON file.

Usage:
  python fetch_boards.py out.json --country BO --queries "python,backend,software engineer"

Sources: Himalayas (filtered by country), Get on Board, RemoteOK, We Work Remotely,
Remotive and the latest Hacker News "Who is hiring" thread. Standard library only.
"""
import argparse
import datetime as dt
import html
import json
import re
import time
import urllib.parse as up
import urllib.request as u
import xml.etree.ElementTree as ET

UA = {"User-Agent": "Mozilla/5.0 (job-search script)"}


def get(url, raw=False, tries=3, wait=3):
    err = None
    for _ in range(tries):
        try:
            b = u.urlopen(u.Request(url, headers=UA), timeout=40).read()
            return b if raw else json.loads(b)
        except Exception as e:  # network errors and rate limits
            err = e
            time.sleep(wait)
    print("ERR", url[:90], err)
    return None


def text(s):
    s = re.sub(r"<[^>]+>", "\n", s or "")
    s = html.unescape(s)
    return re.sub(r"[ \t]+", " ", re.sub(r"\n\s*\n+", "\n", s)).strip()


def iso(t):
    return dt.datetime.fromtimestamp(t, dt.timezone.utc).date().isoformat() if t else ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--country", default="", help="ISO code for Himalayas, e.g. BO, PE, CO")
    ap.add_argument("--queries", default="backend,python,software engineer,full stack,ai engineer")
    ap.add_argument("--pages", type=int, default=3)
    a = ap.parse_args()
    jobs = []

    def add(src, co, ti, url, loc, sal, date, desc, sen=""):
        jobs.append(dict(src=src, company=co, title=ti, url=url, loc=loc, salary=sal,
                         date=date, desc=text(desc), seniority=sen))

    def count(name, n):
        print(name, len(jobs) - n)
        return len(jobs)

    n = 0
    for q in [x.strip() for x in a.queries.split(",") if x.strip()]:
        for p in range(1, a.pages + 1):
            params = dict(q=q, page=p)
            if a.country:
                params["country"] = a.country
            d = get("https://himalayas.app/jobs/api/search?" + up.urlencode(params), wait=12)
            if not d or not d.get("jobs"):
                break
            for j in d["jobs"]:
                sal = (f"{j.get('minSalary')}-{j.get('maxSalary')} {j.get('currency', '')} "
                       f"{j.get('salaryPeriod', '')}") if j.get("minSalary") else ""
                loc = ", ".join(x if isinstance(x, str) else x.get("name", "")
                                for x in (j.get("locationRestrictions") or []))
                pub = j.get("pubDate")
                add("himalayas", j.get("companyName"), j["title"],
                    j.get("applicationLink") or j.get("guid"), loc, sal,
                    iso(pub if isinstance(pub, (int, float)) else 0), j.get("description"),
                    ", ".join(j.get("seniority") or []))
            time.sleep(1)
    n = count("himalayas", n)

    for j in (get("https://remoteok.com/api") or [])[1:]:
        sal = f"{j.get('salary_min')}-{j.get('salary_max')} USD/year" if j.get("salary_min") else ""
        add("remoteok", j.get("company"), j.get("position"), j.get("url"), j.get("location"), sal,
            (j.get("date") or "")[:10], j.get("description"))
    n = count("remoteok", n)

    for cat in ("programming", "machine-learning-ai", "sysadmin-devops-qa"):
        for p in range(1, 5):
            d = get(f"https://www.getonbrd.com/api/v0/categories/{cat}/jobs?per_page=50&page={p}"
                    "&expand=%5B%22company%22%5D")
            if not d or not d.get("data"):
                break
            for j in d["data"]:
                at = j["attributes"]
                if at.get("remote_modality") not in ("fully_remote", "remote_local"):
                    continue
                co = ((at.get("company") or {}).get("data") or {}).get("attributes", {}).get("name", "")
                sal = f"{at.get('min_salary')}-{at.get('max_salary')} USD/month" if at.get("min_salary") else ""
                desc = "\n".join(str(at.get(k) or "") for k in
                                 ("description", "projects", "functions", "desirable", "benefits"))
                sen = str((at.get("seniority") or {}).get("data", {}).get("id", ""))
                add("getonbrd", co, at["title"], (j.get("links") or {}).get("public_url"),
                    f"{at.get('remote_modality')}; {at.get('countries')}", sal,
                    iso(at.get("published_at")), desc, sen)
    n = count("getonbrd", n)

    b = get("https://weworkremotely.com/remote-jobs.rss", raw=True)
    if b:
        for it in ET.fromstring(b).iter("item"):
            g = lambda k: it.findtext(k) or ""
            co, _, ti = g("title").partition(":")
            add("wwr", co.strip(), ti.strip(), g("link"), g("region"), "", g("pubDate"),
                g("description"), g("category"))
    n = count("wwr", n)

    d = get("https://remotive.com/api/remote-jobs?category=software-dev") or {"jobs": []}
    for j in d["jobs"]:
        add("remotive", j["company_name"], j["title"], j["url"], j["candidate_required_location"],
            j.get("salary"), j["publication_date"][:10], j["description"])
    n = count("remotive", n)

    d = get("https://hn.algolia.com/api/v1/search_by_date?tags=story,author_whoishiring&hitsPerPage=6")
    threads = [x for x in (d or {}).get("hits", []) if "Who is hiring" in x["title"]]
    if threads:
        h = threads[0]
        print(h["title"])
        for p in range(6):
            d = get(f"https://hn.algolia.com/api/v1/search?tags=comment,story_{h['objectID']}"
                    f"&hitsPerPage=200&page={p}")
            if not d or not d["hits"]:
                break
            for c in d["hits"]:
                if str(c.get("parent_id")) != h["objectID"]:
                    continue
                t = text(c["comment_text"])
                first = t.split("\n")[0]
                if "REMOTE" in t.upper():
                    add("hn", first.split("|")[0].strip()[:60], first[:140],
                        f"https://news.ycombinator.com/item?id={c['objectID']}", first[:200], "",
                        c["created_at"][:10], t)
    n = count("hn", n)

    seen = {}
    for j in jobs:
        k = (re.sub(r"\W", "", (j["company"] or "").lower()), re.sub(r"\W", "", (j["title"] or "").lower()))
        seen.setdefault(k, j)
    jobs = list(seen.values())
    print("unique", len(jobs))
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump(jobs, f, ensure_ascii=False)


if __name__ == "__main__":
    main()
