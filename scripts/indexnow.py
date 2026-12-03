#!/usr/bin/env python3
"""Tell Bing (and the other IndexNow engines) which pages changed, once the change is live.

    python3 scripts/indexnow.py about.html compare.html

The arguments are changed page files. Only pages listed in sitemap.xml are sent, so 404.html and
anything else unlisted is skipped. It first waits until the live site serves the same bytes as the
repository (Vercel deploys in a minute or two), so the engines never fetch the old page. GitHub
Actions runs it on every push to main; see .github/workflows/indexnow.yml.

The key is public by design: the engines check it against /<key>.txt on this site.
"""
import hashlib
import json
import pathlib
import re
import sys
import time
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
HOST = "cycler.kunj.company"
KEY = "baef41231ec443608a2224acf461bc00"
WAIT_SECONDS = 600


def url_for(name):
    return f"https://{HOST}/" + ("" if name == "index.html" else name)


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "cycler-indexnow/1.0", "Cache-Control": "no-cache"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def main(files):
    listed = set(re.findall(r"<loc>([^<]+)</loc>", (ROOT / "sitemap.xml").read_text(encoding="utf-8")))
    pages = [f for f in dict.fromkeys(files) if f.endswith(".html") and url_for(f) in listed and (ROOT / f).exists()]
    if not pages:
        print("No sitemap pages changed; nothing to send.")
        return 0

    # wait for the deploy: the first changed page must match the repository byte for byte
    probe, want = pages[0], hashlib.sha256((ROOT / pages[0]).read_bytes()).hexdigest()
    deadline = time.time() + WAIT_SECONDS
    while hashlib.sha256(fetch(url_for(probe) + f"?indexnow={int(time.time())}")).hexdigest() != want:
        if time.time() > deadline:
            print(f"{url_for(probe)} still serves the old version after {WAIT_SECONDS}s; not sending.")
            return 1
        time.sleep(20)

    urls = [url_for(f) for f in pages]
    body = json.dumps({"host": HOST, "key": KEY, "keyLocation": f"https://{HOST}/{KEY}.txt", "urlList": urls}).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body, method="POST",
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    with urllib.request.urlopen(req, timeout=30) as r:
        print(f"IndexNow {r.status}: " + ", ".join(urls))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
