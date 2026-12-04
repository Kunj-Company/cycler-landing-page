# Changelog

Notable changes to the Cycler landing page. Versions use the `0.1.N` format.

## 0.1.12

### Changed
- The publisher is now the Kunj Company studio entity: the `Organization` JSON-LD `@id` is
  `https://www.kunj.company/#organization` (was `https://cycler.kunj.company/#org`), with the
  studio's URL and logo, and every `publisher`/`worksFor` points at it. Page-level publishers
  carry its name and URL inline.
- Footer, About page, `llms.txt` and `llms-full.txt` link Kunj Company at
  `https://www.kunj.company/`. The About page also links the studio's other products.

## 0.1.11

### Added
- `scripts/build-sitemap.py` writes `sitemap.xml` from the pages: `lastmod` from each page's
  `dateModified`, image entries for the home page screenshots, no `changefreq` or `priority`.
  CI checks it, and fails if a visible "Updated" date disagrees with `dateModified`.
- Markdown copies of every content and legal page (`page.md`), written by
  `scripts/build-markdown.py` and checked in CI. Pages link them with
  `rel="alternate" type="text/markdown"` and they are served `noindex`.
- `Article` JSON-LD on the five guide and country pages; visible breadcrumbs matching the
  `BreadcrumbList` on content and legal pages; a 192 px icon on every page; `WebSite`
  `alternateName`s.
- `/cycling-app-india` and `/where-cycler-works` redirect to their `.html` pages.

### Changed
- The home title leads with the search term: "Free, open-source cycling app for Android | Cycler".
- Breadcrumbs "Guide" renamed to "Plan a loop" and "Riding offline".

## 0.1.10

### Added
- `cycling-app-india.html`: Cycler for riders in India, made in Kerala. Kilometres, monsoon and
  heat, the ghats without signal, brevets, the DPDP Act, seven India questions in an `FAQPage`,
  and links to Audax India Randonneurs, the Cycling Federation of India and OpenStreetMap India.
- `where-cycler-works.html`: what works in every country, what changes by country, riding abroad,
  and the list of country pages.
- Both pages are in the content-page nav and footers, the home footer, the sitemap, `llms.txt`
  and `llms-full.txt`.
- The `Organization` and `Person` JSON-LD now say Kerala, India; so do `llms.txt` and
  `llms-full.txt`.
- `robots.txt` has a `Content-Signal` line (search, AI input and AI training all allowed).

### Changed
- Privacy and terms titles lengthened to 54 and 56 characters, and the privacy description
  shortened to 150, to fit the 30-60 and 120-160 limits.

## 0.1.9

### Changed
- The intro waits at most 600 ms for the fonts (was 1.5 s), and the hero paragraph only rises
  instead of fading in, so the page's largest text is painted from the first frame.
- Fonts cut to the weights in use (Bricolage 700-800, Hanken 400-700): the two preloaded files go
  from 112 KB to 85 KB. They are new file names, so year-long caches pick them up.
- Metric-matched Arial fallbacks for both fonts, so text does not reflow when they load.
- The site's CSS and JS are linked with a content stamp (`?v=`) and cached for a year;
  `scripts/stamp-assets.py` writes the stamps and CI checks them.
- The CSP no longer allows inline styles: every `style=""` attribute became a `u-*` class, and the
  404 page's styles moved to `css/notfound.css`.
- The mobile menu button and menu links are 48 px tall.

### Added
- IndexNow: a key file and a GitHub Action that sends changed pages to Bing and the other IndexNow
  engines once Vercel has deployed them.
- `/about`, `/compare`, `/plan-a-cycling-loop`, `/offline-cycling`, `/privacy` and `/terms`
  redirect to their `.html` pages.

## 0.1.8

### Added
- Four content pages: `about.html` (who makes Cycler, why, how it is paid for), `compare.html`
  (Cycler vs Strava, Komoot and OsmAnd), `plan-a-cycling-loop.html` and `offline-cycling.html`.
  Each has its own title, description, Open Graph tags, `BreadcrumbList`, `FAQPage` (and `HowTo`
  or `AboutPage`), a direct answer at the top, and is in the sitemap, `llms.txt` and `llms-full.txt`.
