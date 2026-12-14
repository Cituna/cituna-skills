#!/usr/bin/env python3
"""Find the pages a website already has for a question, so nobody writes the same page twice.

    python3 covered.py acme.example "best CRM for a small law firm" "cheaper alternative to Rival One"

Standard library only. It reads the site's sitemap (the home page's links when there is none), compares the words
of each question with every page, and prints the closest few. On a small site it opens every page and reads its title
and main heading; on a larger one it opens only the pages whose address comes close. It matches words, not meaning: open a page before you decide that it answers the question, or that nothing does.
"""
import argparse
import json
import math
import re
import sys
import time
from collections import Counter
from urllib.parse import unquote, urlsplit

READ_ALL = 40  # a site with this many pages or fewer has every page opened

sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
import pagefacts as pf  # noqa: E402

# words a buyer's question carries whatever it is about: they never decide a match on their own
COMMON = set("best good great top tool tools app apps software platform service services company companies use using used get "
             "does should would could can will there any some one same thing things way ways make want need much many cost "
             "free cheap cheaper cheapest affordable easy easiest small business businesses alternative alternatives "
             "compare comparison versus instead who whom whose".split())


def stem(w):
    """Rough: schedule, schedules, scheduler and scheduling all become schedul."""
    if w.endswith("ies") and len(w) > 5:
        w = w[:-3] + "y"
    elif w.endswith("s") and not w.endswith("ss") and len(w) > 3:
        w = w[:-1]
    for end in ("ing", "er", "or", "ed"):
        if w.endswith(end) and len(w) - len(end) >= 4:
            w = w[: -len(end)]
            break
    return w[:-1] if w.endswith("e") and len(w) > 4 else w


def words(s):
    return {stem(w) for w in pf.topic_words(re.sub(r"['’]s?\b", "", s))}


def sitemap_pages(site, delay, max_files=20):
    origin = "https://" + site
    robots = pf.text_of(pf.fetch(origin + "/robots.txt"))
    queue = re.findall(r"(?im)^\s*sitemap:\s*(\S+)", robots) or [origin + "/sitemap.xml"]
    pages, seen = [], set()
    while queue and len(seen) < max_files:
        u = queue.pop(0)
        if u in seen:
            continue
        seen.add(u)
        res = pf.fetch(u)
        xml = pf.text_of(res) if res["body"] else ""
        locs = [m.replace("&amp;", "&").strip() for m in re.findall(r"<loc>\s*(?:<!\[CDATA\[)?([^<\]]+)", xml)]
        (queue if re.search(r"<sitemapindex", xml, re.I) else pages).extend(locs)
        time.sleep(delay)
    return [p for p in dict.fromkeys(pages) if pf.host_of(p) == site], bool(queue)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("site", help="the website, for example acme.example")
    ap.add_argument("questions", nargs="+", help="one or more questions, each in quotes")
    ap.add_argument("--show", type=int, default=3, help="closest pages to print for each question (default 3)")
    ap.add_argument("--delay", type=float, default=1.0, help="seconds between reads (default 1)")
    ap.add_argument("--json", help="also write the result to this file")
    ap.add_argument("--list", metavar="FILE", help="also write every page address to this file, to read by eye")
    a = ap.parse_args()
    site = pf.host_of(a.site)

    pages, more = sitemap_pages(site, a.delay)
    origin = "the sitemap"
    if not pages:
        home = pf.page("https://" + site)
        pages = list(dict.fromkeys([home["final_url"]] + [l["url"] for l in home["internal_links"]]))
        origin = "the home page's links, because no sitemap could be read"
        if home["status"] != 200:
            print(f"{site} could not be read (HTTP {home['status'] or home['error']}). Ask the user which pages they have.")
            return 1
    slugs = {p: words(re.sub(r"[-_/.+]", " ", unquote(urlsplit(p).path))) for p in pages}
    seen = Counter(w for s in slugs.values() for w in s)
    weight = lambda w: 0.25 if w in common else math.log(1 + len(pages) / (1 + seen[w]))
    common = {stem(w) for w in COMMON}

    print(f"# Pages {site} already has\n\nCompared with {len(pages)} page address{'es' if len(pages) != 1 else ''} from {origin}"
          + (" (the sitemap is larger than this script reads: some pages were not compared)" if more else "") + ".")
    titles, out = {}, []

    def open_page(p):
        if p not in titles:
            f = pf.page(p)
            titles[p] = {"title": f["title"], "words": f["words"], "status": f["status"] or f["error"]}
            slugs[p] |= words(" ".join([f["title"]] + f["h1"]))
            time.sleep(a.delay)

    if len(pages) <= READ_ALL:
        for p in pages:
            open_page(p)
        seen = Counter(w for s in slugs.values() for w in s)
        print("Every page was opened and its title and main heading read too.")
    for q in a.questions:
        want = words(q)
        said = {stem(w): w for w in sorted(pf.topic_words(q))}  # print the question's own words, not the cut-down ones
        total = sum(map(weight, want)) or 1
        share = lambda s: sum(weight(w) for w in want & s) / total
        near = sorted((p for p, s in slugs.items() if (want & s) - common), key=lambda p: (-share(slugs[p]), len(p)))
        rows = []
        # "instead of Later to schedule Instagram posts" is about Later: the two pages most purely on the rarest word are always shown
        rare = min((w for w in want - common if seen[w]), key=lambda w: seen[w], default=None)
        about = sorted((p for p in near if rare in slugs[p]), key=lambda p: (len(slugs[p]), len(p)))[:2]
        for p in dict.fromkeys(about + near[: a.show + 2]):  # a few more than are shown: the address alone can misrank
            open_page(p)
            both = slugs[p]
            rows.append({"url": p, **titles[p], "match": round(share(both), 2), "shared": sorted(said.get(w, w) for w in (want & both) - common)})
        rows.sort(key=lambda r: -r["match"])
        rows = [r for i, r in enumerate(rows) if i < a.show or r["url"] in about]
        print(f"\n## {q}")
        if not rows:
            print("No page shares a telling word with this question. Likely nothing covers it: check the site's menu.")
        for r in rows:
            what = f"{r['title']} ({r['words']} words)" if r["status"] == 200 else f"could not be read (HTTP {r['status']})"
            print(f"- {r['url']}\n  {what}. Shares: {', '.join(r['shared'])}")
        out.append({"question": q, "closest": rows})
    print("\nThese are the closest pages by wording, not a verdict. Open the first one for each question: if a visitor who asked "
          "that question would be satisfied by it, the site already has the page.")
    if a.list:
        with open(a.list, "w", encoding="utf-8") as fh:
            fh.write("\n".join(urlsplit(p).path or "/" for p in sorted(pages)) + "\n")
        print(f"All {len(pages)} addresses are in {a.list}. Read them before you say a question has no page: "
              "the right one may use other words (\"when a post fails\" for \"didn't publish\").")
    if a.json:
        json.dump({"site": site, "compared": len(pages), "questions": out}, open(a.json, "w", encoding="utf-8"), indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
