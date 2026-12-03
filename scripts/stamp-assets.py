#!/usr/bin/env python3
"""Stamp the site's own CSS and JS references with a content hash: css/styles.css?v=1a2b3c4d.

Requests that carry ?v= are cached for a year (see vercel.json), so a changed file must get a new
stamp, or returning visitors keep the old one. Run this after editing anything in css/ or js/:

    python3 scripts/stamp-assets.py          # rewrite the stamps in every page
    python3 scripts/stamp-assets.py --check  # exit 1 if any stamp is stale (CI runs this)

Only files in css/ and js/ are stamped. js/vendor/ is left alone: those files carry their
version in the name and are cached for a year already.
"""
import hashlib
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
# href="css/styles.css", src="/js/main.js", optionally with an old ?v= stamp
REF = re.compile(r'((?:href|src)=")(/?)((?:css|js)/[\w.-]+\.(?:css|js))(?:\?v=[0-9a-f]*)?(")')


def stamp(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()[:8]


def main():
    check = "--check" in sys.argv[1:]
    stale = []
    for page in sorted(ROOT.glob("*.html")):
        text = page.read_text(encoding="utf-8")
        new = REF.sub(lambda m: f"{m[1]}{m[2]}{m[3]}?v={stamp(m[3])}{m[4]}", text)
        if new != text:
            stale.append(page.name)
            if not check:
                page.write_text(new, encoding="utf-8")
    if check and stale:
        print("Stale asset stamps in: " + ", ".join(stale))
        print("Run: python3 scripts/stamp-assets.py")
        return 1
    print(("Stamps up to date" if check else "Stamped") + (": " + ", ".join(stale) if stale and not check else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
