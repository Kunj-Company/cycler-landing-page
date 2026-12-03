#!/usr/bin/env python3
"""Write sitemap.xml from the pages themselves.

    python3 scripts/build-sitemap.py          # rewrite sitemap.xml
    python3 scripts/build-sitemap.py --check  # exit 1 if sitemap.xml is out of date (CI runs this)

Every indexable page (no noindex) is listed. Its <lastmod> is the newest dateModified in the page's
JSON-LD, so the sitemap, the structured data and the visible "Updated" date always agree; the
check also fails if a page's visible <time datetime> disagrees with its dateModified. Images in
<main> (not the small logo) are listed with the image extension, so Google Images can find them.

There is no changefreq or priority: Google ignores both. To change a page's lastmod, change its
dateModified (and the visible date), then run this script.
"""
import html
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://cycler.kunj.company/"
# Order in the file: home, then the pages people and crawlers most need, then legal pages.
ORDER = ["index.html", "compare.html", "cycling-app-india.html", "where-cycler-works.html",
         "plan-a-cycling-loop.html", "offline-cycling.html", "about.html", "privacy.html", "terms.html"]


def dates_modified(node, out):
    if isinstance(node, dict):
        for k, v in node.items():
            if k == "dateModified" and isinstance(v, str):
                out.append(v[:10])
            else:
                dates_modified(v, out)
    elif isinstance(node, list):
        for v in node:
            dates_modified(v, out)
    return out


def page_entry(name, problems):
    text = (ROOT / name).read_text(encoding="utf-8")
    if re.search(r'<meta name="robots" content="[^"]*noindex', text):
        return None
    found = []
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', text, re.S):
        dates_modified(json.loads(block), found)
    if not found:
        problems.append(f"{name}: no dateModified in JSON-LD")
        return None
    lastmod = max(found)
    # the visible "Updated" date (content pages) must match
    shown = re.search(r'Updated <time datetime="([0-9-]+)"', text)
    if shown and shown.group(1) != lastmod:
        problems.append(f"{name}: visible date {shown.group(1)} but dateModified {lastmod}")
    main = text.split("<main", 1)[-1].split("</main>", 1)[0]
    images = []
    for tag in re.findall(r"<img [^>]*>", main):
        src = re.search(r'src="([^"]+)"', tag)
        width = re.search(r'width="(\d+)"', tag)
        if src and width and int(width.group(1)) >= 200:
            images.append(BASE + src.group(1).lstrip("./"))
    loc = BASE if name == "index.html" else BASE + name
    return loc, lastmod, list(dict.fromkeys(images))


def build(problems):
    pages = sorted((p.name for p in ROOT.glob("*.html")),
                   key=lambda n: (ORDER.index(n) if n in ORDER else len(ORDER), n))
    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"'
             ' xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">']
    for name in pages:
        entry = page_entry(name, problems)
        if not entry:
            continue
        loc, lastmod, images = entry
        lines.append("  <url>")
        lines.append(f"    <loc>{html.escape(loc)}</loc>")
        lines.append(f"    <lastmod>{lastmod}</lastmod>")
        for img in images:
            lines.append(f"    <image:image><image:loc>{html.escape(img)}</image:loc></image:image>")
        lines.append("  </url>")
    lines.append("</urlset>")
    return "\n".join(lines) + "\n"


def main():
    problems = []
    xml = build(problems)
    target = ROOT / "sitemap.xml"
    if "--check" in sys.argv[1:]:
        if target.read_text(encoding="utf-8") != xml:
            problems.append("sitemap.xml is out of date. Run: python3 scripts/build-sitemap.py")
        for p in problems:
            print(p)
        print("Sitemap up to date" if not problems else "")
        return 1 if problems else 0
    for p in problems:
        print("warning:", p)
    target.write_text(xml, encoding="utf-8")
    print("Wrote sitemap.xml")
    return 0


if __name__ == "__main__":
    sys.exit(main())