- FAQ: "How is Cycler different from Strava or Komoot?", on the page and in the JSON-LD.
- The author's `Person` data gains `jobTitle`, `worksFor` and `sameAs` (GitHub, LinkedIn, X).
- A visible "Page updated" date in the install section; the footer has a "Learn more" column.

### Changed
- The hero `h1` now starts with a small kicker line, "Cycler, the free, open-source cycling app
  for Android", above "Every ride, kept on your phone."; only the big line is animated.
- The meta, Open Graph and Twitter descriptions are shortened to 150 characters.
- Share-card titles are paragraphs, not five identical `h3`s.
- "Does Cycler track me?" now opens with "No,".

## 0.1.7

### Added
- Search, answer-engine and AI-assistant readiness: "What is Cycler?" and "How do I install Cycler?"
  open the FAQ; JSON-LD gains a `HowTo`, absolute `@id`s, `dateModified`, keywords and the APK file
  type; privacy and terms get Open Graph, Twitter and `WebPage`/`BreadcrumbList` data; `robots.txt`
  names and allows the AI crawlers; new `llms-full.txt` (the whole site as plain text), linked from
  `llms.txt` and the home page; sitemap `lastmod`; `/.well-known/security.txt`.
- The old `cycler-landing-page.vercel.app` address redirects permanently to `cycler.kunj.company`.

### Changed
- Fonts and GSAP are self-hosted (byte-identical GSAP, checked against cdnjs SRI hashes), with
  a one-year immutable cache. Visitors no longer contact Google, and the CSP drops Google's hosts.
  The privacy policy's list of outside hosts is updated to match.
- Content updated for app 0.1.13: version, APK name, more than one bike, rain warning.

## 0.1.6

### Changed
- The site no longer says "no analytics", "no tracking" or "no cloud". Cycler now sends anonymous
  usage stats once a week, on by default and switchable in Settings, Privacy. The privacy policy
  has a full "Anonymous usage stats" section (both reports, what is never sent, where the data
  goes, how to turn it off and how to ask for deletion), the home page privacy list, features,
  FAQ (with a new "Does Cycler track me?" entry), meta descriptions and `llms.txt` match, and the
  terms point to the policy. Effective 27 November 2026.
- The website now keeps cookie-free visit counts with `js/stats.js`, a small first-party beacon
  that sends a page view and clicks on download, beta, donate, source and share-card links to
  the `cycler-web-stats` Cloudflare Worker. Unique visitors use a daily-salted one-way hash and no
  IP address is stored. The CSP allows the worker in `connect-src`, and the privacy policy has a
  new "Website visit counts" section; the home page and `llms.txt` no longer say the site runs no
  analytics.

## 0.1.5

### Changed
- New hero: a full-height map with a tilted phone that records the loop live. It loads as the
  dark draws back into a recording dot, follows the pointer, and on scroll pins while the phone
  switches to the big-number screen and the night spreads out from behind it into the planner.
- New top bar: fixed, gathers into a glass pill on scroll, turns dark over night sections, marks
  the current section, shows page progress as a recorded line, and has a menu on phones.

- Everything after the yellow ticker is redesigned to be calmer: one paper surface with hairlines
  instead of alternating bands and boxes. Share shows one card with a style picker, the app's
  screens and widgets sit behind tabs, the feature list is grouped into Ride, Plan, Look back and
  Your data, and privacy and install are plain lists. No content was removed.
- New footer: the brand, two columns of links and the small print, with thumb-sized link targets
  on phones.
- The footer credit links to abhiramnj.com and kunj.company, and the structured data and
  `llms.txt` carry the same addresses.

### Added
- A loader for everywhere that is not the top. Reloading part-way down, or opening a link to a
  section, used to show the page with no sequence at all. Now the recording dot draws the loop,
  a line says where you are picking up, and the dot flies to your place on the route.
- Save ride now opens a share card popup: a live preview, five styles, Download PNG (1080 by
  1920) and, where the browser supports it, Share. The share section has a "Download this card"
  button that opens the same popup. The image is drawn in the browser; nothing is uploaded.
- The hero, the install section, the FAQ and `llms.txt` now say that Cycler is coming soon to
  Google Play and is available from GitHub Releases until then.
- The FAQ, the support block and `llms.txt` say there is no iPhone version yet because it needs a
  paid Apple developer licence, and that one will follow if donations cover that cost.
