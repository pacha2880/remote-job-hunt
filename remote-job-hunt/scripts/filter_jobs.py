"""Filter fetched offers down to the ones worth reading.

Usage:
  python filter_jobs.py boards.json ats.json --country Bolivia --out keep.json

Drops: titles outside the target roles, senior/lead/manager titles, offers restricted to other
countries ("US only", "must be authorized to work in the US", ...). Keeps offers that mention the
country, LATAM, the Americas or worldwide, plus plain "Remote" offers with no other country named.
Edit ROLE and BAD to match the person's targets. This is a first pass: read every survivor.
"""
import argparse
import json
import re
from collections import Counter

ROLE = re.compile(r"\b(software|backend|back-end|full[- ]?stack|python|c\+\+|integrations?|api|forward deployed|"
                  r"solutions? engineer|implementation engineer|simulation|robotics|ai engineer|llm|"
                  r"machine learning engineer|applied ai|developer|desarrollador|programador|ingenier|"
                  r"problem setter|coding|evaluator|agent engineer|product engineer|algorithm)\b", re.I)
BAD = re.compile(r"\b(senior|sr\.?|staff|principal|lead|manager|director|head|vp|architect|arquitecto|chief|"
                 r"intern|internship|l[ií]der|sales|account|recruiter|designer|marketing|wordpress|salesforce|"
                 r"ios|android|flutter|php|laravel|drupal|shopify|unity|game|qa|devops|sre|security|sap|cobol)\b", re.I)
RESTRICTED = re.compile(r"(must be (based|located|authorized)[^.\n]{0,40}(united states|u\.?s\.?a?\b|canada|uk|"
                        r"europe|eu\b)|authorized to work in the (u\.?s|united states)|us[- ]only|usa only|"
                        r"only us|security clearance|u\.s\. citizen|us citizen)", re.I)
OPEN = r"(latam|latin america|latinoam[eé]rica|am[eé]rica latina|south america|americas|worldwide|anywhere|" \
       r"any country|global(ly)? remote|work from anywhere|any location)"
OTHER = re.compile(r"\b(usa|united states|u\.s\.|us|canada|uk|united kingdom|london|germany|berlin|france|"
                   r"spain|india|poland|ireland|europe|emea|apac|australia|singapore|japan|israel|new york|"
                   r"san francisco|toronto|netherlands|sweden|portugal|romania|philippines|brazil|brasil|"
                   r"mexico|méxico|argentina|chile|colombia|per[uú]|uruguay|costa rica)\b", re.I)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inputs", nargs="+")
    ap.add_argument("--country", required=True, help="Country name as written in postings, e.g. Bolivia")
    ap.add_argument("--out", default="keep.json")
    a = ap.parse_args()
    open_re = re.compile(rf"\b({re.escape(a.country)}|{OPEN})\b", re.I)
    jobs = []
    for f in a.inputs:
        with open(f, encoding="utf-8") as fh:
            jobs += json.load(fh)

    keep, why = [], Counter()
    for j in jobs:
        t, loc, d = j.get("title") or "", j.get("loc") or "", j.get("desc") or ""
        hn = j["src"] == "hn"
        if not hn and not ROLE.search(t):
            why["role"] += 1
            continue
        if not hn and BAD.search(t):
            why["seniority/other"] += 1
            continue
        sen = j.get("seniority") or ""
        if j["src"] == "himalayas" and sen and not re.search("mid|entry|junior", sen, re.I):
            why["seniority"] += 1
            continue
        if j["src"] == "getonbrd" and sen in ("4", "5"):
            why["seniority"] += 1
            continue
        j["years"] = sorted({int(x) for x in re.findall(r"\b(\d{1,2})\+?\s*(?:years?|yrs|años)", d, re.I)
                             if int(x) < 20})
        if j["src"] == "himalayas":
            if loc and a.country.lower() not in loc.lower():
                why["himalayas: country not listed"] += 1
                continue
            st = "listed" if loc else "empty"
        elif hn:
            if not open_re.search(d):
                why["hn: no LATAM/worldwide"] += 1
                continue
            st = "hn"
        elif open_re.search(loc):
            st = "location"
        elif re.search("remote", loc, re.I) and not OTHER.search(loc):
            st = "remote"
        elif open_re.search(d) and re.search("remote", loc + t, re.I) and not OTHER.search(loc):
            st = "description"
        else:
            why["location"] += 1
            continue
        if RESTRICTED.search(d) and st != "listed":
            why["restricted"] += 1
            continue
        j["match"] = st
        keep.append(j)

    print(dict(why))
    print(len(keep), "kept", dict(Counter((j["src"], j["match"]) for j in keep)))
    with open(a.out, "w", encoding="utf-8") as fh:
        json.dump(keep, fh, ensure_ascii=False)
    for i, j in enumerate(keep):
        print(i, j["src"][:5], j["match"], "|", (j["company"] or "")[:22], "|", j["title"][:60], "|",
              (j["salary"] or "")[:24], "|", (j["date"] or "")[:10], "|", j["years"][:4])


if __name__ == "__main__":
    main()
