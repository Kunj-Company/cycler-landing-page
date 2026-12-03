#!/usr/bin/env python3
"""Write a Markdown copy of every content page, for AI assistants and answer engines.

    python3 scripts/build-markdown.py          # write about.md, compare.md, ...
    python3 scripts/build-markdown.py --check  # exit 1 if any copy is out of date (CI runs this)

Each page.html gets page.md next to it, made from the page's <main> (the table of contents and
the breadcrumb are left out), with links made absolute. The page links its copy with
<link rel="alternate" type="text/markdown">, and vercel.json serves the copy to clients that ask
for Accept: text/markdown. The copies carry X-Robots-Tag: noindex, so search engines keep
ranking the HTML pages. The home page's Markdown version is llms-full.txt, written by hand.
"""
import html
import pathlib
import re
import sys
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://cycler.kunj.company/"
SKIP_PAGES = {"index.html", "404.html"}


def absolute(href):
    if re.match(r"^[a-z]+:", href):
        return href
    if href.startswith("#"):
        return href
    href = href[2:] if href.startswith("./") else href.lstrip("/")
    return BASE + href


class ToMarkdown(HTMLParser):
    BLOCK = {"p", "h1", "h2", "h3", "h4", "li", "tr", "table", "ul", "ol", "section", "div"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.buf = [], []
        self.skip = 0           # depth inside an element we leave out
        self.lists = []         # stack of ["ul"|"ol", counter]
        self.links = []         # stack of hrefs
        self.row, self.rows, self.in_cell = None, None, False

    # helpers
    def flush(self, prefix=""):
        text = re.sub(r"\s+", " ", "".join(self.buf)).strip()
        self.buf = []
        if text:
            self.out.append(prefix + text)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = a.get("class", "") or ""
        if self.skip:
            if tag in ("nav", "div", "section", "ul", "ol", "table", "p"):
                self.skip += 1
            return
        if tag == "nav" or "lg-toc" in cls or "crumbs" in cls:
            self.skip = 1
            return
        if tag in ("h1", "h2", "h3", "h4", "p"):
            self.flush()
        elif tag in ("ul", "ol"):
            self.flush()
            self.lists.append([tag, 0])
        elif tag == "li":
            self.flush()
        elif tag == "table":
            self.flush()
            self.rows = []
        elif tag == "tr":
            self.row = []
        elif tag in ("td", "th"):
            self.in_cell = True
            self.buf = []
        elif tag in ("strong", "b"):
            self.buf.append("**")
        elif tag == "em":
            self.buf.append("*")
        elif tag == "br":
            self.buf.append(" ")
        elif tag == "a":
            self.links.append(a.get("href", ""))
            self.buf.append("[")

    def handle_endtag(self, tag):
        if self.skip:
            if tag in ("nav", "div", "section", "ul", "ol", "table", "p"):
                self.skip -= 1
            return
        if tag in ("h1", "h2", "h3", "h4"):
            self.flush("#" * int(tag[1]) + " ")
        elif tag == "p" and not self.in_cell:
            self.flush()
        elif tag == "li":
            kind = self.lists[-1] if self.lists else ["ul", 0]
            kind[1] += 1
            self.flush(f"{kind[1]}. " if kind[0] == "ol" else "- ")
        elif tag in ("ul", "ol"):
            self.flush()
            if self.lists:
                self.lists.pop()
        elif tag in ("td", "th"):
            cell = re.sub(r"\s+", " ", "".join(self.buf)).strip().replace("|", "\\|")
            self.buf, self.in_cell = [], False
            if self.row is not None:
                self.row.append(cell)
        elif tag == "tr":
            if self.rows is not None and self.row is not None:
                self.rows.append(self.row)
            self.row = None
        elif tag == "table":
            if self.rows:
                width = max(len(r) for r in self.rows)
                rows = [r + [""] * (width - len(r)) for r in self.rows]
                lines = ["| " + " | ".join(rows[0]) + " |", "|" + "---|" * width]
                lines += ["| " + " | ".join(r) + " |" for r in rows[1:]]
                self.out.append("\n".join(lines))
            self.rows = None
        elif tag in ("strong", "b"):
            self.buf.append("**")
        elif tag == "em":
            self.buf.append("*")
        elif tag == "a":
            href = self.links.pop() if self.links else ""
            self.buf.append(f"]({absolute(href)})")

    def handle_data(self, data):
        if not self.skip:
            self.buf.append(data)

    def markdown(self):
        self.flush()
        return "\n\n".join(self.out)


def convert(page):
    text = (ROOT / page).read_text(encoding="utf-8")
    title = html.unescape(re.search(r"<title>(.*?)</title>", text, re.S).group(1))
    main = text.split("<main", 1)[1].split(">", 1)[1].split("</main>", 1)[0]
    parser = ToMarkdown()
    parser.feed(main)
    body = parser.markdown()
    body = re.sub(r"\*\*\s+\*\*", " ", body)
    return (f"---\ntitle: {title}\nurl: {BASE}{page}\n---\n\n{body}\n")


def link_tag(page):
    return f'<link rel="alternate" type="text/markdown" href="{page[:-5]}.md" title="This page as Markdown">'


def main():
    check = "--check" in sys.argv[1:]
    stale = []
    for path in sorted(ROOT.glob("*.html")):
        page = path.name
        text = path.read_text(encoding="utf-8")
        if page in SKIP_PAGES or re.search(r'<meta name="robots" content="[^"]*noindex', text):
            continue
        md_path = ROOT / (page[:-5] + ".md")
        md = convert(page)
        tag = link_tag(page)
        new_text = text if tag in text else text.replace('<link rel="canonical"', tag + '\n<link rel="canonical"', 1)
        if not md_path.exists() or md_path.read_text(encoding="utf-8") != md or new_text != text:
            stale.append(page)
            if not check:
                md_path.write_text(md, encoding="utf-8")
                path.write_text(new_text, encoding="utf-8")
    if check and stale:
        print("Markdown copies out of date for: " + ", ".join(stale))
        print("Run: python3 scripts/build-markdown.py")
        return 1
    print(("Markdown copies up to date" if check else "Wrote Markdown for: " + (", ".join(stale) or "nothing new")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
