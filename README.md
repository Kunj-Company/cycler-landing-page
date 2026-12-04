# Cycler landing page

The website for [Cycler](https://github.com/Kunj-Company/cycler), a personal cycling app for Android:
record rides, plan routes and look back on every ride, with no account and no ads, rides kept on the phone, and anonymous usage stats that can be turned off.

![The hero of the Cycler landing page](docs/preview-hero.jpg)

The page tells one morning loop, from planning it the night before to looking back on it weeks
later. Scrolling is riding: the planned route is drawn in blue, your scroll records it in red, and
a ride bar at the bottom counts distance, speed, moving time and climb. Stop scrolling and it
auto-pauses, the way the app does.

![The planner showing the default loop from Thattekad Bird Sanctuary on the map](docs/preview-planner.jpg)

The planner is live. It opens on a loop from Thattekad Bird Sanctuary in Kerala; search a place
and it routes a real loop there, which the rest of the page then follows.

| The night passes | A junction, played by scroll | Share cards |
|---|---|---|
| ![Pinned dawn scene with a running clock](docs/preview-dawn.jpg) | ![Turn cue demo in the ride](docs/preview-follow.jpg) | ![A share card with its title field and style picker](docs/preview-share.jpg) |

## Run it

It is a static site with no build step and no dependencies to install.

```sh
git clone https://github.com/Kunj-Company/cycler-landing-page.git
cd cycler-landing-page
python3 -m http.server 8000
```

Then open <http://localhost:8000>. Opening `index.html` straight from disk works too.

## Deploy

The site is at <https://cycler.kunj.company>. The Vercel address <https://cycler-landing-page.vercel.app> keeps working. It is a Vercel project linked to this repository: every push to
`main` is deployed to production, and other branches get preview URLs.

Any static host works with the repository root as the output folder and no build command:
Vercel, Cloudflare Pages, Netlify or GitHub Pages. `404.html` is picked up automatically by all four.

`404.html` uses root-relative paths, so it assumes the site sits at the root of its domain.

## Search, answer engines and AI assistants

What is in place:

- **Search (SEO).** Title, meta description, canonical URL and Open Graph and Twitter tags on every
  indexable page, with a 1200x630 preview image. `sitemap.xml` with `lastmod`, and `robots.txt`
  pointing at it. `404.html` is `noindex`. The old `cycler-landing-page.vercel.app` address
  redirects permanently (308) to `cycler.kunj.company`, so there is one canonical site; preview
  deployments are not affected.
- **Structured data (JSON-LD).** Home: `WebSite`, `Organization`, `Person`,
  `SoftwareApplication`/`MobileApplication` (version, free offer, licence, Android requirement,
  APK file type, features, screenshots, keywords, `dateModified`), an `FAQPage` that mirrors the
  visible FAQ exactly, and a `HowTo` for installing. Privacy and terms: `WebPage` with a
  `BreadcrumbList`. All `@id`s are absolute URLs. The `Organization` is the studio's own entity,
  `https://www.kunj.company/#organization`, shared with the other Kunj Company sites; keep that
  `@id` and link Kunj Company at `https://www.kunj.company/`.
- **Answer engines (AEO).** The FAQ opens with "What is Cycler?" and "How do I install Cycler?",
  each answered in its first sentence. All content is plain HTML in the markup, not injected by
  script.
- **AI assistants and generative search (GEO).** `robots.txt` names the AI crawlers (OpenAI,
  Anthropic, Perplexity, Google-Extended, Apple, Bing, DuckDuckGo, Mistral, Common Crawl) and
  allows them. `llms.txt` is the short summary and `llms-full.txt` the whole site as plain
  markdown (key facts, every feature, install steps, every FAQ). The home page links both with
  `rel="alternate"`. They are served as UTF-8 plain text.
- **Speed.** Fonts (`fonts/`, preloaded) and GSAP (`js/vendor/`) are self-hosted with a one-year
  immutable cache; only the planner's map library comes from cdnjs, and only when you reach it.
  Scripts are deferred. The site's own CSS and JS are linked with a content stamp
  (`css/styles.css?v=8f966bd0`), and stamped requests are cached for a year too; see
  [Asset stamps](#asset-stamps). The fonts carry only the weights in use, and metric-matched Arial
  fallbacks stop text from reflowing when they swap in. The intro waits at most 600 ms for the
  fonts, and the hero paragraph is painted under the loader from the first frame.
- **Bing and IndexNow.** After a push to `main` changes pages, a GitHub Action
  (`.github/workflows/indexnow.yml`, `scripts/indexnow.py`) waits until Vercel serves them, then
  sends the changed URLs to IndexNow. The key file is `baef41231ec443608a2224acf461bc00.txt` at
  the root; it is public by design.
- **Accessibility.** One `h1`, section `h2`s, landmarks, a skip link, alt text and sizes on every
  image, lazy loading below the fold. Lighthouse: SEO, accessibility and best practices 100.
- `/.well-known/security.txt` with a contact address (renew its `Expires` line yearly).
- **Security headers.** A strict CSP with no `'unsafe-inline'` for scripts or styles (the one
  inline script is allowed by its hash), HSTS, `nosniff`, `DENY` framing, a referrer policy and a
  permissions policy, all in `vercel.json`. Markup cannot carry `style=""` attributes; one-off
  styles are the `u-*` classes at the end of `css/styles.css`.
- **Short URLs.** `/about`, `/compare`, `/plan-a-cycling-loop`, `/offline-cycling`, `/privacy`
  and `/terms` (with or without a trailing slash) redirect permanently to their `.html` pages.

- **Content pages.** `about.html` (`AboutPage` + `Person`), `compare.html` (comparison table + `FAQPage`),
  `plan-a-cycling-loop.html` (`HowTo` + `FAQPage`) and `offline-cycling.html` (`FAQPage`). Each opens
  with a short direct answer, has a `BreadcrumbList`, links back to the home page and is in the
  sitemap and `llms*.txt`. The hero `h1` carries the keywords in a small kicker line ("Cycler, the
  free, open-source cycling app for Android"); `js/main.js` animates only `.h1-main`.

- **Country pages.** `cycling-app-india.html` (`lang="en-IN"`: kilometres, monsoon and heat,
  the ghats without signal, brevets, the DPDP Act, three verified local organisations) and
  `where-cycler-works.html` (what works in every country, what changes, riding abroad, an
  `ItemList` of country pages). A country only gets a page when there is something real and local
  to say; the app is English-only and works worldwide, so more country or language pages would
  be near-duplicates. No `hreflang`: the India page is its own topic, not a regional copy of the
  home page. Re-check the linked organisations yearly.

- **Search result display.** The home title leads with the search term ("Free, open-source
  cycling app for Android | Cycler"). `WebSite` has `alternateName`s so Google shows the site
  name. Every page links a 192 px icon (Google's favicon needs a multiple of 48 px). The five guide
  and country pages have an `Article` with an image, author and publisher. Content and legal pages
  show a breadcrumb trail that matches their `BreadcrumbList`.

No ratings or reviews are marked up, because the app has none to cite.

The comparison page only states points about Strava, Komoot and OsmAnd that are stable and
well known (account, where rides are kept, open source, price model, social feed, platforms).
Re-check it when those apps change their plans.

After changing the FAQ or the feature list, keep the JSON-LD `FAQPage` in step with the visible
FAQ, and update `llms-full.txt`, which repeats both.

### Domain

The site's address is <https://cycler.kunj.company>. The canonical URL, `og:url`, the absolute `og:image` and
`twitter:image`, the JSON-LD URLs and `sitemap.xml` all use it. If the domain ever changes, search
for `cycler.kunj.company` and replace it everywhere, then submit the new address in Google Search
Console and Bing Webmaster Tools.

When the app version changes, update `softwareVersion` and `dateModified` in the JSON-LD, the APK
name and version in the install section, the feature list heading, `llms.txt`, `llms-full.txt`
and the `lastmod` dates in `sitemap.xml` together.

## Layout

| Path | What |
|---|---|
| `index.html` | The page markup, in story order |
| `css/styles.css` | Design tokens and all styles |
| `js/default-loop.js` | The stored default loop: place, settings and the routed track |
| `js/main.js` | The ride model, the planner, scroll-ride logic, the demos, and the GSAP choreography |
| `js/stats.js` | Cookie-free visit-count beacon (see [Visit counts](#visit-counts)) |
| `404.html`, `css/notfound.css` | The "you have left the route" page and its own stylesheet |
| `img/` | App logo, icons, social preview and screenshots |
| `site.webmanifest`, `robots.txt`, `sitemap.xml`, `llms.txt`, `llms-full.txt`, `.well-known/security.txt` | Browser, crawler and AI-assistant metadata |
| `fonts/`, `css/fonts.css`, `js/vendor/` | Self-hosted typefaces and GSAP |
| `privacy.html`, `terms.html`, `css/legal.css` | Privacy policy and terms of service |
| `about.html`, `compare.html`, `plan-a-cycling-loop.html`, `offline-cycling.html` | Content pages for search and AI assistants: who makes Cycler, the comparison with Strava, Komoot and OsmAnd, and two guides. They reuse `css/legal.css` |
| `vercel.json` | Security headers, cache rules, the vercel.app redirect and the short-URL redirects |
| `scripts/stamp-assets.py` | Stamps CSS and JS links with a content hash; `--check` runs in CI |
| `scripts/indexnow.py`, `.github/workflows/` | IndexNow ping after deploys, and the stamp check |
| `analytics-worker/` | The visit-count collector (Cloudflare Worker + D1) and the laptop Metabase pipeline |
| `docs/DESIGN.md` | The concept, tokens, sections and motion inventory |

## How it is built

- **No framework.** One HTML file, one stylesheet, one script.
- **A working planner.** Search a place, pick a distance, direction and bike, and the page routes
  a real round trip the way the app does: Photon finds the place, BRouter routes a circle of
  waypoints on real roads, and MapLibre draws it on OpenFreeMap tiles. The loop then becomes the
  ride the rest of the page tells: distance, climb, time, elevation profile, kilometre stones,
  share cards, flyover and ticker all follow it.
- **Scroll-ride.** A single SVG path is laid through the ride chapters from their layout
  positions. Scroll position maps to a length along it, which drives the red track, the rider dot,
  the kilometre stones and the ride bar.
- **Motion.** [GSAP](https://gsap.com) 3.12.5 and ScrollTrigger, self-hosted in `js/vendor/` (byte-identical to cdnjs, checked against its SRI hashes). Details are in
  [docs/DESIGN.md](docs/DESIGN.md).
- **Fallback.** With reduced motion turned on, or if GSAP does not load, every section is visible
  and static. The scroll-ride itself needs no library.
- **Type.** Bricolage Grotesque and Hanken Grotesk (OFL), self-hosted in `fonts/` (variable, latin and latin-ext) with `css/fonts.css`; the two latin files are preloaded. The weight axis is cut to what the site uses: Bricolage 700-800 for headings, Hanken 400-700 for text (the `-w700-800` and `-w400-700` in the file names). A new weight outside those ranges needs the files cut again from the Google Fonts originals with fontTools' `varLib.instancer`, under a new file name.

## Generated files

Three scripts keep generated files in step with the pages. Run them after changing a page, CSS
or JS, and commit what they change. The **Check** workflow runs each with `--check` and fails if
anything is stale.

```sh
python3 scripts/stamp-assets.py    # ?v= stamps on CSS and JS links
python3 scripts/build-markdown.py  # page.md copies for AI assistants
python3 scripts/build-sitemap.py   # sitemap.xml
```

- **Sitemap.** `sitemap.xml` is written from the pages: every page without `noindex`, its
  `<lastmod>` taken from the page's JSON-LD `dateModified`, and the screenshots on the home page as
  image entries. There is no `changefreq` or `priority`, because Google ignores both. To mark a
  page as changed, update its `dateModified` and its visible "Updated" date together; the check
  fails if they disagree.
- **Markdown copies.** Each content and legal page has `page.md` beside it, made from its
  `<main>`, linked with `<link rel="alternate" type="text/markdown">` (the home page links
  `llms.txt` and `llms-full.txt`). The copies are served as `text/markdown` with
  `X-Robots-Tag: noindex`, so search engines rank the HTML pages, not the copies. There is no
  `Accept: text/markdown` negotiation: Vercel serves a static file before `vercel.json` rewrites
  run, so it would need Routing Middleware on every request.

## Asset stamps

Every page links the site's own CSS and JS with a short content hash, `js/main.js?v=765c5811`.
Requests with `?v=` are cached for a year, and the unstamped paths still revalidate on every
visit. After changing anything in `css/` or `js/`, run:

```sh
python3 scripts/stamp-assets.py
```

and commit the pages with it. The **Check** workflow runs `--check` on every push and pull request
and fails if a stamp is stale, because a stale stamp would keep returning visitors on the old file
for a year. `js/vendor/` and `fonts/` are not stamped: their versions are in the file names.

## Services the planner calls

The same free community servers the app uses, with no API keys. The default loop is stored with
the page, so the planner calls nothing on load. Map tiles and the weather line load when the planner
scrolls into view; search and routing run only when a visitor plans a loop.

| What | Service | Sent |
|---|---|---|
| Place search | Photon (photon.komoot.io) | The search text, and the last chosen place rounded to about 1 km |
| Routing | BRouter (brouter.de) | Five waypoints of the loop and the bike profile |
| Map | OpenFreeMap, drawn by MapLibre GL JS 4.7.1 from cdnjs | The tiles viewed |
| Weather line | Open-Meteo | The chosen place rounded to about 100 m |

These are shared servers, so the page goes easy on them: search waits for a pause in typing,
routing runs once per change, an earlier request is cancelled when a new one starts, and results
are cached for the visit. If the map cannot load, the route is drawn as a shape instead. If
routing fails, the planner says why and offers a retry.

## Visit counts

`js/stats.js` is a small first-party beacon loaded by every page. It sets no cookies and stores
nothing in the browser. It sends a `pageview` on load, and on click `download` (GitHub releases),
`beta` (Tally), `donate` (Buy Me a Coffee), `source` (other links to the Cycler repositories) and
`card` (the share card's download button). Each event is a small JSON body with the event name,
the page URL, the referrer and the window width, sent with `sendBeacon`.

- It only runs on `cycler.kunj.company` and `cycler-landing-page.vercel.app`, so local previews
  send nothing, and it skips automated browsers (`navigator.webdriver`).
- The endpoint is the `URL_` constant at the top of the file:
  `https://cycler-web-stats.hi-480.workers.dev/e`. If it moves (for example to
  `stats.kunj.company`), change it there and in the `connect-src` entry of the
  Content-Security-Policy in `vercel.json`.
- To leave your own visits out, run this once in the browser console on the live site:
  `localStorage.setItem('cycler_stats_ignore','1')`. Remove the key to be counted again.
- The receiving Cloudflare Worker and its D1 database live in `analytics-worker/`. What is
  counted and kept is described in the [privacy policy](privacy.html#webstats).

## Content

Feature descriptions, the privacy list and version details follow the Cycler
[README](https://github.com/Kunj-Company/cycler#readme) and
[changelog](https://github.com/Kunj-Company/cycler/blob/main/CHANGELOG.md), currently 0.1.13.

Some things on the page are illustrations, and the page says so where it matters:

- The page opens on a real loop from Thattekad Bird Sanctuary, routed once with BRouter and stored
  in `js/default-loop.js`. Planning your own replaces it.
- The activity week, segment times and bike-care numbers are sample data.
- The times of day and the tea stall are story details.

## Contributing

Corrections and improvements are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

Copyright (C) 2026 Abhiram N J

This site is free software, licensed under the
[GNU Affero General Public License v3.0](LICENSE). If you publish a modified version, you must
make its source available under the same licence.

Not covered by that licence:

- The Cycler app is a separate project under the MIT licence.
- The app logo and screenshots in `img/` come from the Cycler repository.
- GSAP (standard GSAP licence, free) and the two typefaces (SIL Open Font License 1.1) are self-hosted under their own licences.
- Maps in the screenshots are © OpenStreetMap contributors.
