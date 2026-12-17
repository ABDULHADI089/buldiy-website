# Buldiy Marketing: standalone website (v4.3.0 "Buldiy Universe")

Static HTML, CSS and JavaScript for GitHub Pages. No framework and no build step in the browser: `tools/build.py` writes the pages, `css/site.css` and `js/three/b-path.js`. Last built 2026-12-18 (v4.3.0) from the Buldiy Ltd site content (`Customers/Buldiy Ltd/AGENT/site-content-2026-12-16.md`) and the copy already live on the v3.1.0 standalone site. Not a GoHighLevel site.

Live address once published: https://abdulhadi089.github.io/buldiy-website/

v4 design spec: `Customers/Buldiy Ltd/AGENT/ui-direction-standalone-v4.md`. Previous versions: v3.1.0 `812361d` (white, Archivo), v2.0.0 `0de912b` (dark).

## What v4 is

- A 3D Buldiy universe: the ribbon "B" from the logo, traced into a path (`tools/build.py` `B_STROKES`) and drawn live with Three.js (glowing shells; the bloom pass is off in v4.1.0, see the changelog). On Home, from 1024 px up, the five services run as one pinned horizontal track (each card a real link). On full the camera flies through the B's upper loop as the track moves; below 1024 px the services stack vertically.
- Full-screen scroll scenes (Web, Social, Photo & Video), a horizontal photo reel (Buldiy's own photos), a pinned five-step CRM roller, the Buldiy AI prompt that types itself, a CTA burst.
- Four runtime tiers (full, lite, flat, static) and a no-JavaScript version of every page. Reduced motion and a Pause button give the static version.
- Fonts: Anybody (display) and Manrope (text, Greek subset for "ΗΕ 461255"), one Google Fonts request.

## Pages

| File | Page | Notes |
|---|---|---|
| `index.html` | Home | Hero with the 3D B, Services track, marquee, three scenes, photo reel, CRM roller, Buldiy AI, CTA. Intro once per tab session. |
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
| `full` | desktop, fine pointer, at least 4 cores and 4 GB, at least 1024 px, WebGL2 with a hardware renderer | 3D B with glow shells (bloom pass off), Lenis smooth scroll, pinned services track (depth, rotateY, streak with scroll speed), pinned scenes, pinned reel and roller, kinetic hero, magnetic buttons, tilt, glow cursor |
| `lite` | phones, tablets, weaker laptops with WebGL2 | 3D B with glow shells, pinned services track from 1024 px (no 3D), GSAP reveals, native swipe reels, stacked roller |
| `flat` | no WebGL2, software GL, save-data, 2G/3G, 1 GB or less, or a runtime fallback | the still B poster (floats slowly), pinned services track from 1024 px (no 3D), GSAP reveals |
| `static` | reduced motion, or Pause motion pressed | still poster, all content in flow, no animation; services as a scroll-snap row from 1024 px (focus a card to scroll to it) |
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
images/stock-hd/              stock photos, WebP at 800, 1600 and 2400 px (see MANIFEST.md there); og/ holds the five 1200 x 630 JPG share images
tools/make_og.py             (Pillow: the og/ JPGs from the stock-hd 1600 px files)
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

## Sizes and budgets (measured 2026-12-18, v4.3.0)

Gzip sizes (level 9, computed from the files):

| File | Raw | Gzip | Budget |
|---|---|---|---|
| `css/site.css` | 61.1 KB | 12.3 KB | 56 KB raw ✗ (over by about 5 KB; see open items) |
| `index.html` | 65.0 KB | 8.6 KB | 55 KB raw ✗ (over by about 10 KB; see open items) |
| `crm.html` | 33.5 KB | 7.4 KB | 75 KB ✓ |
| other pages (6) | 8.8 to 50.8 KB | 2.5 to 6.6 KB | 55 KB ✓ |
| `vendor/gsap` + `ScrollTrigger` | 118 KB | 46.5 KB | ≈ 46 KB ✓ |
| `vendor/lenis` | 22.3 KB | 6.2 KB | ≈ 5 KB, full tier only |
| `vendor/three` (core + module) | 749 KB | 191 KB | ≈ 175 KB ✗ (over by about 16 KB) |
| bloom addons in `vendor/three/addons/postprocessing` | (shipped) | (shipped) | not loaded (`BLOOM_ON = false`) |
| `js/three/universe.js` | 18.7 KB | 6.8 KB | own JS (v4.2.0 figure; only its header changed since) |
| `images/brand/b-poster-600.webp` | 42.5 KB | (already compressed) | ≤ 50 KB ✓ |
| `images/brand/b-poster-1200.webp` | 99.4 KB | (already compressed) | ≤ 140 KB ✓ |
| own JS (`js/**`, unminified, 20 files) | 78.8 KB | 29.5 KB (sum of the per-file gzip sizes) | core + fx + motion + three ≈ 98 KB ✓ |
| `images/stock-hd/og/*.jpg` (5 share images, 1200 x 630) | 120.8, 74.5, 28.5, 45.5, 87.9 KB | (already compressed) | no budget set; largest is `og-home-1200x630.jpg` (120.8 KB) |
| `images/stock-hd/*.webp` (17 slugs at 800, 1600, 2400 px; 51 files) | 5.8 MB on disk | (already compressed) | per slot, see Photo slots |

First view at 390 px (lite): the test server does not compress, so the raw figure from the browser (v4.0.0 measurement: 1025 KB for index) includes the lazily loaded three.js (749 KB raw) and the fonts. Without the lazy libraries the first view is HTML + CSS + own JS + the poster, well inside the 300 KB budget.

## Photo slots (v4.3.0)

Every HD photo is an `img` with `srcset` 800w, 1600w and 2400w. `src` is the 1600 file. `width` and `height` are the 800 px size, so the aspect ratio is the file's. The `sizes` values are set in `tools/build.py` (`SZ_SVC`, `SZ_FULL`, `SZ_CARD`, and the literal values in the page bodies). The widths below were measured at 1440 px with `offsetWidth`, which ignores transforms.

| Slot | Page | File stem | `sizes` | Layout width at 1440 |
|---|---|---|---|---|
| Services card photos (5) | Home `.svc__img` (the track from 1024 px) | marketing-panel, crm-panel-2, webdesign-panel-2, social-panel, photovideo-panel | `(min-width: 1024px) min(64vw, 60rem), (min-width: 768px) calc(100vw - 80px), calc(100vw - 40px)` | 920 x 414 (full and lite) |
| Home scene, web | Home `.scene__media` | webdesign-scene | `100vw` | 1425 x 900 (full) |
| Home scene, social | Home `.scene__media` | social-scene | `100vw` | 1425 x 900 (full) |
| Marketing cards (2) | `marketing.html` `.stack__photo` | marketing-card-webdesign, marketing-card-social | `(min-width: 1024px) 640px, 100vw` | 627 x 628 |
| Web hero frame | `web-design.html` `.frame` (eager) | webdesign-hero | `100vw` | 1425 x 900 (full); 552 x 345 (lite, flat, static, two columns) |
| Social hero | `social-media.html` hero visual (eager) | social-hero | `100vw` | 1425 x 950 (full); 552 x 368 (lite, flat, static, two columns) |
| Social Q&A figure | `social-media.html` `.tilt-card__img` | social-qa | `(min-width: 1024px) 472px, 100vw` | 472 x 314 |
| Contact postcard | `contact.html` | contact-postcard | `(min-width: 1024px) 400px, 100vw` | 400 x 267 |

Services card object positions (`pos=` in `tools/build.py`): marketing 50% 40%, CRM 50% 40%, Web Design 50% 50%, Social 50% 40%, Photo & Video 50% 40%. Marketing social card 60% 50%. Each was checked in a crop at 1440 px: the screen, chart, camera or phone is in frame.

The web and social heroes use `100vw` on every tier, so on lite, flat and static (552 px wide) a 2x screen downloads the 2400 file. This is kept: one image serves every tier, and the full tier needs 2400.

Own gallery photos (`images/gallery/`) are unchanged: the Marketing fan, the Photo & Video collage and sheet, the reels and the Photo & Video page.

## Testing (v4.3.0, headless Chrome with SwiftShader WebGL; scratch harness, not in the repo)

Run on the final v4.3.0 build (after the fix round: social hero grid, services card fit, focus and tabindex, CRM copy):

- Widths 320, 390, 768 and 1440 on all eight pages (32 loads): 0 failures (no overflow, no unclipped element past the edge, no broken images, no console errors).
- Tiers: 10 checks, 0 failures.
- Interactions, keyboard and reels: 0 failures. Reels loaded: home strip 8 of 8, photo reel 15 of 15, photo sheet at 390 15 of 15.
- Network, all eight pages at 1440 (full) and 390 (lite), scrolled through: 0 HTTP errors (no 4xx or 5xx, so no 404), 0 failed requests, 0 broken images. The lightbox element has no `src` by design; it is filled when a photo opens. A few lazy images below the fold were not requested by the (fast) scroll of this check; none is broken.
- Services cards (fix round): all five cards at 1024 x 768, 1280 x 720 and 1440 x 900, on full (pinned), lite (pinned) and static (snap row): the body, the "Explore" link and the card contents all sit inside the card; the link is 24 px above the card bottom in every case. Measured with the browser cache off.
- Social hero (fix round): at 1440 on lite, on static and with JavaScript disabled, the photo sits to the right of the headline (552 x 368 px at 1440).
- Lazy images: a slow full scroll of index at 1440 requested 19 image files. The one not yet requested is the social panel at the far end of the services track; Chrome requests it when the track reaches it. Fast scrolling can leave a few more unrequested; that is timing, not an error.
- Image bytes, index at 1440, cache off, first load with no scroll (measured on the first build of v4.3.0; the fix round changed no image source): 473 KB of images at DPR 1 (4 image requests; 1632 KB in total) and 853 KB at DPR 2 (5 requests; 2012 KB in total). The services photos load in the first view only when the track is inside the lazy-load window, so an earlier DPR 2 run measured 1249 KB. After a full scroll: 1648 KB of images at DPR 1 and 2586 KB at DPR 2 (20 image requests each).
- Services photos: mid-scroll captures at 1280 and 1440 (full tier) and the five card crops at 1440 show each subject in frame. Marketing cards at 1440 checked.
- Web hero: the photo is visible beside the headline at 1024, 1280 and 1440 (static) and stacked below the headline at 768. Measured frame sizes: 390 px 350 x 219, 768 px 673 x 421, 1000 px 905 x 566 (stacked). Social Q&A column at 1440: the heading sits across the full column.

Earlier checks (v4.2.0 build; still valid unless the list above says otherwise):

- Services (checked by script): full at 1440 pins (900 px tall), the track moves with the scroll, cards turn in 3D away from the centre (rotateY up to 24 deg, depth -180 px), the streak variable follows scroll speed; flat at 1280 pins with no 3D; static at 1280, 1440 and 2560 is a scroll-snap row, focusing the fourth card scrolls it into view; the CRM chips sit above the card's own title with a 48 px gap (no overlap); the photo is 66 % of each card height; at 390 (lite) the cards stack full width inside the gutter.
- Gutter audit (every visible text element on the eight pages must sit at or inside the gutter; horizontal scrollers and animated or rotated elements are excluded): lite at 768, 800 and 900; full at 1024 and 1280; flat at 1024 and 1280; static at 1024 and 1280. 0 failures. The lite 768 and full 1024 re-runs on the final build are also clean. The CRM module tab row is a horizontal scroller that bleeds to the viewport edge and is excluded from the audit by design.
- Frame rate (SwiftShader CPU, a floor only): about 7 fps for full at rest, 1440 x 900 (in-page readout `?debug=fps`); the services track was not measured separately.
- Not run here: a Tab-order sweep with real focus, a screen reader pass, the forced-colours check, the View Transitions iris, a Lighthouse run, the contrast picker check, a 1920 px poster alignment check, a real-GPU frame rate, and a full no-JS visual pass of the services row.
- Not run in v4.3.0: a Tab-order sweep with real focus, a screen reader pass, a real-device check of the phone heroes, and a Lighthouse run.

## Unused files (after the v4.3.0 build)

Not referenced by any built page, script or stylesheet. Kept on disk; deleting needs the owner's OK.

- `images/photos/`: all 58 files (29 photos, each at `-800.webp` and `-1600.webp`): abstract-tech-1, abstract-tech-2, abstract-tech-3, agency-1, agency-2, agency-3, agency-4, camera-studio-1, camera-studio-2, camera-studio-3, creative-team-2, creative-team-4, crm, cyprus-1, cyprus-3, design-work-1, design-work-2, design-work-3, design-work-4, hero, marketing, phone-social-1, phone-social-2, phone-social-3, phone-social-4, photo-video, social-media, web-design, workspace-1. The committed v4.2.0 build referenced 18 of them (the services track, the OG tags, the Q&A and contact photos).
- `images/stock-hd/`: `crm-panel-800.webp`, `crm-panel-1600.webp`, `crm-panel-2400.webp`, `webdesign-panel-800.webp`, `webdesign-panel-1600.webp`, `webdesign-panel-2400.webp` (the v4.2 panels; the track uses `crm-panel-2` and `webdesign-panel-2`). The `og-home-*.webp` and `og-crm-*.webp` files are the sources of the share JPGs in `og/` and stay.
- `images/gallery/`: every file is still referenced by a page or a reel.

## Open items

- Services track photos: the five HD stock panels are wired in v4.3.0 (800, 1600 and 2400 px; see Photo slots). The track photos are mood images, not Buldiy's work, so the CREDITS entries must match.
- Share images: the five Open Graph and Twitter images are 1200 x 630 JPG files in `images/stock-hd/og/`. The JPG is a centre crop of the 1600 px WebP, made by `tools/make_og.py`. The Marketing and Photo & Video pages keep their own gallery photos for sharing.
- CREDITS.md is updated to v4.3.0 (usage checked against the built HTML; the five `og/` JPG exports are listed). Check it before the site goes live.
- Unused photo files: the list is under Unused files. Old `images/photos/` files (58) and the v4.2 `crm-panel` and `webdesign-panel` stock files (6) are unreferenced now. Deleting them needs the owner's OK.
- Web and Social heroes on lite, flat and static: the `sizes` value is `100vw` (one image for every tier), so a 2x screen downloads the 2400 file there even though the frame is 552 px wide. Accepted, see Photo slots.
- Poster on a 2x screen: the first load of index at DPR 2 requested `b-poster-1200.webp` twice (about 102 KB each, two request IDs). Not investigated in v4.3.0; the poster code is in `js/fx/intro.js` and `tools/build.py` (`poster()`).
- Index size: `index.html` is 65.0 KB, over the 55 KB budget. Options: move the Home CRM spec groups or the AI tiles into a lazy fragment, or accept the size.
- CSS size: `css/site.css` is 61.1 KB raw, over the 56 KB budget (12.3 KB gzip). Options: drop unused rules after the next review, or accept.
- three.js is 191 KB gzip (budget about 175 KB). Options: a smaller build of three, or accept.
- Bloom: the bloom pass is off (`BLOOM_ON = false` in `js/three/universe.js`). The composer path washed the whole frame to a periwinkle in the tests. Re-enable only after the wash is fixed and checked on the services frames.
- Web and Social Media heroes: from 768 px they stack (headline, then the real photo). From 1024 px on lite, flat and static both heroes are two columns (copy, then the photo); full keeps the photo behind the copy. The heroes have no 3D (their pages do not start the universe).
- Home H1 size: the spec's size (up to 109 px) does not fit left of the B at 1440. The shipped size is 8.2 % of the viewport height (about 74 px at 900 px tall), width 88 %, and the B sits further right (see the spec deviations in the v4 changelog).
- Photos: the Home reel uses 8 own photos; the other 7 (gallery-01, 06, 09, 11, 13, 14, 15) show other businesses' names or logos and stay on the Photo & Video page until the client confirms.
- Stock photos are mood images only. The Photo & Video scene uses Buldiy's own photo (`gallery-05`) at the user's request.
- Not done (from the v4.1 fix round): pause-restore by section index (it restores by scroll fraction); footer contact text nowrap (it would overflow at 1024 px).
- Still open from v3: "Includes €10 / €20 / €30 credit" wording when USD is selected; the CRM board and mock demo names and prices are the live demo data (kept, as the user accepted in v3).
- Not built here: Buldiy AI, Become An Affiliate, Affiliate Legal Terms, Privacy Policy, Terms & Conditions, the app-store links, the plan checkouts and the live contact form are links to the live site.

## Changelog

- v4.3.0, 2026-12-18: HD stock photos wired in; share images as JPG. The copy is the live copy; no new facts.
  - Services track (Home): the five cards use the HD panels (`marketing-panel`, `crm-panel-2`, `webdesign-panel-2`, `social-panel`, `photovideo-panel`). `gallery-02` and `gallery-03` are off the track; they stay on their own pages. The "Explore <service>" link labels are unchanged.
  - Other stock slots, each with `srcset` 800 / 1600 / 2400 and a `sizes` value: Home scenes (`webdesign-scene`, `social-scene`), Marketing cards (`marketing-card-webdesign`, `marketing-card-social`), Web hero frame (`webdesign-hero`), Social hero (`social-hero`), Social Q&A (`social-qa`), Contact postcard (`contact-postcard`). Table under Photo slots.
  - Share images: Open Graph and Twitter for Home, CRM, Web Design, Social Media and Contact are 1200 x 630 JPG files in `images/stock-hd/og/` (`og-home`, `og-crm`, `webdesign-hero`, `social-hero`, `contact-postcard`). JPG because share cards prefer JPG or PNG; the 1600 WebP is the source, exported by `tools/make_og.py`. Absolute URLs on the live address.
  - Layout fixes found while wiring the photos: the Web hero photo had zero width beside the shell from 768 to 1023 px on lite, flat and static, so it now stacks from 768 px (the phones were already stacked); from 1024 px on those tiers it is two columns, and the title is capped there. The Social hero stacks the same way from 768 px. The Social Q&A heading had been squeezed into a narrow column (a grid inside a half-width column); it now uses the full column.
  - Fix round (same version): the Social Media hero is two columns from 1024 px on lite, flat and static (its photo had zero width); both heroes stack from 768 px. Services cards: the body keeps its own height and the photo takes the rest of the card (57 to 70 % of the card at 1024 to 1440 px; it was a fixed 66 %), so the "Explore" link is never clipped. The CRM card uses its full live paragraph (two sentences). While pinned the track is not a tab stop (its cards are); the tabindex comes back on cleanup. The card focus listeners are removed with an AbortController when the layout changes, so they do not pile up across the 1024 px switch. `tools/trace-b.html` carries the v4.3.0 header. CREDITS.md brought up to v4.3.0.
  - Checks: see Testing (v4.3.0) for the suites, the network check, the services fit and the social hero.
  - Code: `tools/build.py` (`HD_DIMS`, `hd()`, `SZ_SVC`, `OG_BASE`, the page OG entries); `tools/site.src.css` (hero and Q&A rules); `tools/make_og.py` (new, Pillow).
  - Headers: v4.3.0 on all site code files. `tools/make_poster.py` is not part of the site build and keeps its v4.0.0 header.
  - Not committed.

- v4.2.0, 2026-12-17: services track, gutters, phone heroes and a premium pass. Same copy; every line of text is from the live pages.
  - Home services: one pinned horizontal track from 1024 px (five cards: Marketing, CRM, Web Design & Development, Social Media Management, Photo & Video Production). Each card: a photo (about two thirds of the card), the title, one line of live text (the first sentence of the service page's lead), and one link to the service page. Full adds depth, rotateY and a streak that follows scroll speed, and the camera still flies through the B as the track moves. Lite and flat: the same pinned track without 3D. Static, reduced motion and no-JS: a scroll-snap row (focus a card to scroll to it). Below 1024 px: a vertical stack.
  - Lite now pins the services track from 1024 px (the rest of lite still has no pins).
  - CRM chips sit inside the CRM card's photo, above its own title, so they no longer overlap the Social Media title.
  - Gutters: the services heading now sits on the gutter below 1024 px (it had no shell wrapper). The CRM module tabs bleed to the viewport edge and scroll under the gutter, so the last tab is no longer cut.
  - Web and Social Media heroes on phones: the headline comes up under the header, and the real photo (which was off-screen in a row layout) now sits below the headline, inset to the gutter.
  - Premium pass (no copy or fact changed):
    - Card link colours come from the palette's light tints (violet, blue, red, cyan); the bright brand colours were too dark to read as small text.
    - Card hover and focus: image zoom, title stretch, underline on the link, a stronger glow; focus ring inside the card.
    - Section head spacing is the same on the services block as on the other section heads (32 px pinned, 48 px elsewhere).
    - Reduced motion: the card image zoom is off.
  - Code: `js/motion/home.js` services block rewritten (ScrollTrigger.matchMedia at 1024 px; cleanup on revert); `js/fx/tilt.js` no longer names the old panel class; `tools/build.py` `svc_card` and `SZ_SVC`; the flight and panel CSS removed.
  - Headers: v4.2.0 on all code files; CREDITS.md not changed (held for the photo mapping).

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

