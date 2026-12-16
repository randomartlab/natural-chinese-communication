#!/usr/bin/env python3
"""Check references against Crossref and arXiv.

Input: a text file with one reference per line, or a JSON list of
{"title": ..., "authors": [...], "year": ..., "doi": ...}.
Output: one line per reference with status FOUND / MISMATCH / NOT_FOUND / ERROR,
plus the matched record so a human can read it.

A FOUND result means a record with near-identical title exists. It does not
check that the cited work supports the claim it is used for.
Chinese-language works are usually missing from Crossref; their NOT_FOUND
result means "check CNKI / 万方 / 出版社页面", not "fabricated".
"""
import json
import re
import sys
import time
import urllib.parse
import urllib.error
import urllib.request
from difflib import SequenceMatcher

USER_AGENT = "natural-chinese-communication-verify/1.0 (mailto:verify@example.org)"


def fetch_text(url):
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(request, timeout=25) as response:
                return response.read().decode("utf-8")
        except urllib.error.HTTPError as error:
            if error.code != 429 or attempt == 3:
                raise
            time.sleep(5 * (attempt + 1))


def fetch_json(url):
    return json.loads(fetch_text(url))


def normalize(text):
    return re.sub(r"[^\w]+", " ", (text or "").lower()).strip()


def similarity(left, right):
    return SequenceMatcher(None, normalize(left), normalize(right)).ratio()


def has_cjk(text):
    return re.search(r"[\u4e00-\u9fff]", text or "") is not None


def crossref_by_doi(doi):
    message = fetch_json("https://api.crossref.org/works/" + urllib.parse.quote(doi))["message"]
    return describe_crossref(message)


def crossref_by_query(query):
    url = "https://api.crossref.org/works?rows=3&query.bibliographic=" + urllib.parse.quote(query)
    return [describe_crossref(item) for item in fetch_json(url)["message"]["items"]]


def describe_crossref(item):
    issued = item.get("issued", {}).get("date-parts", [[None]])[0][0]
    return {
        "source": "Crossref",
        "title": (item.get("title") or [""])[0],
        "authors": [author.get("family", "") for author in item.get("author", [])],
        "year": issued,
        "venue": (item.get("container-title") or [""])[0],
        "doi": item.get("DOI"),
    }


def arxiv_by_title(title):
    query = urllib.parse.quote('ti:"%s"' % title)
    feed = fetch_text("https://export.arxiv.org/api/query?max_results=3&search_query=" + query)
    records = []
    for entry in feed.split("<entry>")[1:]:
        found_title = " ".join(re.search(r"<title>(.*?)</title>", entry, re.S).group(1).split())
        authors = re.findall(r"<name>(.*?)</name>", entry)
        year = int(re.search(r"<published>(\d{4})", entry).group(1))
        arxiv_id = re.search(r"<id>(.*?)</id>", entry).group(1)
        records.append({"source": "arXiv", "title": found_title,
                        "authors": [name.split()[-1] for name in authors],
                        "year": year, "venue": "arXiv", "doi": arxiv_id})
    return records


def parse_line(line):
    doi_match = re.search(r"10\.\d{4,9}/[^\s,;]+", line)
    year_match = re.search(r"(19|20)\d{2}", line)
    return {"raw": line.strip(),
            "doi": doi_match.group(0).rstrip(".") if doi_match else None,
            "year": int(year_match.group(0)) if year_match else None,
            "title": None, "authors": []}


def judge(reference, record):
    claimed_title = reference.get("title") or reference["raw"]
    title_score = similarity(claimed_title, record["title"])
    if reference.get("title") is None:
        title_score = 1.0 if normalize(record["title"]) in normalize(reference["raw"]) else title_score
    problems = []
    if reference.get("year") and record["year"] and abs(reference["year"] - record["year"]) > 1:
        problems.append("year %s vs record %s" % (reference["year"], record["year"]))
    claimed_authors = [normalize(name).split()[-1] for name in reference.get("authors", []) if name]
    record_authors = [normalize(name) for name in record["authors"]]
    missing = [name for name in claimed_authors if name not in record_authors]
    if missing:
        problems.append("authors not in record: " + ", ".join(missing))
    return title_score, problems


def check(reference):
    candidates = []
    if reference.get("doi"):
        try:
            candidates.append(crossref_by_doi(reference["doi"]))
        except Exception as error:
            return "NOT_FOUND", "DOI %s does not resolve in Crossref (%s)" % (reference["doi"], error), None
    else:
        query = reference.get("title") or reference["raw"]
        candidates.extend(crossref_by_query(query))
        time.sleep(1)
        if reference.get("title"):
            candidates.extend(arxiv_by_title(reference["title"]))
    best = None
    for record in candidates:
        score, problems = judge(reference, record)
        if best is None or score > best[0]:
            best = (score, problems, record)
    if best is None or best[0] < 0.85:
        hint = " Chinese work: check CNKI / Wanfang / publisher." if has_cjk(reference["raw"] + (reference.get("title") or "")) else ""
        return "NOT_FOUND", "no record with matching title." + hint, best[2] if best else None
    if best[1]:
        return "MISMATCH", "; ".join(best[1]), best[2]
    return "FOUND", "title similarity %.2f" % best[0], best[2]


def load(path):
    text = open(path, encoding="utf-8").read()
    if path.endswith(".json"):
        items = json.loads(text)
        for item in items:
            item.setdefault("raw", item.get("title", ""))
            item.setdefault("authors", [])
        return items
    return [parse_line(line) for line in text.splitlines() if line.strip()]


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: verify_refs.py references.txt|references.json")
    for index, reference in enumerate(load(sys.argv[1]), start=1):
        try:
            status, detail, record = check(reference)
        except Exception as error:
            status, detail, record = "ERROR", "lookup failed: %s" % error, None
        print("[%d] %s  %s" % (index, status, detail))
        print("    cited:  %s" % (reference.get("title") or reference["raw"])[:160])
        if record:
            print("    record: %s | %s | %s | %s | %s" % (record["title"][:120], ", ".join(record["authors"][:6]),
                                                       record["year"], record["venue"], record["doi"]))
        time.sleep(1)


if __name__ == "__main__":
    main()