- A way to support Cycler: a Buy Me a Coffee link at the foot of the install section, in the
  footer, in a new FAQ answer and in `llms.txt`. It is a plain link; no widget or script is loaded.
- A scroll speed cap, so a hard flick of the wheel, trackpad or finger cannot skip the story.
  Keyboard, scrollbar and in-page links are not capped. Off under reduced motion.
  The cap eases off after the yellow ticker, where the story ends and the reference sections begin.

### Fixed
- The hero's change from day to night was a hard-edged dark circle sweeping across the map, with
  the phone's two screens showing through each other half-way. It is now a slow, edgeless fade.
- On phones, reveal animations waiting off to the side widened the page layout.
- The load sequence stalled twice in its first second. It now animates transforms and opacity
  only and starts after layout has been measured.
- The hero's blinking recording dot style leaked onto the ride bar and the tea stop card.
- The loading dot now lands on the point where the ride starts on the phone's screen, and the
  track is drawn out of it. It used to stop at a fixed spot nearby.
- The hero and install buttons chased the cursor and slid over each other.

## 0.1.4

### Changed
- The page opens on a real default loop: 32 km heading south from Thattekad Bird Sanctuary,
  Kerala (30.3 km, 249 m of climb, 1h 47m on a road bike). It was routed once with BRouter and is
  stored in `js/default-loop.js`, so no server is called on load. It replaces the Nandi foothills
  example everywhere on the page.
- The planner's map and the weather line load when the planner scrolls into view.
- Presets are now Thattekad Bird Sanctuary, Cubbon Park and Fort Kochi.

## 0.1.3

### Added
- The planner is real. Search a place (or use a preset or your location), pick a distance,
  direction and bike, and it routes a round trip on real roads with the app's own method: Photon
  for search, BRouter for routing, the same circle of waypoints and the same one-time resize when a
  loop comes back too long or short.
- A live map of the planned loop on OpenFreeMap tiles, loaded only when first needed.
- The planned loop becomes the ride the page tells. Distance, climb, moving time, average speed,
  elevation profile, kilometre stones, the ride bar, the save page, share cards, flyover, hero
  loop and ticker all follow it. Current weather at the chosen place fills the start card.
- Gravel as a fourth bike type, and a Distance figure and Very hard grade in the results, matching
  the app.
- Plain-word routing errors with a Retry button, and a shape-only fallback when map tiles cannot
  load.

### Changed
- Charts no longer stretch a flat route to full height, and their labels read "high" and "low".
- The privacy section says what this website's planner sends and to whom.

## 0.1.2

### Fixed
- The hero stayed dark and zoomed after scrolling down and back to the top. CSS smooth scrolling
  made ScrollTrigger measure every section from the wrong scroll position whenever it refreshed
  mid-page (after a resize, a late font load or a hash link). Smooth scrolling is now handled in
  script for in-page links only. The pinned dawn scene had the same fault.
- Reloading the page while scrolled into the ride stopped every script, because the ride bar
  tried to read the route before it was built.

### Added
- "Everything Cycler does", a full feature list, and an FAQ section.
- Search and sharing: a descriptive title and description, robots directives, complete Open Graph
  and Twitter tags, JSON-LD for the site, publisher, app and FAQ, and `llms.txt`.
- A skip link, footer navigation, and Features and FAQ links in the top bar.

### Changed
- GSAP and the page script load with `defer`, and the CDN host is preconnected.

## 0.1.1

### Added
- Page metadata: Open Graph tags, theme colour, icons, a web manifest and a social preview image.
- A 404 page ("You have left the route") and `robots.txt`.
- A "Site source" link in the footer.
- Design notes in `docs/DESIGN.md`, a contributing guide and this changelog.

### Changed
- Styles and scripts moved out of `index.html` into `css/styles.css` and `js/main.js`.
- Licensed under the GNU Affero General Public License v3.0.

## 0.1.0

First version.

### Added
- One-page site that tells a morning ride from planning to looking back, matching Cycler 0.1.12.
- Scroll-ride: a planned route line that scrolling records, with kilometre stones and a ride bar
  showing distance, speed, moving time and climb, including auto-pause.
- Interactive demos: loop planner, save page, share cards, flyover, activity chart and bike care.
- GSAP choreography: load sequence, pinned dawn scene, scrubbed chapter demos, stat ticker and
  section reveals, with a static fallback.
