# Buldiy Marketing: standalone website (v4.1.0 "Buldiy Universe")

Static HTML, CSS and JavaScript for GitHub Pages. No framework and no build step in the browser: `tools/build.py` writes the pages, `css/site.css` and `js/three/b-path.js`. Built 2026-12-17 from the Buldiy Ltd site content (`Customers/Buldiy Ltd/AGENT/site-content-2026-12-16.md`) and the copy already live on the v3.1.0 standalone site. Not a GoHighLevel site.

Live address once published: https://abdulhadi089.github.io/buldiy-website/

v4 design spec: `Customers/Buldiy Ltd/AGENT/ui-direction-standalone-v4.md`. Previous versions: v3.1.0 `812361d` (white, Archivo), v2.0.0 `0de912b` (dark).

## What v4 is

- A 3D Buldiy universe: the ribbon "B" from the logo, traced into a path (`tools/build.py` `B_STROKES`) and drawn live with Three.js (glowing shells; the bloom pass is off in v4.1.0, see the changelog). On Home the camera flies through the B's upper loop past five service panels (each a real link).
- Full-screen scroll scenes (Web, Social, Photo & Video), a horizontal photo reel (Buldiy's own photos), a pinned five-step CRM roller, the Buldiy AI prompt that types itself, a CTA burst.
- Four runtime tiers (full, lite, flat, static) and a no-JavaScript version of every page. Reduced motion and a Pause button give the static version.
- Fonts: Anybody (display) and Manrope (text, Greek subset for "ΗΕ 461255"), one Google Fonts request.

## Pages

| File | Page | Notes |
|---|---|---|
| `index.html` | Home | Hero with the 3D B, Services flight, marquee, three scenes, photo reel, CRM roller, Buldiy AI, CTA. Intro once per tab session. |
| `marketing.html` | Marketing | Photo fan hero, statement, sticky service cards, FAQ. |
| `crm.html` | CRM | Live deal board in the hero, module tabs (CRM, Automations, Ecommerce, Scheduling, Financials), plans with EUR/USD and monthly/yearly toggles, mobile app. |
| `web-design.html` | Web Design & Development | Pinned frame hero (full), statement, what is included (domain, hosting, email), Q&A. |
| `social-media.html` | Social Media Management | Pinned photo zoom hero (full), statement, Q&A card. |
| `photo-video.html` | Photo & Video Production | Collage hero, all 15 own photos in a pinned reel (full, desktop) or a justified sheet, lightbox. |
| `contact.html` | Contact | Postcard, live contact links, Nicosia office line. |
| `404.html` | Not found | No 3D, no GSAP, `noindex`. Absolute `/buldiy-website/` paths. |

## Tiers (decided once per page load: `js/tier.js`, written to `html[data-tier]`)

| Tier | When | What runs |
|---|---|---|
| `full` | desktop, fine pointer, at least 4 cores and 4 GB, at least 1024 px, WebGL2 with a hardware renderer | 3D B with glow shells (bloom pass off in v4.1.0), Lenis smooth scroll, pinned scenes, pinned flight, pinned reel and roller, kinetic hero, magnetic buttons, tilt, glow cursor |
| `lite` | phones, tablets, weaker laptops with WebGL2 | 3D B with glow shells, GSAP reveals (no pins), native swipe reels, stacked roller |
| `flat` | no WebGL2, software GL, save-data, 2G/3G, 1 GB or less, or a runtime fallback | the still B poster (floats slowly), GSAP reveals only |
| `static` | reduced motion, or Pause motion pressed | still poster, all content in flow, no animation |
| no JS | JavaScript off or an old browser | every page complete in flow; menus open on hover or focus; EUR monthly pricing |

Testing override (harmless on normal visits): `?tier=full`, `?tier=lite`, `?tier=flat` or `?tier=static` in the address. `?debug=fps` shows a frame-rate readout on Home; `?adapt=0` turns off the automatic quality steps (testing only).

## Files

```
index.html marketing.html crm.html web-design.html social-media.html photo-video.html contact.html 404.html   (generated)
css/site.css                  (generated from tools/site.src.css, minified)
tools/build.py                (generator: pages, CSS, js/three/b-path.js, sitemap, robots)
tools/site.src.css            (readable stylesheet source: tokens, components, tier layouts)
tools/make_poster.py          (Pillow: b-poster-600.webp and b-poster-1200.webp from the 3000 px logo)
tools/trace-b.html            (dev only, not linked: the B path over the logo, to check alignment)
js/main.js  js/tier.js        (entry; tier detection)
js/ui/header.js  board.js  tabs.js  pricing.js  lightbox.js  motion-toggle.js
js/fx/kinetic.js  magnetic.js  tilt.js  cursor.js  marquee.js  intro.js
js/motion/setup.js  home.js  inner.js     (GSAP, ScrollTrigger, Lenis; the page scroll stories)
js/three/universe.js  ribbon.js  b-path.js (generated)
vendor/three/  vendor/gsap/  vendor/lenis/  vendor/VERSIONS.txt  vendor/LICENSES/
images/brand/b-poster-600.webp  b-poster-1200.webp  (B poster, made by tools/make_poster.py)
```

`js/site.js` (v3) is replaced by the modules above and was deleted. Git keeps it.

## Behaviour

- Keyboard: skip link first; on Home "Skip intro" second (also Esc). Services menu, mobile menu, deal board, module tabs (arrows, Home, End), pricing toggles, accordion, lightbox (arrows, Esc, focus returns to the photo). Focus inside a pinned section scrolls so the focused item is fully shown.
- Pause motion (header, every page): stores the choice and reloads at the same scroll position as a static page. Play motion removes the choice and reloads. Reduced motion has the same effect automatically.
- Intro (Home, once per tab session): the B draws itself for about 1.3 s; skippable; never with reduced motion.
- Deal board: click or drag a deal to the next stage. The Home demo moves one deal once, unless you touch the page first.
- Photos: the reel and the sheet open the lightbox. Each gallery on a page has its own photo list.

## Editing

- Copy: every visible string comes from `tools/build.py` (page bodies) and the cited lines of the site content. Change the text there, then run `python tools/build.py` from the repo root.
- Styles: edit `tools/site.src.css` (tokens are at the top, copied from the v4 spec section 5), then run the build. The build drops selectors whose class names no page or script uses.
- The B shape: `B_STROKES` in `tools/build.py` (normalised [-1, 1] points). Build, then open `tools/trace-b.html` to see the path over the logo. Keep the point count.
- The B poster: `python -I tools/make_poster.py` (needs Pillow and the 3000 px source PNG; the path is at the top of the script).
- Run `python tools/build.py` after any change. It writes every page, `css/site.css`, `js/three/b-path.js`, `tools/trace-b.html`, `sitemap.xml`, `robots.txt` and `.nojekyll`.

## Sizes and budgets (measured 2026-12-17, v4.1.0)

Gzip sizes (level 9, computed from the files):

| File | Raw | Gzip | Budget |
|---|---|---|---|
| `css/site.css` | 59.5 KB | 12.1 KB | 56 KB raw ✗ (over by about 3.5 KB; see open items) |
| `index.html` | 64.5 KB | 8.3 KB | 55 KB raw ✗ (over by about 10 KB; see open items) |
| `crm.html` | 34.3 KB | 7.5 KB | 75 KB ✓ |
| other pages | 9 to 52 KB | 2.5 to 6.7 KB | 55 KB ✓ |
| `vendor/gsap` + `ScrollTrigger` | 118 KB | 46.5 KB | ≈ 46 KB ✓ |
| `vendor/lenis` | 22.3 KB | 6.2 KB | ≈ 5 KB, full tier only |
| `vendor/three` (core + module) | 749 KB | 191 KB | ≈ 175 KB ✗ (over by about 16 KB) |
| bloom addons in `vendor/three/addons/postprocessing` | (shipped) | (shipped) | not loaded in v4.1.0 (`BLOOM_ON = false`) |
| `js/three/universe.js` | 19.0 KB | 6.8 KB | own JS |
| `images/brand/b-poster-600.webp` | 43.5 KB | (already compressed) | ≤ 50 KB ✓ |
| `images/brand/b-poster-1200.webp` | 101.8 KB | (already compressed) | ≤ 140 KB ✓ |
| own JS (`js/**`, unminified) | 62.0 KB | 23.1 KB | core + fx + motion + three ≈ 98 KB ✓ |

First view at 390 px (lite): the test server does not compress, so the raw figure from the browser (v4.0.0 measurement: 1025 KB for index) includes the lazily loaded three.js (749 KB raw) and the fonts. Without the lazy libraries the first view is HTML + CSS + own JS + the poster, about 80 KB gzip before fonts, well inside the 300 KB budget.

## Testing (v4.1.0, headless Chrome with SwiftShader WebGL; scratch harness, not in the repo)

- Widths 320, 390, 768 and 1440 on all eight pages (32 loads): 0 failures (no horizontal overflow, no unclipped element past the edge, no broken images, no console errors).
- Tiers: full at 1440; lite at 1440 and 390; flat and static at 1440 and 390 (no canvas). The tier is applied and there are no errors.
- No JavaScript at 1440: renders, one H1, no `js` class, panels visible. Reduced motion at 390: tier static, no intro, no canvas. Reduced motion over `?tier=full`: still static.
- Interactions: skip-intro button present and the intro ends when skipped; desktop Services menu opens and closes on Escape; photo lightbox opens at 1 / 15, next gives 2 / 15, Escape closes it; CRM tabs (lite) switch with `aria-selected`; theatre (full, 1440): tabs hidden, all panels present, pinned, one panel active at a time at the mid-scroll probe; pricing switches to USD and yearly ($655); board has its three deals; mobile menu opens at 390; contact has no overflow at 390; pause: label "Pause motion", `data-paused="false"`; after the click and reload the label is "Play motion", `data-paused="true"`, the stored choice is `off` and the tier is static; Play restores the label and clears the choice.
- Keyboard: DOM order is skip link, then "Skip intro" (only while the intro runs), then the header logo. On the CRM tabs, arrow keys move the selection and End goes to the last tab. Theatre has no tabs. The Tab key itself was not verified: synthetic Tab events do not move focus in this headless harness.
- Reels loaded: home strip 8 of 8, photo reel 15 of 15, photo sheet at 390 15 of 15.
- Visual checks (screenshots): Home hero at rest (background #05061a, B clear, H1 readable); Home flight, five frames (background at most about #07061e, panels and B visible); CRM theatre frames; roller flood frames; the eight pages at 390 and 1440 (top of each page).
- Frame rate on SwiftShader (CPU, not a GPU, so a floor and not a device figure): the in-page readout (`?debug=fps`) shows about 7 fps for full at rest, 1440 × 900. Frame counts over 4 s: full at rest 6.5 fps, lite at rest 4.5 fps, full during the flight 5.7 fps.
- Not run here: a Tab-order sweep with real focus, a screen reader pass, the forced-colours check, the View Transitions iris (page-to-page), a Lighthouse run, the contrast picker check, and a real-GPU frame rate.

## Unused files

Kept on disk (deleting needs the owner's OK): `images/photos/` `agency-2`, `agency-3`, `agency-4`, `camera-studio-1`, `camera-studio-2`, `camera-studio-3`, `creative-team-2`, `creative-team-4`, `design-work-2`, `abstract-tech-2`, `abstract-tech-3`, `cyprus-3`, `hero`, `marketing`, `web-design`, `social-media`, `photo-video`, `workspace-1`, `phone-social-2`, `crm` (only as the OG image: used, see CREDITS), `bg-blob-1`, `bg-blob-2`; `images/gallery/` `gallery-06`, `gallery-09`, `gallery-11`, `gallery-13`, `gallery-14`, `gallery-15` are used on the Photo & Video page only (see open items).

## Open items

- Index size: `index.html` is 64.5 KB, over the 55 KB budget. Options: move the Home CRM spec groups or the AI tiles into a lazy fragment, or accept the size.
- CSS size: `css/site.css` is 59.5 KB raw, over the 56 KB budget (12.1 KB gzip). Options: drop unused rules after the next review, or accept.
- three.js is 191 KB gzip (budget about 175 KB). Options: a smaller build of three, or accept.
- Bloom: the bloom pass is off (`BLOOM_ON = false` in `js/three/universe.js`). The composer path washed the whole frame to a periwinkle in the tests. Re-enable only after the wash is fixed and checked on the flight frames.
- Flight: mid-flight the CRM "New Leads / In Progress / Closed" chips cross over the "Social Media Management" title for a moment. Cosmetic, not fixed.
- Web and Social Media heroes at 390 px: about half of the first screen is empty above the headline (they have no 3D; the space is the inner-hero offset). Decide whether to add the poster there or reduce the offset.
- Home H1 size: the spec's size (up to 109 px) does not fit left of the B at 1440. The shipped size is 8.2 % of the viewport height (about 74 px at 900 px tall), width 88 %, and the B sits further right (see the spec deviations in the v4 changelog).
- Photos: the Home reel uses 8 own photos; the other 7 (gallery-01, 06, 09, 11, 13, 14, 15) show other businesses' names or logos and stay on the Photo & Video page until the client confirms.
- Stock photos are mood images only. The Photo & Video scene uses Buldiy's own photo (`gallery-05`) at the user's request.
- Not done in v4.1.0 (from the fix round): pause-restore by section index (it restores by scroll fraction); footer contact text nowrap (it would overflow at 1024 px).
- Still open from v3: "Includes €10 / €20 / €30 credit" wording when USD is selected; the CRM board and mock demo names and prices are the live demo data (kept, as the user accepted in v3).
- Not built here: Buldiy AI, Become An Affiliate, Affiliate Legal Terms, Privacy Policy, Terms & Conditions, the app-store links, the plan checkouts and the live contact form are links to the live site.

## Changelog

- v4.1.0, 2026-12-17: fix round after the final review ("not wow yet") and the code check. Same pages, same copy.
  - 3D: placement by screen fractions (Home wide, mid and phone; inner heroes wide, mid and phone), with the world position derived from the aspect ratio and the field of view. The Home camera follows the B's upper loop. Ribbon and stem radii, twist, palette, rim and specular retuned. The halo fades with camera distance. Dust grows with scroll speed on full. The B path is calibrated (`B_FIT` in `tools/build.py`; sample-on-logo score 0.94 to 0.97).
  - Poster: `b-poster-600.webp` and `b-poster-1200.webp` are placed to match where the 3D B sits on each breakpoint (set in the CSS; a 1920 px check was not run).
  - Deviations from v4.0.0 and the spec:
    - Bloom pass off (`BLOOM_ON = false`). The composed frame washed to a periwinkle over the whole screen (about #262a5a) in the tests; the direct render keeps the background at #05061a. The spec's bloom values (0.55, 0.4, 0.82) are still in the code, not loaded.
    - Web and Social Media heroes have no 3D (their pages do not start the universe).
    - Theatre: on full at 1024 px and wider, the CRM module tabs are replaced by a pinned five-step theatre (headline words roll, description changes per step). Tabs remain on lite, flat, static and below 1024 px. The board inside the theatre is a non-interactive mock.
  - Motion: flight panels cross from the B's loop with a rotation and offset; the roller floods each step with its own colour (violet, blue, red) behind white words; the intro draws the B and moves the stroke onto the poster (skip = 200 ms fade); the social hero headline slides in on full; the marquee stops off-screen; the cursor appears on the first mouse move; tilt is off while a deal is focused.
  - Controls: the header button is "Pause motion" / "Play motion" with `data-paused` (no `aria-pressed`). Skip intro, Services menu, lightbox and CRM tabs unchanged.
  - Code: each init in `js/main.js` is wrapped (one failing module does not stop the page); tabs no longer throw when a panel is missing; `tools/build.py` regenerates `js/three/b-path.js` from the calibrated path.
  - Verified: see Testing (v4.1.0).

- v4.0.0, 2026-12-17: "Buldiy Universe" rebuild to the v4 spec (`Customers/Buldiy Ltd/AGENT/ui-direction-standalone-v4.md`). Previous commit: `812361d` (v3.1.0).
  - 3D: the logo's ribbon B traced into a path (`B_STROKES`) and drawn with Three.js 0.187. Bloom on full, glow shells on lite, a still poster on flat, static and no-JS. Home flies the camera through the B's upper loop past five service panels.
  - Scroll story: full-screen Web, Social and Photo & Video scenes (pinned on full, stacked on lite); a pinned five-step CRM roller; a pinned photo reel on Photo & Video; a pinned web frame and a pinned social hero; Marketing fan and sticky service cards.
  - Motion layer: GSAP 3.15.1 with ScrollTrigger, Lenis 1.3.31 on full only. Kinetic hero characters, magnetic buttons, tilt cards, a glow cursor (fine pointers), a velocity marquee, the Buldiy AI prompt that types itself, the Home intro.
  - Tiers: full, lite, flat, static, and no-JS (`js/tier.js`). Reduced motion gives static. The Pause motion button stores the choice and reloads at the same scroll position.
  - Pages: Home, Marketing, CRM, Web Design & Development, Social Media Management, Photo & Video Production, Contact, 404 (no 3D on 404). Header: Services, CRM, Buldiy AI, Careers, Login, pause, Contact. Footer as v3.
  - Fonts: Anybody (display) and Manrope (text) from one Google Fonts request. Manrope's Greek subset is present (checked in the CSS response).
  - Photos: Home reel uses 8 own photos; Home Photo & Video scene uses own `gallery-05` (user decision); Photo & Video page shows all 15 own photos. Stock mood photos carry no captions (see CREDITS.md).
  - Deviations from the spec (decided during the build):
    - Home H1 size and position: the spec's sizes overlap the B at 1440. The H1 is `min(fs-hero, 8.2svh)` at width 88 % and the B sits at x 2.2, scale 1.45 (spec 1.9 / 1.6); camera keyframes moved by the same offset, as the spec note allows.
    - Social hero: the headline does not slide in (it stays whole and readable at scroll 0); home social scene slide reduced from 40vw to 18vw.
    - CRM: module tabs on all tiers (the pinned theatre is not built).
    - Pause motion reloads the page (same scroll position) instead of reverting in place.
    - Intro uses the Web Animations API (1.3 s), not GSAP.
    - Home reel has no velocity skew (the marquee has it).
    - Flight panels do not tilt on full (scroll places them).
    - Pause button sits after the nav and before Contact (Login stays in the nav).
    - `?tier=` and `?debug=fps` / `?adapt=0` added for testing (no effect on normal visits).
    - `tools/build.py` no longer writes `.bak` files (the user asked for none; git keeps the history).
  - Removed: `js/site.js` (v3, replaced by the modules).
- v3.1.0, 2026-12-17: fix round after the final review.
  - Header: Careers is back in the header after Buldiy AI, and in the mobile menu. (v3.0.0 had it in the footer only.)
  - Home hero: the aside sits lower (2.2 times the hero size), with more room under the headline, so it clears the third line.
  - Home board: deal view-transition names are set only during a move; a single demo move (deal 1 to In Progress) runs on load, cancellable (see Behaviour). Lanes have a dashed outline at rest.
  - Home services: the Marketing link sits on the right of the heading; the separate link row is removed.
  - Home AI spec: five columns from 1280 px, two from 640 px, with single-column lists inside the five-column layout. The spec lists are two columns from 360 px, with 15 px text below 640 px.
  - Inner heroes (Social, Photo & Video, CRM, Contact): the split head.
  - CRM: the hero has no bottom padding; the rule under the tab strip is removed; the second "View Pricing" button below the tabs is removed.
  - Contact: the email rows are sized so each stays on one line at 1440 px. Wrapping is allowed below that as a fallback.
  - Photo sheet: placeholder colour while photos load; at 1280 px and wider the row height is 272 px, so no row holds a single photo (lines of 4, 5 and 6 at 1152 px).
  - Social page: the photo is `phone-social-4` (a dark studio shot of a phone with an abstract wallpaper; checked for logos, faces and readable text) in place of `phone-social-2`.
  - Pricing toggles span the full width below 480 px.
  - Images: the header logo loads eagerly; the footer, CRM mock-ups, AI window, prompt logo and CRM board load lazily. The GDPR badge is self-hosted (`images/brand/gdpr-badge.webp`) and no longer loaded from another host.
  - Views: cross-page view transitions are enabled at the top level of the stylesheet; with reduced motion they are 1 ms.
  - CRM tabs: the first tab is selected without animation; the tab strip shows a fade when it scrolls.
  - Build: the version header is v3.1.0 everywhere. The CSS and JS sizes are recorded above.
- v3.0.0, 2026-12-17: rebuilt to the approved "white, Archivo and Inter" direction (`Customers/Buldiy Ltd/AGENT/ui-direction-standalone-v3.md`). Previous version: v2.0.0, git commit `0de912b`.
  - Look: white and pale grey sections with ink text and blue links and buttons. Archivo for headings, Inter for text. The Buldiy gradient appears only as the ribbon on the window mock-ups.
  - Home: a live deal board in the hero (three deals with the CRM demo names; they move by click, keyboard or drag), then the services, the CRM summary, the Buldiy AI section and the call to action.
  - CRM: five module tabs with the workflow, product, calendar, sales and financial mock-ups; the Financials mock shows its rows only. Pricing toggles (EUR/USD, monthly/yearly). Each plan keeps its line "Includes €10 / €20 / €30 credit per month" (Starter, Pro, Scale).
  - Marketing, Web Design, Social Media and Photo & Video pages use the approved wording, the same contact call to action and the service menu with the current page marked.
  - Photo & Video: all 15 of Buldiy's own gallery photos, justified rows, lightbox as described above.
  - Contact: the phone and email details from v2, the office line, and the live form link.
  - Header: Services, CRM, Buldiy AI, Contact button, Login. Careers was in the footer only.
  - Removed from v2: the reveal and counter animations, the scroll story, the marquees, the typing effect, the spotlight effect, and the stock photos no page uses any more.
  - Accessibility: skip link; keyboard use of the Services menu, mobile menu, deal board, module tabs, pricing toggles and lightbox; no JavaScript and reduced-motion modes checked.
- v2.0.0, 2026-12-17: "Bold & premium" redesign with dark sections, a scroll story, marquees and a bento layout. Git commit `0de912b`.
- v1.2.0, 2026-12-17: Buldiy's own gallery on `photo-video.html`, with a lightbox.
- v1.1.0, 2026-12-17: review round (photos, contact, CRM, header, service pages, fonts).
- v1.0.0, 2026-12-17: first build. Seven pages plus 404.

